cipher = bytes.fromhex("PASTE_HEX_HERE")

for key in range(256):
    plain = bytes(b ^ key for b in cipher)
    if plain.startswith(b"L3m0n{"):
        print(hex(key), plain.decode())