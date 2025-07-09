import os

cartella_dei_file = 'app/posts/en/'

lista_tag = {
    1:"title:",
    2:"subtitle:",
    3:"author:",
    4:"author_image:",
    5:"date:",
    6:"image",
    7:"permalink",
    8:"tags:",
    9:"shortcontent:"
}


for file in os.listdir(cartella_dei_file):
    percorso_file = os.path.join(cartella_dei_file, file)
    with open (percorso_file, 'r') as f:
        num_riga = 0
        for riga in f:
            num_riga += 1
            if num_riga <= 9:
                if not riga.startswith(lista_tag[num_riga]):
                    exit(1)

exit(0)