// ebook — wersja do wklejenia w Supabase → Edge Functions → Deploy a new function → Via Editor (nazwa funkcji: ebook). Kopia functions/ebook/index.ts.
// ebook — wysyłka darmowych e-booków IndexLab na podany e-mail (strona indexlab.pl).
// POST /functions/v1/ebook  { email, ebook?: 'olimpiady' | 'motywy', zgoda?: boolean, www?: string }  →  { ok: true } | { error }
//   ebook — który e-book wysłać (lista EBOOKI poniżej); brak = „olimpiady” (zgodność ze starym formularzem).
//   www — ukryte pole przeciw botom (człowiek go nie widzi; wypełnione = cicho udajemy sukces).
//
// Jak działa: zapis do tabeli ebook_zapisy (migracja 012) → link do PDF z prywatnego folderu Storage „ebook”
// (ważny EBOOK_LINK_DNI dni, przy pobraniu plik ma ładną nazwę) → mail przez Resend w stylu IndexLab.
// Newsletter (migracja 013): gdy ktoś zaznaczy niezaznaczone pole zgody, zapisujemy wersję zgody, datę i skrót IP,
// a w mailu z e-bookiem jest przycisk „Potwierdzam zapis” (podwójne potwierdzenie — funkcja „newsletter”).
// Na listę wysyłkową trafia dopiero po kliknięciu. E-book dostaje każdy, ze zgodą czy bez.
// Limity: ten sam adres najwyżej jeden udany mail z danym e-bookiem na 24 h (kolejne prośby kończą się „ok” bez wysyłki),
// z jednego adresu IP najwyżej 5 zapisów na godzinę.
//
// Sekrety (Supabase → Edge Functions → Secrets):
//   RESEND_API_KEY   — klucz Resend z uprawnieniem „Sending access” (wymagany; nigdy w kodzie ani na czacie),
//   EBOOK_FROM       — nadawca, domyślnie „IndexLab <ebook@mail.indexlab.pl>” (domena mail.indexlab.pl jest zweryfikowana w Resend),
//   EBOOK_REPLY_TO   — adres do odpowiedzi, domyślnie kontakt.indexlab@gmail.com,
//   EBOOK_PLIK       — ścieżka pliku e-booka „olimpiady” w folderze „ebook”, domyślnie ebook.pdf
//                      (pozostałe pliki: pole plik w liście EBOOKI, np. motywy.pdf),
//   EBOOK_LINK_DNI   — ważność linku w dniach, domyślnie 7,
//   EBOOK_ORIGINS    — adresy stron, które mogą wysyłać formularz (po przecinku),
//                      domyślnie https://indexlab.pl,https://www.indexlab.pl
// SUPABASE_URL i SUPABASE_SERVICE_ROLE_KEY Supabase ustawia sam.
// Wdrożenie bez sprawdzania tokenu (formularz wysyła tylko klucz publiczny): config.toml → [functions.ebook] verify_jwt = false.
import { createClient } from 'npm:@supabase/supabase-js@2.49.4';

const env = (k: string, d = '') => Deno.env.get(k) ?? d;
const admin = createClient(env('SUPABASE_URL'), env('SUPABASE_SERVICE_ROLE_KEY'), { auth: { persistSession: false } });
const ORIGINS = env('EBOOK_ORIGINS', 'https://indexlab.pl,https://www.indexlab.pl').split(',').map((s) => s.trim()).filter(Boolean);

// Katalog e-booków: identyfikator z formularza → plik w Storage „ebook” i treść maila.
type Ebook = { plik: string; nazwa: string; temat: string; kicker: string; tytul: string; lead: string; zajawka: string;
  punkty: [string, string, string, string][]; tekst: string; koniec: string };
