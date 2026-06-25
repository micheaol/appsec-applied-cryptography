import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

KEY = b"ONLY_THE_SERVER_KNOWS_THIS_KEY_!"
# Good Practice: Fresh unique IV generated automatically on execution
random_iv = os.urandom(16)
plaintext = b"CONFIDENTIAL_COMMAND_A"

padder = padding.PKCS7(128).padder()
padded = padder.update(plaintext) + padder.finalize()

ciphertext = Cipher(algorithms.AES(KEY), modes.CBC(random_iv)).encryptor().update(padded)

with open("random_iv_packet.bin", "wb") as f: f.write(ciphertext)
print("[✓] Script 3: Random IV Ciphertext packet saved.")
