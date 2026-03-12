import random

# Parameters for demonstration
N = 7      # Degree of the polynomial ring (small for simplicity)
p = 3      # Small modulus for message
q = 17     # Large modulus for encryption


def poly_add(a, b, mod):
    """Add two polynomials modulo mod."""
    return [(x + y) % mod for x, y in zip(a, b)]


def poly_sub(a, b, mod):
    """Subtract two polynomials modulo mod."""
    return [(x - y) % mod for x, y in zip(a, b)]


def poly_mul(a, b, mod):
    """Multiply polynomials modulo (x^N - 1, mod)."""
    res = [0] * N
    for i in range(N):
        for j in range(N):
            res[(i + j) % N] += a[i] * b[j]
    return [x % mod for x in res]


def poly_inv(f, mod):
    """Find a toy inverse under the chosen ring and modulus."""
    for trial in range(1, mod):
        t = [(trial if i == 0 else 0) for i in range(N)]
        test = poly_mul(f, t, mod)
        if test[0] % mod == 1 and all(x == 0 for x in test[1:]):
            return t
    for trial in range(mod, mod * 10):
        t = [(trial if i == 0 else 0) for i in range(N)]
        test = poly_mul(f, t, mod)
        if test[0] % mod == 1 and all(x == 0 for x in test[1:]):
            return t
    raise Exception("No inverse found!")


def keygen():
    """Generate a toy public/private key pair."""
    while True:
        f = [random.choice([-1, 0, 1]) for _ in range(N)]
        if sum(f) % p != 0 and sum(f) % q != 0:
            try:
                poly_inv(f, q)
                poly_inv(f, p)
                break
            except Exception:
                pass

    g = [random.choice([-1, 0, 1]) for _ in range(N)]
    fq_inv = poly_inv(f, q)
    fp_inv = poly_inv(f, p)

    h = poly_mul(fq_inv, g, q)
    h = [(p * x) % q for x in h]
    return f, fp_inv, h


def encrypt(msg_bits, h):
    """Encrypt a toy message polynomial."""
    m = [bit % p for bit in msg_bits]
    r = [random.choice([-1, 0, 1]) for _ in range(N)]
    return poly_add(poly_mul(r, h, q), m, q)


def decrypt(e, f, fp_inv, original_msg_len):
    """Decrypt and return only the original message length."""
    a = poly_mul(f, e, q)
    a_centered = [(x + q // 2) % q - q // 2 for x in a]
    b = [x % p for x in a_centered]
    m = poly_mul(fp_inv, b, p)
    return [x % p for x in m][:original_msg_len]


if __name__ == "__main__":
    print("=== Simplified NTRU-Like Cryptosystem Demo ===\n")

    f, fp_inv, h = keygen()
    print("Public key (h):", h)
    print("Private key (f):", f)

    msg = [1, 0, 1, 1, 0, 1, 0]
    original_msg_len = len(msg)
    print("\nOriginal message:", msg)

    if len(msg) < N:
        msg.extend([0] * (N - len(msg)))
    print("Padded message for encryption:", msg)

    e = encrypt(msg, h)
    print("Encrypted ciphertext:", e)

    dec = decrypt(e, f, fp_inv, original_msg_len)
    print("Decrypted message (truncated to original length):", dec)
