#!/usr/bin/env python3
# ==========================================================
#   L3m0n CTF 2026  -  Snake Charmer
#   The snake only dances for the right password.
# ==========================================================

SECRET = [161, 25, 72, 72, 27, 21, 29, 21, 70, 69, 20, 73, 72, 72, 18, 72, 72, 21, 27, 29, 73, 18, 71, 29, 23, 24, 18, 24, 18, 20, 22, 20, 20, 95, 80, 18, 81, 23, 110]


def charm(password):
    # Step 1: the snake likes things backwards
    step1 = password[::-1]

    # Step 2: every character climbs three steps up the ASCII ladder
    step2 = [ord(c) + 3 for c in step1]

    # Step 3: then gets flipped with a magic number
    step3 = [n ^ 0x21 for n in step2]

    return step3 == SECRET


if __name__ == "__main__":
    print("~~~ The snake is listening... ~~~")
    guess = input("Play your tune (password): ").strip()
    if charm(guess):
        print("The snake dances! Your password is the flag.")
    else:
        print("Hissss! Wrong tune.")





# Reverse 
from snake_charmer import SECRET

undo3 = [n ^ 0x21 for n in SECRET]
undo2 = [n - 3 for n in undo3]
undo1 = "".join(chr(n) for n in undo2)[::-1]

print(undo1)
