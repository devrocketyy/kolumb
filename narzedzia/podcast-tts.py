#!/usr/bin/env python3
"""IndexLab — zamienia scenariusz odcinka na MP3 (Google Cloud Text-to-Speech) i plik z czasami pytań.

  python3 narzedzia/podcast-tts.py podcast/scenariusze/biologia-06-woda.md [--glos Sadachbia | pl-PL-Chirp3-HD-Charon]

Domyślnie Gemini TTS (głos Sadachbia, model gemini-2.5-pro-preview-tts); nazwa zaczynająca się od pl-PL = Chirp 3 HD.

Wynik: podcast/mp3/<odcinek>.mp3 oraz podcast/mp3/<odcinek>.json (czasy znaczników [pytanie: id],
[odpowiedź] i [koniec odpowiedzi] w sekundach — z nich korzysta tryb aktywny odtwarzacza).

Klucz API nie jest w kodzie: w środowisku Claude dokleja go proxy (nagłówek X-Goog-Api-Key),
a lokalnie można go podać w zmiennej GOOGLE_TTS_KEY.
Wymaga ffmpeg. Chirp 3 HD nie obsługuje SSML, więc pauzy to wstawiona cisza.
"""
import base64, hashlib, json, os, re, subprocess, sys, tempfile, time, urllib.request

PAUZY = {'pauza': 1.2, 'pauza, dłuższa': 6.0, 'muzyka': 2.0}
TEMPO, TEMPO_WOLNIEJ = 1.0, 0.9  # naturalne tempo; uczeń może zwolnić w odtwarzaczu
KLUCZ = os.environ.get('GOOGLE_TTS_KEY', 'x')  # 'x' — w środowisku Claude prawdziwy klucz wstawia proxy


# Wymowa: skróty i trudne słowa zapisujemy tak, jak ma je przeczytać lektor (tylko w tekście wysyłanym do TTS).
WYMOWA = [
    (r'\bAB0\b', 'a-be-zero'), (r'\bAB\b', 'a-be'), (r'\bG0\b', 'gie zero'), (r'\bG1\b', 'gie jeden'), (r'\bG2\b', 'gie dwa'),
    (r'\bFAD\b', 'fad'), (r'\bHPV\b', 'ha-pe-fau'), (r'\bLDL\b', 'el-de-el'), (r'\bHDL\b', 'ha-de-el'), (r'\bUSG\b', 'u-es-gie'),
    (r'\bXXY\b', 'iks iks igrek'), (r'\bZZ\b', 'zet zet'), (r'\bZW\b', 'zet wu'), (r'\bSRY\b', 'es-er-igrek'),
    (r'\bmRNA\b', 'em-er-en-a'), (r'\btRNA\b', 'te-er-en-a'), (r'\brRNA\b', 'er-er-en-a'),
    (r'\bDNA\b', 'de-en-a'), (r'\bRNA\b', 'er-en-a'), (r'\bATP\b', 'a-te-pe'), (r'\bADP\b', 'a-de-pe'),
    (r'\bNADPH\b', 'en-a-de-pe-ha'), (r'\bNADH\b', 'en-a-de-ha'), (r'\bFADH2\b', 'fad-ha-dwa'), (r'\bBt\b', 'be-te'), (r'\bADH\b', 'a-de-ha'), (r'\bTSH\b', 'te-es-ha'), (r'\bFSH\b', 'ef-es-ha'), (r'\bLH\b', 'el-ha'), (r'\bhCG\b', 'ha-ce-gie'), (r'\bC3\b', 'ce trzy'), (r'\bC4\b', 'ce cztery'), (r'\bCAM\b', 'kam'), (r'\bXX\b', 'iks iks'), (r'\bXY\b', 'iks igrek'), (r'\bp53\b', 'pe pięćdziesiąt trzy'), (r'\bNADP\b', 'en-a-de-pe'), (r'\bFADH\b', 'fad-ha'), (r'\bRuBP\b', 'ru-be-pe'),
    (r'\bRuBisCO\b', 'rubisko'), (r'\bCoA\b', 'ko-a'), (r'\bPGA\b', 'pe-gie-a'), (r'\bNAD\b', 'nad'),
    (r'\bpH\b', 'pe-ha'), (r'\bCO2\b', 'dwutlenek węgla'), (r'\bO2\b', 'tlen'), (r'\bH2O\b', 'woda'),
    (r'\bPCR\b', 'pe-ce-er'), (r'\bGMO\b', 'gie-em-o'), (r'\bCKE\b', 'ce-ka-e'), (r'\bHIV\b', 'ha-i-fau'),
    (r'\bAIDS\b', 'ejds'), (r'\bUV\b', 'u-fau'), (r'\bIndexLab\b', 'Indeks Lab'), (r'\bcrossing-over\b', 'krosing ower'),
    (r'\bcm\b', 'centymetrów'), (r'°C', ' stopni Celsjusza'), (r'%', ' procent'),
]


