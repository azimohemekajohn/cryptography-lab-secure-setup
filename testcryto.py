from Crypto.Random import get_random_bytes
from Crypto.Hash import SHA256

key = get_random_bytes(16)
print("Random key:", key)

data = b"Environment setup verification"
hash_obj = SHA256.new(data=data)
print("SHA-256 Hash:", hash_obj.hexdigest())
