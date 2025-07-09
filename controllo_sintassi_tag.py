import os
import re

cartella_dei_file = 'app/posts/en/'
# Se c'è un secondo tag, allora c'è la virgola. Può non essere messo nessun carattere, eccetto il \n
formato_corretto = r'([a-zA-Z0-9]+(,[a-zA-Z0-9]+)*)?(\n)$'

def controllo_formato(testo):
    pattern = re.compile(formato_corretto)
    if pattern.match(testo):
        return True
    else:
        return False


for file in os.listdir(cartella_dei_file):
    percorso_file = os.path.join(cartella_dei_file, file)
    with open (percorso_file, 'r') as f:
        for riga in f:
            if riga.startswith("tags:"):
                if not controllo_formato(riga[6:]):
                    exit(1)

exit(0)