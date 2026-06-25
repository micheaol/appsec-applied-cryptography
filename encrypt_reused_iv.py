import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

KEY = b"ONLY_THE_SERVER_KNOWS_THIS_KEY_!"
# Flawed Architecture: Hardcoded fixed IV reused across runs
REUSED_STATIC_IV = b"STATIC_IV_VECTOR" 
plaintext = b"CONFIDENTIAL_COMMAND_A"

padder = padding.PKCS7(128).padder()
padded = padder.update(plaintext) + padder.finalize()

ciphertext = Cipher(algorithms.AES(KEY), modes.CBC(REUSED_STATIC_IV)).encryptor().update(padded)

with open("reused_iv_packet.bin", "wb") as f: f.write(ciphertext)
print("[✓] Script 4: Reused IV Ciphertext packet saved.")
