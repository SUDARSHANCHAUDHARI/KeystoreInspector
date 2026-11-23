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
CTRL = re.compile(r'[\x00-\x1f\x7f-\x9f]')


def clean(s):
    """Strip control chars (ANSI escapes) from keystore-derived text before printing."""
    return CTRL.sub("", s).strip()


def error_line(r):
    """keytool prints 'keytool error: …' on stdout; fall back to the last stderr/stdout line."""
    for line in (r.stdout + "\n" + r.stderr).splitlines():
        if "keytool error" in line:
            return clean(line)
    lines = (r.stderr.strip() or r.stdout.strip()).splitlines()
    return clean(lines[-1]) if lines else "?"


def parse(out):
    def grab(label):
        m = re.search(rf'{label}:\s*([0-9A-Fa-f:]+)', out)
        return m.group(1) if m else None
    alias_m = re.search(r'Alias name:\s*(.+)', out)
    valid_m = re.search(r'until:\s*(.+)', out)
    return {
        "alias": clean(alias_m.group(1)) if alias_m else None,
        "entries": len(re.findall(r'Alias name:', out)),
        "sha256": grab('SHA256'), "sha1": grab('SHA1'), "md5": grab('MD5'),
        "until": clean(valid_m.group(1)) if valid_m else None,
    }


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
        if not pw:
            print(f"{R}empty password — set KEYSTORE_PASSWORD or type it at the prompt{W}"); sys.exit(2)

    if not ks.is_file():
        print(f"{R}keystore not found: {ks}{W}"); sys.exit(1)

    # password piped over stdin — never on argv
    cmd = ["keytool", "-list", "-v", "-keystore", str(ks)]
    if alias:
        cmd += ["-alias", alias]
    try:
        r = subprocess.run(cmd, input=pw + "\n", capture_output=True, text=True)
    except FileNotFoundError:
        print(f"{R}keytool not found — install a JDK and put its bin/ on PATH{W}"); sys.exit(1)
    if r.returncode != 0:
        print(f"{R}keytool failed:{W} {error_line(r)}")
        sys.exit(1)

    p = parse(r.stdout)
    print(f"\n{B}  KeystoreInspector — {clean(ks.name)}{W}")
    if p["alias"]:
        print(f"  alias : {p['alias']}")
    print(f"  {B}SHA-256{W}: {p['sha256'] or '—'}")
    print(f"  {B}SHA-1{W}  : {p['sha1'] or '—'}")
    print(f"  MD5    : {p['md5'] or 'not shown by this keytool'}")
    if p["until"]:
        print(f"  {DIM}valid until: {p['until']}{W}")
    if p["entries"] > 1:
        print(f"  {Y}{p['entries']} entries in this keystore — showing the first; pass --alias{W}")
    print()


if __name__ == "__main__":
    main()
