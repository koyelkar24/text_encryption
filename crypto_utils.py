import base64

def derive_shift(key_str: str) -> int:
    """Derives a safe byte shift value (0-255) from the secret key."""
    if not key_str:
        return 0
    return sum(ord(char) for char in key_str) % 256

def encrypt_text(plain_text: str, secret_key: str) -> str:
    """Encrypts plain text by shifting its bytes and encoding to Base64."""
    if not plain_text:
        return ""
    
    shift = derive_shift(secret_key)
    # Convert text to raw bytes
    plain_bytes = plain_text.encode('utf-8')
    
    # Shift each byte safely within the 0-255 byte range
    encrypted_bytes = bytes([(b + shift) % 256 for b in plain_bytes])
    
    # Encode to Base64 string for presentation
    return base64.b64encode(encrypted_bytes).decode('utf-8')

def decrypt_text(cipher_text: str, secret_key: str) -> str:
    """Decodes the Base64 string and reverses the byte shift to recover text."""
    if not cipher_text:
        return ""
    
    try:
        shift = derive_shift(secret_key)
        # Decode the Base64 string back to shifted bytes
        encrypted_bytes = base64.b64decode(cipher_text.encode('utf-8'))
        
        # Reverse the byte shift
        decrypted_bytes = bytes([(b - shift) % 256 for b in encrypted_bytes])
        
        # Convert bytes back to readable UTF-8 text
        return decrypted_bytes.decode('utf-8')
    except Exception:
        return "ERROR: Decryption failed. Invalid Key or Corrupted Data."