# Wzory chemiczne z indeksami (H₂O, Cu²⁺, Ca(OH)₂, SO₄²⁻) czytamy po szkolnemu: „ha dwa o”, „ce u dwa plus”.
LITERY = dict(A='a', B='be', C='ce', D='de', E='e', F='ef', G='gie', H='ha', I='i', J='jot', K='ka', L='el', M='em',
              N='en', O='o', P='pe', R='er', S='es', T='te', U='u', V='fau', W='wu', X='iks', Y='igrek', Z='zet')
LICZBY = ['zero', 'jeden', 'dwa', 'trzy', 'cztery', 'pięć', 'sześć', 'siedem', 'osiem', 'dziewięć', 'dziesięć',
          'jedenaście', 'dwanaście', 'trzynaście', 'czternaście', 'piętnaście', 'szesnaście', 'siedemnaście',
          'osiemnaście', 'dziewiętnaście', 'dwadzieścia', 'dwadzieścia jeden', 'dwadzieścia dwa']
DOL, GORA = '₀₁₂₃₄₅₆₇₈₉', '⁰¹²³⁴⁵⁶⁷⁸⁹'
IDX = DOL + GORA + '⁺⁻'
WZOR = re.compile(r'(?<![\w])(\d*)([A-Z(\[][A-Za-z()\[\]' + IDX + r']*[' + IDX + r'][A-Za-z()\[\]' + IDX + r']*)')


def liczba(cyfry, tabela=None):
    n = int(''.join(str(tabela.index(c)) for c in cyfry)) if tabela else int(cyfry)
    return LICZBY[n] if n < len(LICZBY) else str(n)


def czytaj_wzor(m):
    out = [liczba(m.group(1))] if m.group(1) else []
    for t in re.findall('[A-Z][a-z]?|[a-z]+|[' + DOL + ']+|[' + GORA + ']+|[⁺⁻()\\[\\]]', m.group(2)):
        if t[0] in DOL: out.append(liczba(t, DOL))
        elif t[0] in GORA: out.append(liczba(t, GORA))
        elif t == '⁺': out.append('plus')
        elif t == '⁻': out.append('minus')
        elif t in '([': out.append('nawias')
        elif t in ')]': out.append('zamknąć nawias')
        elif t[0].isupper(): out.append(' '.join(LITERY.get(c.upper(), c) for c in t))
        else: out.append(t)
    return ' '.join(out)


BEZ_INDEKSOW = ['NaCl', 'NaOH', 'KOH', 'HCl', 'KCl', 'HBr', 'HI', 'HF', 'AgCl', 'AgBr', 'CaO', 'MgO', 'ZnO', 'CuO',
                'FeO', 'NaHCO', 'LiOH', 'NaBr', 'KBr', 'KI', 'NaI', 'CuS', 'ZnS', 'FeS', 'PbS', 'BaO', 'NO', 'CO', 'HCN', 'NH']
JEDNOSTKI = [(r'CnH₂n₊₂', 'ce en ha dwa en plus dwa'), (r'CnH₂n₋₂', 'ce en ha dwa en minus dwa'),
             (r'CnH₂n₋₆', 'ce en ha dwa en minus sześć'), (r'CnH₂n', 'ce en ha dwa en'), (r'ΔH', 'delta ha'),
             (r'½', 'pół '), (r'C–C', 'ce ce'), (r'C=C', 'ce ce'), (r'mol/dm³', 'mola na decymetr sześcienny'), (r'g/cm³', 'grama na centymetr sześcienny'),
             (r'g/dm³', 'grama na decymetr sześcienny'), (r'\bdm³', 'decymetrów sześciennych'),
             (r'\bcm³', 'centymetrów sześciennych'), (r'\bsp³', 'es pe trzy'), (r'\bsp²', 'es pe dwa'),
             (r'\bkJ/mol\b', 'kilodżuli na mol'), (r'\bg/mol\b', 'grama na mol')]


