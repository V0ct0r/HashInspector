#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HashInspector - password hash format identification utility.

Author: V0ct0r
GitHub: https://github.com/V0ct0r
Version: 1.0.0

Hash identification is heuristic and does not verify a password.
"""

import re

VERSION = "1.0.0"


def banner():
    print(r"""
    _   _           _     ___                           _
   | | | | __ _ ___| |__ |_ _|_ __  ___ _ __   ___  ___| |_ ___  _ __
   | |_| |/ _` / __| '_ \ | || '_ \/ __| '_ \ / _ \/ __| __/ _ \| '__|
   |  _  | (_| \__ \ | | || || | | \__ \ |_) |  __/ (__| || (_) | |
   |_| |_|\__,_|___/_| |_|___|_| |_|___/ .__/ \___|\___|\__\___/|_|
                                       |_|

   HashInspector v1.0.0
   by V0ct0r | github.com/V0ct0r
    """)


def identify_hash(value, salt="", field=""):
    value = value.strip()
    field = field.strip().lower()

    print("\n[*] Analyzing hash...\n")

    if not value:
        print("[!] Empty hash.")
        return

    algorithms = []
    hashcat_mode = None
    construction = None
    confidence = "Low"

    # Contextual match: this field/salt pattern is associated with Gibbon LMS.
    # The identification is not cryptographically verified.
    if (field == "passwordstrong" and salt
            and re.fullmatch(r"[a-fA-F0-9]{64}", value)):
        algorithms = ["Possible Gibbon LMS salted SHA-256"]
        hashcat_mode = "1420"
        construction = "SHA256(salt + password)"
        confidence = "Contextual (unverified)"
    elif value.startswith("pbkdf2:") or value.startswith("scrypt:"):
        algorithms = ["Werkzeug password hash"]
        construction = "Parameters embedded in hash"
        confidence = "High (format)"
    elif value.startswith(("$2a$", "$2b$", "$2y$")):
        algorithms = ["bcrypt"]
        confidence = "High (format)"
    elif value.startswith("$argon2"):
        algorithms = ["Argon2"]
        confidence = "High (format)"
    elif re.fullmatch(r"[a-fA-F0-9]{32}", value):
        algorithms = ["MD5", "NTLM", "Other 128-bit digest"]
    elif re.fullmatch(r"[a-fA-F0-9]{40}", value):
        algorithms = ["SHA-1", "Other 160-bit digest"]
    elif re.fullmatch(r"[a-fA-F0-9]{64}", value):
        algorithms = ["SHA-256", "Other 256-bit digest"]
    elif re.fullmatch(r"[a-fA-F0-9]{128}", value):
        algorithms = ["SHA-512", "Other 512-bit digest"]
    else:
        algorithms = ["Unknown or unsupported format"]

    print(f"[+] Input length : {len(value)} characters")
    print(f"[+] Possible type: {', '.join(algorithms)}")
    print(f"[+] Confidence   : {confidence}")

    if salt:
        print(f"[+] Salt         : {salt}")
    if construction:
        print(f"[+] Construction : {construction}")
    if hashcat_mode:
        print(f"[+] Hashcat mode : {hashcat_mode}")

    print("\n[+] Analysis completed.")
    print("[!] Identification is heuristic; verify against the application's implementation.")


def main():
    banner()
    try:
        value = input("[*] Enter hash: ").strip()
        field = input("[*] Field name (optional): ").strip()
        salt = input("[*] Salt (optional): ").strip()
        identify_hash(value, salt, field)
    except (KeyboardInterrupt, EOFError):
        print("\n[!] Analysis cancelled.")


if __name__ == "__main__":
    main()
