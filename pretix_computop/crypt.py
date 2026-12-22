from base64 import b16decode, b16encode
from typing import Tuple

from Crypto.Cipher import Blowfish
from Crypto.Util import Padding
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def encrypt(key: bytes, plaintext: str) -> Tuple[str, int]:
    cipher = Cipher(algorithms.Blowfish(key), mode=modes.ECB())
    encryptor = cipher.encryptor()

    padder = padding.PKCS7(algorithms.Blowfish.block_size).padder()
    padded_text = padder.update(plaintext.encode("UTF-8")) + padder.finalize()

    encrypted_text = encryptor.update(padded_text) + encryptor.finalize()
    return b16encode(encrypted_text).decode(), len(plaintext)

def decrypt(key: bytes, ciphertext):
    cipher = Blowfish.new(key, Blowfish.MODE_ECB)
    bs = Blowfish.block_size
    ciphertext_bytes = b16decode(ciphertext)
    decrypted_text = cipher.decrypt(ciphertext_bytes)
    try:
        unpadded_text = Padding.unpad(decrypted_text, bs)
    except ValueError:
        unpadded_text = (
            decrypted_text.rstrip()
        )  # sometimes bs and padding are wrong, we strip ending spaces then
    return unpadded_text.decode("UTF-8")
