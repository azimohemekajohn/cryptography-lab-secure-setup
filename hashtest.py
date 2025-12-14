# Import the hashlib library (it comes with Python)
import hashlib

# Create a message to hash (you can change this text)
message = "Learning cryptography is fun!"

# Create a SHA256 hash object
hash_object = hashlib.sha256()

# Update the hash object with our message
hash_object.update(message.encode('utf-8'))

# Get the hash result in hexadecimal format
hash_result = hash_object.hexdigest()

# Print everything neatly
print("=" * 50)
print("SHA256 HASH VERIFICATION")
print("=" * 50)
print(f"Original Message: '{message}'")
print(f"SHA256 Hash: {hash_result}")
print(f"Hash Length: {len(hash_result)} characters")
print("=" * 50)

# Check if it's 64 characters (SHA256 should be)
if len(hash_result) == 64:
    print("✓ SUCCESS: Hash is 64 characters (correct for SHA256)")
else:
    print("✗ ERROR: Hash is not 64 characters")