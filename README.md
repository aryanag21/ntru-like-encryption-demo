# Simplified NTRU-Like Encryption Demo

This project demonstrates a small, educational implementation of an NTRU-like lattice-based encryption scheme in Python.

## Important Accuracy Note

This is not a production cryptosystem and not a full quantum communication system.
It is best described as a simplified post-quantum cryptography demo built for learning and experimentation.

## Overview

The implementation includes:

- polynomial addition, subtraction, and multiplication modulo `x^N - 1`
- a naive polynomial inverse search for toy parameters
- key generation with small random polynomials
- encryption using a public key
- decryption using a private key and modular reduction

The current parameters are intentionally small so the logic is easy to follow.

## Files

- `encryption_code.txt`: original coursework source file
- `ntru_demo.py`: same implementation with a Python filename for easier execution

## How to Run

```bash
python ntru_demo.py
```

The script prints:

- generated public and private keys
- original message
- padded message
- ciphertext
- decrypted message

## Limitations

- Uses toy parameters, not secure parameters
- Inverse computation is intentionally naive
- Intended only for concept demonstration
- Should not be used for real encryption

## Resume Summary

Built a Python demonstration of an NTRU-like lattice cryptosystem with polynomial-ring arithmetic, key generation, encryption, and decryption to explore post-quantum cryptography concepts.

## Suggested GitHub Repo Name

`ntru-like-encryption-demo`

## Notes for GitHub

- Safe to publish: `ntru_demo.py`, original source, this README, `REFERENCES.md`, `LICENSE`
- Present it as an educational cryptography demo, not as a deployable security system
