from typing import Tuple

from base64 import b16decode, b16encode
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def encrypt(key: bytes, plaintext: str) -> Tuple[str, int]:
    cipher = Cipher(algorithms.Blowfish(key), mode=modes.ECB())
    encryptor = cipher.encryptor()

    padder = padding.PKCS7(algorithms.Blowfish.block_size).padder()
    padded_text = padder.update(plaintext.encode("UTF-8")) + padder.finalize()

    encrypted_text = encryptor.update(padded_text) + encryptor.finalize()
    return b16encode(encrypted_text).decode(), len(plaintext)


def decrypt(key: bytes, ciphertext: str):
    cipher = Cipher(algorithms.Blowfish(key), mode=modes.ECB())
    decryptor = cipher.decryptor()

    ciphertext_bytes = b16decode(ciphertext)
    padded_text = decryptor.update(ciphertext_bytes) + decryptor.finalize()

    unpadder = padding.PKCS7(algorithms.Blowfish.block_size).unpadder()

    try:
        unpadded_text = unpadder.update(padded_text) + unpadder.finalize()
    except ValueError:
        unpadded_text = (
            padded_text.rstrip()
        )  # sometimes bs and padding are wrong, we strip ending spaces then
    return unpadded_text.decode("UTF-8")
