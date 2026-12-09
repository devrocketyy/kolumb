# Dodaje zakładki (spis w panelu czytnika PDF) na podstawie _zakladki.json. Użycie: python3 dodaj_zakladki.py plik.pdf
import sys,json
from pypdf import PdfReader,PdfWriter
f=sys.argv[1]; w=PdfWriter(clone_from=PdfReader(f))
def dodaj(lista,rodzic=None):
    for t,p,dzieci in lista:
        o=w.add_outline_item(t,p-1,parent=rodzic)
        if dzieci: dodaj(dzieci,o)
dodaj(json.load(open(__file__.rsplit('/',1)[0]+'/_zakladki.json')))
w.page_mode='/UseOutlines'; w.add_metadata({'/Title':'Motywy literackie w pigułce — IndexLab','/Author':'IndexLab'})
w.write(f)
