import os

cartella_dei_file = 'app/posts/en/'

def controllo_correttezza(data):
    anno = int(data[-4:])
    mese = data.split(' ')[0]
    giorno=data[len(mese)+1:len(mese)+3]
    if anno % 4 == 0 and (anno % 100 != 0 or anno % 400 == 0): #Se l'anno è bisestile
        if mese == "February" and (giorno == "30" or giorno == "31"):
            return False
    else: #Se non è bisestile
        if mese == "February" and (giorno== "29" or giorno == "30" or giorno == "31"):
            return False

    if mese in ["April", "June", "September", "November"] and giorno == "31":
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

