import hashlib
import hmac
import os

from Crypto.Cipher import DES3
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, rsa
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def strong(iv):
    key = os.urandom(32)
    return Cipher(algorithms.AES(key), modes.CBC(iv))  # @cbom AES-256-CBC


def weak(key, iv, data):
    Cipher(algorithms.TripleDES(key), modes.ECB())  # @cbom 3DES-ECB
    DES3.new(key, DES3.MODE_CBC, iv)  # @cbom 3DES-CBC
    hashlib.md5(data)  # @cbom MD5
    hashlib.sha1(data)  # @cbom SHA-1
    rsa.generate_private_key(public_exponent=65537, key_size=1024)  # @cbom RSA-1024


def other(secret, data):
    ec.generate_private_key(ec.SECP384R1())  # @cbom EC-P-384
    hmac.new(secret, data, hashlib.sha256)  # @cbom HMAC-SHA-256
    PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=b"salt", iterations=1000)  # @cbom PBKDF2-SHA-256
