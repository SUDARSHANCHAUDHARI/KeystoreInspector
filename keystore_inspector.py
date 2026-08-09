#!/usr/bin/env python3
"""
keystore_inspector.py — KeystoreInspector (SudarshanTechLabs)

Reads SHA-1 / SHA-256 / MD5 fingerprints (and validity) from a Java keystore via keytool —
the values you paste into Firebase / Google Sign-In / Play App Signing. Stdlib only.

The keystore password is never passed on the command line (that would be visible to `ps`).
It is read from the KEYSTORE_PASSWORD environment variable, or prompted securely, and piped
to keytool over stdin. The debug keystore uses its well-known public password automatically.

Usage:
  python3 keystore_inspector.py --debug                    # ~/.android/debug.keystore
  KEYSTORE_PASSWORD=… python3 keystore_inspector.py app.jks --alias upload
  python3 keystore_inspector.py app.jks --alias upload     # prompts for the password
  python3 keystore_inspector.py --about
"""
import os
import re
import sys
import getpass
import argparse
import subprocess
from pathlib import Path

W, B, DIM, G, Y, R = "\033[0m", "\033[1m", "\033[90m", "\033[32m", "\033[33m", "\033[31m"
ABOUT = ("\n  KeystoreInspector v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")
DEBUG_PW = "android"  # Google's documented public password for the debug keystore


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="KeystoreInspector — SHA fingerprints via keytool")
    ap.add_argument("keystore", nargs="?")
    ap.add_argument("--debug", action="store_true", help="use ~/.android/debug.keystore")
    ap.add_argument("--alias", default="")
    a = ap.parse_args()

    if a.debug:
        ks = Path.home() / ".android" / "debug.keystore"
        alias = a.alias or "androiddebugkey"
        pw = DEBUG_PW
    else:
        if not a.keystore:
            print("give a keystore path, or --debug"); sys.exit(2)
        ks = Path(a.keystore)
        alias = a.alias
        pw = os.environ.get("KEYSTORE_PASSWORD") or getpass.getpass("Keystore password: ")

    if not ks.is_file():
        print(f"{R}keystore not found: {ks}{W}"); sys.exit(1)

    # password piped over stdin — never on argv
    cmd = ["keytool", "-list", "-v", "-keystore", str(ks)]
    if alias:
        cmd += ["-alias", alias]
    r = subprocess.run(cmd, input=pw + "\n", capture_output=True, text=True)
    if r.returncode != 0:
        tail = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "?"
        print(f"{R}keytool failed:{W} {tail}")
        sys.exit(1)

    out = r.stdout
    def grab(label):
        m = re.search(rf'{label}:\s*([0-9A-Fa-f:]+)', out)
        return m.group(1) if m else "—"
    alias_m = re.search(r'Alias name:\s*(.+)', out)
    valid_m = re.search(r'until:\s*(.+)', out)

    print(f"\n{B}  KeystoreInspector — {ks.name}{W}")
    if alias_m:
        print(f"  alias : {alias_m.group(1).strip()}")
    print(f"  {B}SHA-256{W}: {grab('SHA256')}")
    print(f"  {B}SHA-1{W}  : {grab('SHA1')}")
    print(f"  MD5    : {grab('MD5')}")
    if valid_m:
        print(f"  {DIM}valid until: {valid_m.group(1).strip()}{W}")
    print()


if __name__ == "__main__":
    main()
