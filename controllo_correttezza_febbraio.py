import os

cartella_dei_file = 'app/posts/en/'

def controllo_correttezza(data):
    anno = int(data[-4:])
    mese_se_febbraio=data[:8]
    giorno_se_febbraio=data[9:11]
    if mese_se_febbraio != "February":
        return True
    if anno % 4 == 0 and (anno % 100 != 0 or anno % 400 == 0): #Se l'anno è bisestile
        if giorno_se_febbraio == "30" or giorno_se_febbraio == "31":
            return False
    else: #Se non è bisestile
        if giorno_se_febbraio == "29" or giorno_se_febbraio == "30" or giorno_se_febbraio == "31":
            return False
    return True


for file in os.listdir(cartella_dei_file):
    percorso_file = os.path.join(cartella_dei_file, file)
    with open(percorso_file, 'r') as f:
        for riga in f:
            if riga.startswith("date:"):
                if not controllo_correttezza(riga[6:-1]):
                    exit(1)

exit(0)

