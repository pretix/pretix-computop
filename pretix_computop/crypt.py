from base64 import b16decode, b16encode
from typing import Tuple

from Crypto.Cipher import Blowfish
from Crypto.Util import Padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def encrypt(key: bytes, plaintext: str) -> Tuple[str, int]:
    cipher = Blowfish.new(key, Blowfish.MODE_ECB)
    bs = Blowfish.block_size
    padded_text = Padding.pad(plaintext.encode("UTF-8"), bs)
    encrypted_text = cipher.encrypt(padded_text)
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
