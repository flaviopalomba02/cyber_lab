from cryptography.fernet import Fernet  # Importa la classe Fernet per la crittografia

def main():
    # --- PARTE 1: GENERAZIONE DELLA CHIAVE ---
    
    # Generiamo una chiave casuale sicura. 
    # Fernet.generate_key() crea una sequenza di byte crittograficamente sicura.
    key = Fernet.generate_key()

    # --- PARTE 2: SALVATAGGIO DELLA CHIAVE ---
    
    # Utilizziamo l'istruzione 'with' per gestire l'apertura del file.
    # 'key.txt' è il nome del file che conterrà il nostro segreto.
    # 'wb' (Write Binary) è fondamentale: le chiavi sono sequenze di byte, non testo semplice.
    with open('key.txt', 'wb') as f:
        # Scriviamo la chiave nel file. 
        # Da questo momento, chiunque abbia accesso a questo file può decifrare i tuoi dati.
        f.write(key)
    
    # Messaggio di feedback per l'utente
    print("Chiave generata e salvata correttamente in 'key.txt'.")
    print(f"Contenuto della chiave: {key.decode()}") # .decode() serve solo per stamparla a video come stringa

# Punto di ingresso del programma
if __name__ == "__main__":
    main()
