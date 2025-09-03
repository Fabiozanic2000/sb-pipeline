import os

RIGA_SHORTCONTENT = 9
cartella_dei_file = 'app/posts/en/'

for file in os.listdir('app/posts/en/'):
    percorso_file = os.path.join(cartella_dei_file, file)
    with open (percorso_file, 'r') as f:
        i = 0
        lunghezza_content = 0
        for riga in f:
            i += 1
            if riga.startswith("shortcontent:") and i == RIGA_SHORTCONTENT:
                shortcontent = riga[13:-1]
                lunghezza_shortcontent = len(shortcontent)
                spazi_shortcontent = len(shortcontent.split(' '))
            if (i == RIGA_SHORTCONTENT+1 or i == RIGA_SHORTCONTENT+3) and riga[0] != '\n':
                exit(1)
            if i == RIGA_SHORTCONTENT+2 and riga != "---\n":
                exit(1)
            if i >= RIGA_SHORTCONTENT+3:
                lunghezza_content += len(riga)

        if lunghezza_shortcontent >= lunghezza_content:
            exit(1)
        if spazi_shortcontent >= 100:
            exit(1)

exit(0)
