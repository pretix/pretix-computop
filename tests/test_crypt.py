import random
import string

from pretix_computop.crypt import decrypt, encrypt


def test_roundtrip_encryption():
    key = "".join(random.choice(string.ascii_lowercase) for i in range(32)).encode(
        "UTF-8"
    )
    input = "".join(random.choice(string.ascii_lowercase) for i in range(128))

    encrypted, length = encrypt(key, input)
    assert encrypted != input

    decrypted = decrypt(key, encrypted)
    assert decrypted == input
