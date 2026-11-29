<div align="center">

# HashInspector

**A lightweight Python tool for identifying password hash formats and possible hashing algorithms.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-555555)
![Version](https://img.shields.io/badge/Version-1.0.0-555555)

Developed by [V0ct0r](https://github.com/V0ct0r)

</div>

---

## Overview

HashInspector examines password hash strings to suggest possible algorithms based on their format, length, and recognizable prefixes. Optional field names and salts provide additional context for application-specific formats, including Gibbon LMS.

> Hash identification is heuristic. Matching a format does not prove which algorithm generated a hash, and this tool does not recover passwords.

## Features

- Recognizes bcrypt, Argon2, and Werkzeug PBKDF2/scrypt formats
- Suggests possible algorithms for hexadecimal digests by length
- Accepts optional field names and salts for contextual analysis
- Detects possible Gibbon LMS `passwordStrong` hash formats
- Displays identification confidence and additional hash details
- Uses only the Python standard library

## Installation

Requires **Python 3.8+**. No external packages are needed.

```bash
git clone https://github.com/V0ct0r/HashInspector.git
cd HashInspector
```

The tool runs on **Kali Linux, other Linux distributions, and Windows**.

## Usage

**Start HashInspector on Kali Linux / Linux:**

```bash
python3 HashInspector.py
```

**On Windows (PowerShell):**

```powershell
python .\HashInspector.py
```

**Interactive input:**

```text
[*] Enter hash: <HASH>
[*] Field name (optional): <FIELD_NAME>
[*] Salt (optional): <SALT>
```

Press Enter to skip either optional field.

### Supported patterns

| Input pattern | Possible identification |
| --- | --- |
| 32 hexadecimal characters | MD5, NTLM, or another 128-bit digest |
| 40 hexadecimal characters | SHA-1 or another 160-bit digest |
| 64 hexadecimal characters | SHA-256 or another 256-bit digest |
| 128 hexadecimal characters | SHA-512 or another 512-bit digest |
| `$2a$`, `$2b$`, `$2y$` | bcrypt |
| `$argon2...` | Argon2 |
| `pbkdf2:...`, `scrypt:...` | Werkzeug password hash |
| `passwordStrong` + salt + 64 hex characters | Possible Gibbon LMS salted SHA-256 |

### Example output

```text
[*] Enter hash: 067f746faca44f170c6cd9d7c4bdac6bc342c608687733f80ff784242b0b0c03
[*] Field name (optional): passwordStrong
[*] Salt (optional): /aACFhikmNopqrRTVz2489

[*] Analyzing hash...

[+] Input length : 64 characters
[+] Possible type: Possible Gibbon LMS salted SHA-256
[+] Confidence   : Contextual (unverified)
[+] Salt         : /aACFhikmNopqrRTVz2489
[+] Construction : SHA256(salt + password)
[+] Hashcat mode : 1420

[+] Analysis completed.
[!] Identification is heuristic; verify against the application's implementation.
```

*Illustrative output; exact messages may vary with the script version.*

## Notes

- Hash length by itself cannot uniquely identify a hashing algorithm.
- Contextual rules narrow possibilities but are not cryptographic proof.
- Input hashes and salts are analyzed locally; no online lookup is performed.
- HashInspector identifies formats only; it does not crack hashes or decrypt passwords.

## Responsible use

This project is intended for education, password auditing, and security assessments performed with explicit authorization. Avoid publishing real password hashes or other sensitive data in issues, screenshots, or example files.

---

<div align="center">

**[V0ct0r](https://github.com/V0ct0r)** · HashInspector v1.0.0

</div>
