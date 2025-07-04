import os
import re

formato_corretto = r'^(January|February|March|April|May|June|July|August|September|October|November|December) ([0-2]?\d|3[01]), \d{4}$'
def controllo_formato(testo):
    if re.match(testo, formato_corretto):
        return True
    return False


for file in os.listdir('./app/posts/en/*.md'):
    re.compile(formato_corretto)
    with open (file, 'r') as f:
        for riga in f:
            if riga.startswith("date:"):
                if not controllo_formato(riga[5:]):
                    exit(1)

exit(0)
                    