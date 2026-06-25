import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

# In a real app, this key would be stored securely or loaded from an environment variable
KEY = b"ONLY_THE_SERVER_KNOWS_THIS_KEY_!" 
IV = os.urandom(16)
plaintext = b"user_id=999;admin=false"

padder = padding.PKCS7(128).padder()
padded_data = padder.update(plaintext) + padder.finalize()

encryptor = Cipher(algorithms.AES(KEY), modes.CBC(IV)).encryptor()
ciphertext = encryptor.update(padded_data) + encryptor.finalize()

# Save the outputs to disk so the attacker can intercept them
with open("cbc_iv.bin", "wb") as f: f.write(IV)
with open("cbc_ciphertext.bin", "wb") as f: f.write(ciphertext)
print("[✓] Script 1: CBC Ciphertext written to cbc_ciphertext.bin")
