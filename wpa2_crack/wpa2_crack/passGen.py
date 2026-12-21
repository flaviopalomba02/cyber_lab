#author Giuseppe Roberti
import hashlib
import itertools
import string
import random

def hash_password(password):
    """Hasha una password usando SHA-256"""
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def generate_random_passwords(count, length=8):
    """Genera password casuali di lunghezza specificata"""
    characters = string.ascii_lowercase + string.ascii_uppercase + string.digits
    passwords = set()
    
    while len(passwords) < count:
        password = ''.join(random.choices(characters, k=length))
        passwords.add(password)
    
    return passwords

def generate_similar_passwords(base_password, variations=1000):
    """Genera password simili alla password base con piccole variazioni"""
    characters = string.ascii_lowercase + string.ascii_uppercase + string.digits
    passwords = set()
    passwords.add(base_password)  # Aggiungi la password originale
    
    # Variazioni casuali
    for _ in range(variations):
        password_list = list(base_password)
        # Cambia 1-3 caratteri casuali
        num_changes = random.randint(1, 3)
        for _ in range(num_changes):
            pos = random.randint(0, len(password_list) - 1)
            password_list[pos] = random.choice(characters)
        passwords.add(''.join(password_list))
    
    return passwords

def save_passwords(passwords, filename_plain, filename_hashed):
    """Salva le password in due file: uno in chiaro e uno hashato"""
    with open(filename_plain, 'w') as f_plain, \
         open(filename_hashed, 'w') as f_hashed:
        
        for password in passwords:
            hashed = hash_password(password)
            f_plain.write(f"{password}\n")
            # Formato compatibile con Hashcat: hash:password
            f_hashed.write(f"{hashed}:{password}\n")

def main():
    # Password originale da includere
    original_password = "bxzm1037"
    
    print("=== Generatore Password per Ethical Hacking ===")
    print(f"Password originale: {original_password}")
    print(f"Hash SHA-256: {hash_password(original_password)}\n")
    
    # Scegli il metodo di generazione
    print("Opzioni:")
    print("1. Password casuali (veloce, più varietà)")
    print("2. Password simili alla originale (più realistico)")
    print("3. Entrambi")
    
    choice = input("\nScegli opzione (1/2/3): ")
    num_passwords = int(input("Quante password generare? (consigliato 10000-100000): "))
    
    all_passwords = set()
    all_passwords.add(original_password)  # Assicura che la password originale sia inclusa
    
    if choice in ['1', '3']:
        print(f"\nGenerando {num_passwords} password casuali...")
        random_passwords = generate_random_passwords(num_passwords, length=8)
        all_passwords.update(random_passwords)
    
    if choice in ['2', '3']:
        print(f"\nGenerando variazioni della password originale...")
        similar_passwords = generate_similar_passwords(original_password, num_passwords // 2)
        all_passwords.update(similar_passwords)
    
    print(f"\nTotale password generate: {len(all_passwords)}")
    print("Hashing delle password in corso...")
    
    # Salva i file
    save_passwords(all_passwords, 
                   'passwords_plain.txt', 
                   'passwords_hashed.txt')
    
    print("\n✓ File creati con successo:")
    print("  - passwords_plain.txt (password in chiaro)")
    print("  - passwords_hashed.txt (hash SHA-256)")
    print("\nFormato file hashato: hash:password")
    print("Compatibile con Hashcat per testing")

if __name__ == "__main__":
    main()
