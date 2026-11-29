# HashInspector

A lightweight Python CLI for identifying **possible password hash formats** from prefixes, lengths and optional application context.

**Author:** [V0ct0r](https://github.com/V0ct0r) · **Version:** 1.0.0

## Features

- Recognizes bcrypt, Argon2 and Werkzeug `pbkdf2:` / `scrypt:` prefixes.
- Suggests candidate algorithms for 32-, 40-, 64- and 128-character hexadecimal digests.
- Accepts an optional field name and salt to provide context-specific hints.
- Includes a contextual rule for the `passwordStrong` field used by Gibbon LMS.
- Runs on Windows and Linux with **no third-party Python packages**.

> **Important:** HashInspector performs **heuristic identification**, not cracking or cryptographic verification. Several algorithms share digest lengths. A field name and a salt are clues, not definitive proof of an algorithm.

## Requirements

Python 3.8 or newer.

## Installation

```bash
git clone https://github.com/V0ct0r/HashInspector.git
cd HashInspector
```

## Usage

On Kali Linux / other Linux distributions:

```bash
python3 HashInspector.py
```

On Windows PowerShell:

```powershell
python .\HashInspector.py
```

The script asks for a hash, an optional field name and an optional salt.

### Example: application-specific context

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

The Hashcat mode is shown as a **format hint** only. Confirm the actual construction from the application's source code before relying on it.

## Supported patterns

| Pattern | Identification |
| --- | --- |
| `$2a$`, `$2b$`, `$2y$` | bcrypt |
| `$argon2...` | Argon2 |
| `pbkdf2:...` / `scrypt:...` | Werkzeug formats |
| 32 hexadecimal characters | MD5, NTLM or another 128-bit digest |
| 40 hexadecimal characters | SHA-1 or another 160-bit digest |
| 64 hexadecimal characters | SHA-256 or another 256-bit digest |
| 128 hexadecimal characters | SHA-512 or another 512-bit digest |
| `passwordStrong` + salt + 64 hex characters | Possible Gibbon LMS salted SHA-256 |

## Disclaimer

For education and authorized security assessment only. Do not treat format guesses as verified findings.

## Author

[V0ct0r](https://github.com/V0ct0r)