const EBOOKI: Record<string, Ebook> = {
  olimpiady: {
    plik: env('EBOOK_PLIK', 'ebook.pdf'), nazwa: 'IndexLab – Najlepsze olimpiady 2026-2027.pdf',
    temat: 'Twój e-book: Najlepsze olimpiady 2026/2027 📘', kicker: 'E-book · edycja 2026/2027',
    tytul: 'Najlepsze olimpiady 2026/2027', lead: '20 olimpiad i&nbsp;konkursów, które otwierają drzwi na studia. Twój egzemplarz czeka poniżej.',
    zajawka: '20 olimpiad, które otwierają drzwi na studia. Pobierz PDF jednym kliknięciem.',
    punkty: [['🎓', '#E3F0E7', 'Uprawnienia na 31 uczelniach', 'Gdzie tytuł laureata lub finalisty daje maksymalne punkty albo wstęp bez rekrutacji.'],
      ['📊', '#E1E8F5', 'Ocena trudności i siły uprawnień', 'Szybko sprawdzisz, która olimpiada jest dla Ciebie realna.'],
      ['🗓️', '#F6EBDB', 'Etapy i linki do oficjalnych stron', 'Jak wygląda każda olimpiada i gdzie sprawdzić aktualne terminy.']],
    tekst: 'W środku: 20 olimpiad i konkursów, które otwierają drzwi na studia, uprawnienia na 31 uczelniach, ocena trudności i linki do oficjalnych stron.',
    koniec: 'Powodzenia na olimpiadach!',
  },
  motywy: {
    plik: 'motywy.pdf', nazwa: 'IndexLab – Motywy literackie w pigułce.pdf',
    temat: 'Twój e-book: Motywy literackie w pigułce 📗', kicker: 'E-book · matura z polskiego',
    tytul: 'Motywy literackie w pigułce', lead: '20 motywów, konkretne sceny z&nbsp;lektur i&nbsp;gotowe tezy na wypracowanie i&nbsp;egzamin ustny.',
    zajawka: '20 motywów z lekturami, zgodnie z zasadami CKE. Pobierz PDF jednym kliknięciem.',
    punkty: [['📚', '#E3F0E7', '20 motywów z lekturami obowiązkowymi', 'Konkretne sceny i wnioski, które od razu wykorzystasz w argumencie.'],
      ['✅', '#E1E8F5', 'Zgodnie z zasadami CKE', 'Status każdej lektury, błąd kardynalny i pułapki, za które traci się punkty.'],
      ['✍️', '#F6EBDB', 'Tezy, wstępy i plan nauki', 'Przykładowe tezy do typowych tematów i plan powtórki na 4 tygodnie.']],
    tekst: 'W środku: 20 motywów literackich z lekturami obowiązkowymi, konteksty, przykładowe tezy, zasady oceniania CKE i plan nauki na 4 tygodnie.',
    koniec: 'Powodzenia na maturze!',
  },
};
const ZGODA_WERSJA = 'v1'; // treść: tabela newsletter_zgody (migracja 013) i pole zgody na stronie — zmieniasz treść = nowa wersja
const NEWSLETTER_URL = `${env('SUPABASE_URL')}/functions/v1/newsletter`;

const cors = (origin: string | null) => ({
  'Access-Control-Allow-Origin': origin && ORIGINS.includes(origin) ? origin : ORIGINS[0] ?? '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
  Vary: 'Origin',
});
const json = (origin: string | null, body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { ...cors(origin), 'Content-Type': 'application/json' } });

const EMAIL = /^[^\s@]{1,64}@[^\s@]{1,190}\.[^\s@]{2,24}$/;

async function sha256(t: string) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(t));
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
}

