from Crypto.Random import get_random_bytes

# Generate a 128-bit (16 bytes) AES key
key = get_random_bytes(16)

print("Generated AES Key:", key)
