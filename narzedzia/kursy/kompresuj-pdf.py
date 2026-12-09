#!/usr/bin/env python3
"""Kompresja PDF-ów modułów kursu (cel: 3–5 MB zamiast 11–26 MB).

Zmniejsza obrazy w PDF (zrzuty slajdów) do rozsądnej rozdzielczości i zapisuje je jako JPEG.
Tekst i wektory zostają bez zmian.

Użycie:
    pip install pikepdf pillow
    python3 -I narzedzia/kursy/kompresuj-pdf.py <folder z PDF-ami> <folder wynikowy> [--szer 1600] [--jakosc 72]

Oryginały nie są zmieniane. Jeśli plik po kompresji nie jest mniejszy, kopiowany jest oryginał.
Potem wgraj folder wynikowy jak dotąd (narzedzia/kursy/wgraj-kurs.mjs).
"""
import argparse
import io
import shutil
import sys
import warnings

warnings.filterwarnings("ignore", category=DeprecationWarning)
from pathlib import Path

try:
    import pikepdf
    from PIL import Image
except ImportError:
    sys.exit('Brak bibliotek: pip install pikepdf pillow')


def kompresuj(src: Path, dst: Path, szer: int, jakosc: int) -> None:
    with pikepdf.open(src) as pdf:
        widziane = set()
        for strona in pdf.pages:
            for _, obr in strona.images.items():
                key = obr.objgen
                if key in widziane:
                    continue
                widziane.add(key)
                try:
                    pil = pikepdf.PdfImage(obr).as_pil_image()
                except Exception:
                    continue  # nietypowy format obrazu — zostaw
                if obr.get('/SMask') is not None or pil.mode in ('1', 'P', 'LA', 'RGBA'):
                    continue  # przezroczystość / grafika liniowa — zostaw bez zmian
                if pil.mode not in ('RGB', 'L'):
                    pil = pil.convert('RGB')
                if pil.width > szer:
                    pil = pil.resize((szer, round(pil.height * szer / pil.width)), Image.LANCZOS)
                buf = io.BytesIO()
                pil.save(buf, 'JPEG', quality=jakosc, optimize=True, progressive=True)
                if len(buf.getvalue()) >= len(obr.read_raw_bytes()):
                    continue
                obr.write(buf.getvalue(), filter=pikepdf.Name.DCTDecode)
                obr.Width, obr.Height = pil.width, pil.height
                obr.ColorSpace = pikepdf.Name.DeviceGray if pil.mode == 'L' else pikepdf.Name.DeviceRGB
                obr.BitsPerComponent = 8
                for k in ('/DecodeParms', '/Decode'):
                    if k in obr:
                        del obr[k]
        pdf.remove_unreferenced_resources()
        pdf.save(dst, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    if dst.stat().st_size >= src.stat().st_size:
        shutil.copyfile(src, dst)


def main() -> None:
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('wej', type=Path)
    a.add_argument('wyj', type=Path)
    a.add_argument('--szer', type=int, default=1600, help='maks. szerokość obrazu w pikselach (domyślnie 1600)')
    a.add_argument('--jakosc', type=int, default=72, help='jakość JPEG 1–95 (domyślnie 72)')
    o = a.parse_args()
    o.wyj.mkdir(parents=True, exist_ok=True)
    pliki = sorted(p for p in o.wej.rglob('*.pdf'))
    if not pliki:
        sys.exit(f'Brak PDF-ów w {o.wej}')
    przed = po = 0
    for p in pliki:
        cel = o.wyj / p.relative_to(o.wej)
        cel.parent.mkdir(parents=True, exist_ok=True)
        kompresuj(p, cel, o.szer, o.jakosc)
        a1, a2 = p.stat().st_size, cel.stat().st_size
        przed += a1
        po += a2
        print(f'{p.relative_to(o.wej)}: {a1 / 1e6:.1f} MB → {a2 / 1e6:.1f} MB')
    print(f'Razem: {przed / 1e6:.1f} MB → {po / 1e6:.1f} MB')


if __name__ == '__main__':
    main()
