import os
import re

cartella_dei_file = 'app/posts/en/'
formato_corretto = r'^(January|February|March|April|May|June|July|August|September|October|November|December) ([0-2]?\d|3[01]), \d{4}$'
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
            if riga.startswith("date:"):
                if not controllo_formato(riga[6:-1]):
                    exit(1)

exit(0)
                    