Deno.serve(async (req) => {
  const origin = req.headers.get('Origin');
  if (req.method === 'OPTIONS') return new Response('ok', { headers: cors(origin) });
  if (req.method !== 'POST') return json(origin, { error: 'Metoda niedozwolona.' }, 405);
  if (origin && !ORIGINS.includes(origin)) return json(origin, { error: 'Niedozwolone źródło.' }, 403);
  try {
    const body = await req.json().catch(() => ({}));
    const email = String(body.email ?? '').trim().toLowerCase();
    if (body.www) return json(origin, { ok: true }); // bot wypełnił ukryte pole
    if (!EMAIL.test(email) || email.length > 254) return json(origin, { error: 'Sprawdź adres e-mail.' }, 400);
    const zgoda = body.zgoda === true;
    const id = String(body.ebook ?? 'olimpiady');
    const E = Object.hasOwn(EBOOKI, id) ? EBOOKI[id] : null;
    if (!E) return json(origin, { error: 'Wybierz e-book z listy.' }, 400);

    const ip = (req.headers.get('x-forwarded-for') ?? '').split(',')[0].trim();
    const ipHash = ip ? (await sha256(ip + env('SUPABASE_URL'))).slice(0, 32) : null;
    const godzina = new Date(Date.now() - 3600e3).toISOString();
    const doba = new Date(Date.now() - 86400e3).toISOString();

    if (ipHash) {
      const { count } = await admin.from('ebook_zapisy').select('id', { count: 'exact', head: true }).eq('ip_hash', ipHash).gte('created_at', godzina);
      if ((count ?? 0) >= 5) return json(origin, { error: 'Za dużo prób. Spróbuj ponownie za godzinę.' }, 429);
    }
    const { count: ostatnie } = await admin.from('ebook_zapisy').select('id', { count: 'exact', head: true }).eq('email', email).eq('ebook', id).eq('wyslano', true).gte('created_at', doba);

    const { error: blad } = await admin.from('ebook_zapisy').insert({ email, ebook: id, zgoda_info: zgoda, ip_hash: ipHash, wyslano: false });
    if (blad) throw blad;

    // Zgoda na newsletter: zapis (lub ponowny zapis po wypisaniu) — potwierdzenie dopiero kliknięciem w mailu.
    let potwierdz: string | null = null;
    if (zgoda) {
      const { data: byl } = await admin.from('newsletter').select('token, potwierdzono_at, wypisano_at').eq('email', email).maybeSingle();
      if (!byl) {
        const { data: nowy, error: e1 } = await admin.from('newsletter')
          .insert({ email, zrodlo: 'ebook', zgoda_wersja: ZGODA_WERSJA, zgoda_ip_hash: ipHash }).select('token').single();
        if (e1) throw e1;
        potwierdz = nowy.token;
      } else if (byl.wypisano_at || !byl.potwierdzono_at) {
        await admin.from('newsletter').update({ zgoda_wersja: ZGODA_WERSJA, zgoda_at: new Date().toISOString(), zgoda_ip_hash: ipHash,
          potwierdzono_at: null, wypisano_at: null }).eq('email', email);
        potwierdz = byl.token;
      }
    }
    if ((ostatnie ?? 0) > 0) return json(origin, { ok: true }); // już wysłany w ciągu doby — nie spamujemy skrzynki

    const dni = Math.max(1, Number(env('EBOOK_LINK_DNI', '7')) || 7);
    const { data: link, error: e2 } = await admin.storage.from('ebook')
      .createSignedUrl(E.plik, dni * 86400, { download: E.nazwa });
    if (e2 || !link?.signedUrl) throw e2 ?? new Error('Brak linku do pliku');

    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${env('RESEND_API_KEY')}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        from: env('EBOOK_FROM', 'IndexLab <ebook@mail.indexlab.pl>'),
        to: [email],
        reply_to: env('EBOOK_REPLY_TO', 'kontakt.indexlab@gmail.com'),
        subject: E.temat,
        html: html(E, link.signedUrl, dni, potwierdz),
        text: tekst(E, link.signedUrl, dni, potwierdz),
      }),
    });
    if (!r.ok) throw new Error(`Resend ${r.status}: ${await r.text()}`);
    await admin.from('ebook_zapisy').update({ wyslano: true }).eq('email', email).eq('ebook', id).eq('wyslano', false);
    return json(origin, { ok: true });
  } catch (e) {
    console.error(e);
    return json(origin, { error: 'Nie udało się wysłać e-booka. Spróbuj za chwilę.' }, 500);
  }
});

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');

