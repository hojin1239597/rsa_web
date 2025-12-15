# rsa.py
import random, math

# --------------------
# 소수 관련
# --------------------
def is_prime(n, k=5):
    if n <= 3:
        return n == 2 or n == 3
    if n % 2 == 0:
        return False

    r, d = 0, n - 1
    while d % 2 == 0:
        d //= 2
        r += 1

    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def large_prime(bits=512):
    while True:
        num = random.getrandbits(bits) | 1
        if is_prime(num):
            return num


# --------------------
# 키 생성
# --------------------
def generate_rsa_key(bits=512):
    p = large_prime(bits)
    q = large_prime(bits)
    n = p * q
    phi = (p - 1) * (q - 1)

    while True:
        e = random.randrange(2, phi)
        if math.gcd(e, phi) == 1:
            break

    d = pow(e, -1, phi)
    return e, d, n


# --------------------
# 암호화
# --------------------
def rsa_encrypt_web(message: str, e: int, n: int):
    if message.isdigit():
        return pow(int(message), e, n), True
    else:
        return [pow(ord(ch), e, n) for ch in message], False


# --------------------
# 복호화
# --------------------
def rsa_decrypt_web(cipher, is_number: bool, d: int, n: int):
    if is_number:
        return str(pow(cipher, d, n))
    else:
        return ''.join(chr(pow(c, d, n)) for c in cipher)
