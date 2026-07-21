# Aegis Cybersecurity Suite

> A modular, hand-crafted cybersecurity command-line toolkit for Blue Team operations.

![Python](https://img.shields.io/badge/Language-Python%203.10+-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Features

| Module | Description |
|--------|-------------|
| `aegis/modules/crypto/aes_vault.py` | AES-256-CBC file encryption using the `cryptography` library |
| `aegis/modules/crypto/hash_analyzer.py` | Multi-algorithm file hashing (MD5, SHA-1, SHA-256) |
| `aegis/modules/network/scanner.py` | Multi-threaded TCP port scanner |
| `aegis/modules/network/pcap_analyzer.py` | PCAP file parser |
| `aegis/modules/forensics/exif_extractor.py` | EXIF metadata extraction from images |
| `aegis/modules/forensics/pdf_analyzer.py` | PDF malicious JavaScript scanner |
| `aegis/modules/osint/dns_enum.py` | DNS subdomain bruteforce enumeration |
| `aegis/modules/logs/apache_hunter.py` | Apache/Nginx log threat hunting (SQL Injection, XSS) |

## Usage

```bash
python aegis_cli.py --module network --target 192.168.1.1
python aegis_cli.py --module crypto --target secret.txt
python aegis_cli.py --module logs --target /var/log/apache2/access.log
```

## License

MIT License (c) 2025 Abdulkadir Turan