const linkPotwierdz = (t: string) => `${NEWSLETTER_URL}?a=potwierdz&t=${t}`;

function tekst(E: Ebook, url: string, dni: number, potwierdz: string | null) {
  return `Cześć!

Dzięki, że pobierasz e-book „${E.tytul}”.
Pobierz PDF (link działa ${dni} dni): ${url}

${potwierdz ? `Zaznaczyłeś(-aś) chęć dostawania newslettera IndexLab. Potwierdź zapis (bez tego nic nie wyślemy): ${linkPotwierdz(potwierdz)}

` : ''}${E.tekst}

Przygotowujesz się do matury rozszerzonej? Wypróbuj aplikację IndexLab za darmo: https://app.indexlab.pl/

Zespół IndexLab
Masz pytanie? Odpisz na tę wiadomość.`;
}

function html(E: Ebook, url: string, dni: number, potwierdz: string | null) {
  const u = esc(url);
  const pkt = (ikona: string, tlo: string, tytul: string, opis: string) => `
        <tr><td style="padding:16px 36px 0;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td width="44" valign="top"><div style="width:40px;height:40px;border-radius:12px;background:${tlo};text-align:center;line-height:40px;font-size:19px;">${ikona}</div></td>
            <td valign="top" style="padding-left:14px;font-family:Arial,Helvetica,sans-serif;">
              <div style="font-size:15px;font-weight:700;color:#111111;line-height:21px;">${tytul}</div>
              <div style="font-size:14px;color:#6A6D6A;line-height:20px;padding-top:2px;">${opis}</div>
            </td>
          </tr></table>
        </td></tr>`;
  return `<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light only">
<meta name="supported-color-schemes" content="light only">
<title>Twój e-book — IndexLab</title>
</head>
<body style="margin:0;padding:0;background:#EEEFEC;-webkit-text-size-adjust:100%;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">${E.zajawka}&#8199;&#847;&#8199;&#847;&#8199;&#847;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#EEEFEC" style="background:#EEEFEC;">
<tr><td align="center" style="padding:40px 14px 32px;">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:540px;">

    <tr><td align="center" style="padding:0 0 24px;">
      <img src="https://app.indexlab.pl/ikony/logo/znak-i-nazwa-email.png" width="142" height="40" alt="indexlab" style="display:block;width:142px;height:40px;border:0;outline:none;text-decoration:none;">
    </td></tr>

    <tr><td bgcolor="#FFFFFF" style="background:#FFFFFF;border-radius:24px;box-shadow:0 1px 2px rgba(17,17,17,.04),0 12px 32px -12px rgba(17,17,17,.12);">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">

        <tr><td bgcolor="#0C0C0C" style="background:#0C0C0C;border-radius:24px 24px 0 0;padding:38px 36px 34px;">
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:12px;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;color:#8A8D8A;">${E.kicker}</div>
          <div style="font-family:'Inter',Arial,Helvetica,sans-serif;font-size:32px;line-height:38px;font-weight:800;letter-spacing:-0.9px;color:#F2F2F1;padding-top:14px;">${E.tytul} ✦</div>
          <div style="font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:24px;color:#B4B8C0;padding-top:12px;">${E.lead}</div>
        </td></tr>

        <tr><td style="padding:32px 36px 0;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:26px;color:#1A1A1A;">
          <p style="margin:0 0 12px;font-weight:700;font-size:17px;">Cześć!</p>
          <p style="margin:0;color:#3D403D;">Dzięki, że pobierasz nasz e-book. Kliknij przycisk, żeby zapisać PDF na telefonie albo komputerze. Link działa przez ${dni}&nbsp;dni — jeśli wygaśnie, po prostu poproś o&nbsp;e-book jeszcze raz na indexlab.pl.</p>
        </td></tr>

        <tr><td style="padding:28px 36px 0;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td align="center" bgcolor="#111111" style="background:#111111;border-radius:16px;">
              <a href="${u}" target="_blank" style="display:block;padding:18px 24px;font-family:'Inter',Arial,Helvetica,sans-serif;font-size:17px;font-weight:700;letter-spacing:-0.2px;color:#FFFFFF;text-decoration:none;border-radius:16px;">Pobierz e-book (PDF)&nbsp;&nbsp;↓</a>
            </td>
          </tr></table>
        </td></tr>

        ${potwierdz ? `
        <tr><td style="padding:26px 36px 0;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td style="border:1.5px solid #111111;border-radius:18px;padding:20px 22px;font-family:Arial,Helvetica,sans-serif;">
              <div style="font-size:15px;font-weight:700;color:#111111;line-height:21px;">Potwierdź zapis na newsletter ✉️</div>
              <div style="font-size:14px;color:#5D5F5C;line-height:21px;padding-top:6px;">Zaznaczyłeś(-aś), że chcesz dostawać od nas informacje o&nbsp;nowych kursach, materiałach i&nbsp;olimpiadach (ok.&nbsp;2&nbsp;maile w&nbsp;miesiącu). Bez kliknięcia poniżej nic nie wyślemy.</div>
              <div style="padding-top:14px;"><a href="${esc(linkPotwierdz(potwierdz))}" target="_blank" style="display:inline-block;padding:11px 18px;background:#111111;color:#FFFFFF;border-radius:12px;font-size:14px;font-weight:700;text-decoration:none;">Potwierdzam zapis</a></div>
              <div style="font-size:12px;color:#8A8D8A;line-height:18px;padding-top:10px;">Nie chcesz newslettera? Nie klikaj — e-book i&nbsp;tak jest Twój.</div>
            </td>
          </tr></table>
        </td></tr>` : ''}
        <tr><td style="padding:34px 36px 0;"><div style="height:1px;background:#ECEDEA;font-size:0;line-height:0;">&nbsp;</div></td></tr>
        <tr><td style="padding:26px 36px 0;font-family:Arial,Helvetica,sans-serif;font-size:12px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:#8A8D8A;">Co znajdziesz w środku</td></tr>
        ${E.punkty.map((x) => pkt(...x)).join('')}

        <tr><td style="padding:30px 36px 0;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
            <td bgcolor="#F2F2F1" style="background:#F2F2F1;border-radius:18px;padding:20px 22px;font-family:Arial,Helvetica,sans-serif;">
              <div style="font-size:15px;font-weight:700;color:#111111;line-height:21px;">Zdajesz rozszerzenie z biologii, chemii, historii, WOS-u albo geografii?</div>
              <div style="font-size:14px;color:#5D5F5C;line-height:21px;padding-top:6px;">Wypróbuj aplikację IndexLab za darmo: fiszki z&nbsp;powtórkami, zadania sprawdzone ręcznie i&nbsp;ocena AI według klucza.</div>
              <div style="padding-top:12px;"><a href="https://app.indexlab.pl/" target="_blank" style="font-size:14px;font-weight:700;color:#111111;">Załóż darmowe konto →</a></div>
            </td>
          </tr></table>
        </td></tr>

        <tr><td style="padding:30px 36px 34px;font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:22px;color:#6A6D6A;">
          ${E.koniec}<br><b style="color:#111111;">Zespół IndexLab</b>
        </td></tr>
      </table>
    </td></tr>

    <tr><td align="center" style="padding:22px 20px 0;font-family:Arial,Helvetica,sans-serif;font-size:12px;line-height:19px;color:#8A8D8A;">
      Dostajesz tę wiadomość, bo ktoś poprosił o&nbsp;e-book na indexlab.pl, podając ten adres. Jeśli to nie Ty, zignoruj ją.<br>
      Pytania? Odpisz na tę wiadomość · <a href="https://app.indexlab.pl/prawne/prywatnosc.html" style="color:#8A8D8A;">Polityka prywatności</a>
    </td></tr>

  </table>
</td></tr>
</table>
</body>
</html>`;
}
