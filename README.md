# HashInspector

A lightweight Python tool for identifying possible password hash formats, hashing algorithms, and application-specific schemes.

Developed by [V0ct0r](https://github.com/V0ct0r).

## Features

- Recognizes common formats such as bcrypt, Argon2, and Werkzeug PBKDF2/scrypt.
- Suggests possible algorithms for hexadecimal hashes based on their length.
- Supports optional field names and salts for additional context.
- Includes contextual detection for Gibbon LMS `passwordStrong` hashes.
- Displays identification confidence and format details.
- Runs on Windows and Linux without external Python dependencies.

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/V0ct0r/HashInspector.git
```

**2. Navigate to the project directory**

```bash
cd HashInspector
```

**3. Check your Python installation**

```bash
python3 --version
```

On Windows, use `python --version` instead.

## Usage

**Basic usage (Kali Linux / Linux)**

```bash
python3 HashInspector.py
```

**Windows PowerShell**

```powershell
python .\HashInspector.py
```

**Interactive mode**

When the program starts, it asks for three values:

```text
[*] Enter hash: <HASH>
[*] Field name (optional): <FIELD_NAME>
[*] Salt (optional): <SALT>
```

The field name and salt are optional. Press Enter to leave either field blank.

## Example Output

Example using a Gibbon LMS-style `passwordStrong` field:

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

*The output illustrates a contextual identification. It does not prove the algorithm or recover a password.*

## How It Works

HashInspector examines the input for recognizable prefixes, hexadecimal lengths, and optional application-specific context.

For example, a 64-character hexadecimal string may be a SHA-256 digest, but its length alone cannot establish the algorithm. Providing a known field name and salt can narrow the possibilities without confirming them cryptographically.

The tool does not crack hashes or verify candidate passwords.

## Requirements

- Python 3.8 or newer.
- Windows or Linux.
- No additional Python packages.

## Disclaimer

This project is intended for educational purposes, password auditing, and authorized security assessments only.

Hash identification is heuristic. Verify any security finding against the relevant application's implementation.

## Author

**V0ct0r**

GitHub: https://github.com/V0ct0r
