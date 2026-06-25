import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Server key simulation
KEY_256 = b"SERVER_SECRET_KEY_FOR_VAULT_GCM_" 
NONCE = os.urandom(12)
plaintext = b"user_id=999;admin=false"

aesgcm = AESGCM(KEY_256)
ciphertext_with_tag = aesgcm.encrypt(NONCE, plaintext, None)

# Save to disk
with open("gcm_nonce.bin", "wb") as f: f.write(NONCE)
with open("gcm_ciphertext.bin", "wb") as f: f.write(ciphertext_with_tag)
print("[✓] Script 2: GCM Ciphertext written to gcm_ciphertext.bin")