def wzory(tekst):
    tekst = re.sub(r'\s*(→|⇄|⇌)\s*', lambda m: ' daje ' if m.group(1) == '→' else ' w równowadze z ', tekst)
    for wz, zam in JEDNOSTKI:
        tekst = re.sub(wz, zam, tekst)
    tekst = WZOR.sub(czytaj_wzor, tekst)
    tekst = re.sub(r'\b(\d*)(' + '|'.join(sorted(BEZ_INDEKSOW, key=len, reverse=True)) + r')\b',
                   lambda m: (liczba(m.group(1)) + ' ' if m.group(1) else '') + ' '.join(' '.join(LITERY[c.upper()] for c in e) for e in re.findall('[A-Z][a-z]?', m.group(2))), tekst)
    return re.sub(r' \+ ', ' plus ', tekst)


def wymowa(tekst):
    tekst = wzory(tekst)
    for wz, zam in WYMOWA:
        tekst = re.sub(wz, zam, tekst)
    return tekst


def mow(tekst, glos, tempo, plik):
    tekst = wymowa(tekst)
    body = {'input': {'text': tekst}, 'voice': {'languageCode': 'pl-PL', 'name': glos},
            'audioConfig': {'audioEncoding': 'LINEAR16', 'sampleRateHertz': 24000, 'speakingRate': tempo}}
    req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize', data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json', 'X-Goog-Api-Key': KLUCZ})
    dane = json.load(urllib.request.urlopen(req, timeout=120))
    open(plik, 'wb').write(base64.b64decode(dane['audioContent']))


GEMINI_TEMPO = 1.12  # przyspieszenie bez zmiany wysokości głosu (ffmpeg atempo)
STYL = ('Przeczytaj po polsku jak ciepły, swobodny nauczyciel nagrywający podcast dla licealistów: naturalnie, '
        'z zaangażowaniem, w żwawym tempie typowym dla podcastu, bez przeciągania słów. Czytaj dokładnie podany tekst, niczego nie dodawaj ani nie pomijaj')


def mow_gemini(tekst, glos, tempo, plik, model='gemini-2.5-pro-preview-tts'):
    """Gemini TTS (Agent Platform API). Klucz w nagłówku x-goog-api-key dokleja proxy (lokalnie: GEMINI_KEY)."""
    tekst = wymowa(tekst)
    styl = STYL + (', wyraźnie wolniej' if tempo < 1 else '') + ':\n\n'
    body = {'contents': [{'role': 'user', 'parts': [{'text': styl + tekst}]}],
            'generationConfig': {'responseModalities': ['AUDIO'],
                                 'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': glos}}}}}
    url = f'https://aiplatform.googleapis.com/v1/publishers/google/models/{model}:generateContent'
    for proba in range(4):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
                'Content-Type': 'application/json', 'x-goog-api-key': os.environ.get('GEMINI_KEY', 'x')})
            dane = json.load(urllib.request.urlopen(req, timeout=600))
            pcm = base64.b64decode(dane['candidates'][0]['content']['parts'][0]['inlineData']['data'])
            break
        except Exception as e:
            if proba == 3: raise
            print(f'\n  ponawiam ({e})'); time.sleep(10 * (proba + 1))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', '24000', '-ac', '1', '-i', '-',
                    '-af', f'atempo={GEMINI_TEMPO}', '-c:a', 'pcm_s16le', plik], input=pcm, check=True)


def scal(kroki, limit=1800):
    """Gemini: sąsiednie akapity w jednym wywołaniu (płynniejsza intonacja), do ok. limit znaków."""
    out = []
    for k in kroki:
        if k[0] == 'mow' and out and out[-1][0] == 'mow' and out[-1][2] == k[2] and len(out[-1][1]) + len(k[1]) < limit:
            out[-1] = ('mow', out[-1][1] + '\n\n' + k[1], k[2])
        else:
            out.append(k)
    return out


def cisza(sek, plik):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono',
                    '-t', f'{sek:.2f}', '-c:a', 'pcm_s16le', plik], check=True)


