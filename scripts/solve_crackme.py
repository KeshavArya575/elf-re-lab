#!/usr/bin/env python3
"""Keygen / solver derived from statically reversing targets/03_crackme_license.c."""
import subprocess
import sys

EXPECTED = [
    0xf1, 0xfd, 0xb9, 0x20, 0x08, 0x40, 0x91, 0x78, 0x28, 0xfd, 0x9d, 0xa1, 0xa5, 0xa1
]


def ror8(v: int, r: int) -> int:
    return ((v >> r) | (v << (8 - r))) & 0xFF


def recover_key(expected: list[int]) -> str:
    chars = []
    for i, target in enumerate(expected):
        unrotated = ror8(target, 2)
        plain = unrotated ^ ((0x37 + i * 3) & 0xFF)
        chars.append(chr(plain))
    return "".join(chars)


if __name__ == "__main__":
    key = recover_key(EXPECTED)
    print(f"Recovered license key: {key}")
    if len(sys.argv) > 1:
        res = subprocess.run([sys.argv[1], key], capture_output=True, text=True)
        print(f"Binary exit={res.returncode} output={res.stdout.strip()}")
        sys.exit(res.returncode)
