from cryptography.fernet import Fernet  # Libreria per la crittografia simmetrica
import os  # Libreria per interagire con il sistema operativo e i file

def encrypt_files_in_directory(directory, key_file):
    """
    Funzione che scansiona una cartella e cifra ogni file trovato usando una chiave specifica.
    """
    targets = []

    # os.walk attraversa l'albero delle directory. 
    # Il ciclo for estrae i nomi dei file (f) presenti nella cartella specificata.
    for _, _, f in os.walk(directory):
        targets.extend(f)  # Aggiunge i nomi dei file trovati alla nostra lista 'targets'
    
    print("Files to encrypt:", targets)

    # LETTURA DELLA CHIAVE:
    # Apriamo il file 'key.txt' in modalità 'rb' (Read Binary).
    # È essenziale che la chiave sia stata generata precedentemente.
    with open(key_file, 'rb') as file:
        key = file.read()

    # Inizializziamo l'oggetto Fernet con la chiave letta. 
    # Questo oggetto 'f' contiene i metodi per criptare e decriptare.
    f = Fernet(key)

    # CICLO DI CIFRATURA:
    for target in targets:
        # 1. LETTURA DEL FILE ORIGINALE
        # Costruiamo il percorso completo (directory/nomefile) e leggiamo i dati grezzi.
        with open(f'{directory}/{target}', 'rb') as fil:
            content = fil.read()
            
            # 2. CIFRATURA DEI DATI
            # Il metodo .encrypt() trasforma il contenuto in un 'token' Fernet illeggibile.
            encrypted_content = f.encrypt(content)

        # 3. SOVRASCRITTURA (MOLTO IMPORTANTE)
        # Apriamo lo STESSO file in modalità 'wb' (Write Binary).
        # Questo sovrascrive il file originale con la versione criptata.
        with open(f'{directory}/{target}', 'wb') as file_:
            file_.write(encrypted_content)

# Punto di esecuzione principale
if __name__ == "__prmain__":
    directory = 'targets'  # La cartella che contiene i file da proteggere
    key_file = 'key.txt'   # Il file contenente la chiave segreta
    
    # Esecuzione della logica
    encrypt_files_in_directory(directory, key_file)