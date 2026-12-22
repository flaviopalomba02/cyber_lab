# Installare prima da terminale (Linux/Debian/Ubuntu):
# sudo apt update && sudo apt install python3-cryptography -y

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa

# Generazione della chiave privata RSA a 2048 bit
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
)

# Estrazione della chiave pubblica
public_key = private_key.public_key()

# Esportazione della chiave privata in formato PEM
with open("private_key.pem", "wb") as f:
    f.write(
        private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        )
    )

# Esportazione della chiave pubblica in formato PEM
with open("public_key.pem", "wb") as f:
    f.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
    )

print("Chiavi RSA generate correttamente!")
print("Chiave privata: private_key.pem")
print("Chiave pubblica: public_key.pem")