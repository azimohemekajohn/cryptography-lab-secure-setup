from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Original 
data = b""

# Generate AES key
key = get_random_bytes(16)

# Encrypt
cipher = AES.new(key, AES.MODE_EAX)
ciphertext, tag = cipher.encrypt_and_digest(data)

print("Encrypted Data:", ciphertext)

# Decrypt
cipher_dec = AES.new(key, AES.MODE_EAX, nonce=cipher.nonce)
plaintext = cipher_dec.decrypt(ciphertext)

print("Decrypted Data:", plaintext)