def dlugosc(plik):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', plik],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def segmenty(md):
    """Lista kroków: ('mow', tekst, tempo) | ('cisza', s) | ('znacznik', nazwa, id)."""
    tresc = md.split('\n---\n', 1)[1]
    kroki = []
    for akapit in re.split(r'\n\s*\n', tresc):
        a = akapit.strip()
        if not a or a.startswith('#'):
            continue
        m = re.fullmatch(r'\[(.+?)\]', a)
        if m:
            w = m.group(1).strip()
            if w.startswith('pytanie:'):
                kroki.append(('znacznik', 'pytanie', w.split(':', 1)[1].strip()))
            elif w == 'odpowiedź':
                kroki.append(('znacznik', 'odpowiedz', None))
            elif w == 'koniec odpowiedzi':
                kroki.append(('znacznik', 'koniec', None))
            elif w.startswith('muzyka'):
                kroki.append(('cisza', PAUZY['muzyka']))
            elif w in PAUZY:
                kroki.append(('cisza', PAUZY[w]))
            continue
        tempo = TEMPO
        if a.startswith('[wolniej]'):
            tempo, a = TEMPO_WOLNIEJ, a[len('[wolniej]'):].strip()
        a = re.sub(r'\[[^\]]*\]', '', a).strip()
        if a:
            kroki.append(('mow', a, tempo))
    return kroki


def main():
    zrodlo = sys.argv[1]
    glos = sys.argv[sys.argv.index('--glos') + 1] if '--glos' in sys.argv else 'Sadachbia'
    gemini = not glos.startswith('pl-PL')
    nazwa = os.path.splitext(os.path.basename(zrodlo))[0]
    os.makedirs('podcast/mp3', exist_ok=True)
    kroki = segmenty(open(zrodlo, encoding='utf-8').read())
    if gemini:
        kroki = scal(kroki)
    t, czesci, znaczniki, pytanie = 0.0, [], [], None
    tmp = tempfile.mkdtemp()
    for i, k in enumerate(kroki):
        if k[0] == 'znacznik':
            if k[1] == 'pytanie':
                pytanie = {'id': k[2], 'czas': round(t, 2)}
                znaczniki.append(pytanie)
            elif k[1] == 'odpowiedz' and pytanie:
                pytanie['odpowiedz_od'] = round(t, 2)
            elif k[1] == 'koniec' and pytanie:
                pytanie['odpowiedz_do'] = round(t, 2)
            continue
        plik = os.path.join(tmp, f'{i:04d}.wav')
        if k[0] == 'cisza':
            cisza(k[1], plik)
        else:
            surowy = plik + '.raw.wav'
            (mow_gemini if gemini else mow)(k[1], glos, k[2], surowy)
            # łagodne wejście i wyjście każdego fragmentu — bez trzasków i „ucięć” na sklejeniach
            d = dlugosc(surowy)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', surowy, '-af',
                            f'afade=t=in:d=0.03,afade=t=out:st={max(0, d - 0.08):.2f}:d=0.08', plik], check=True)
            cisza(0.6, plik + '.c.wav')  # oddech między akapitami
            czesci.append(plik); t += dlugosc(plik)
            plik = plik + '.c.wav'
        czesci.append(plik); t += dlugosc(plik)
        print(f'\r{i + 1}/{len(kroki)}  {t / 60:.1f} min', end='', flush=True)
    lista = os.path.join(tmp, 'lista.txt')
    open(lista, 'w').write(''.join(f"file '{p}'\n" for p in czesci))
    mp3 = f'podcast/mp3/{nazwa}.mp3'
    # wyrównana głośność (standard podcastów: -16 LUFS), łagodne wyciszenie na końcu, lepsza jakość MP3
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lista,
                    '-af', f'loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=out:st={max(0, t - 1.5):.2f}:d=1.5',
                    '-ar', '44100', '-c:a', 'libmp3lame', '-b:a', '128k', '-ac', '1', mp3], check=True)
    json.dump({'odcinek': nazwa, 'glos': glos, 'dlugosc': round(t, 1), 'pytania': znaczniki},
              open(f'podcast/mp3/{nazwa}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'\n{mp3}: {t / 60:.1f} min, pytań: {len(znaczniki)}')


if __name__ == '__main__':
    main()
