
import socket
class DNSRecon:
    def resolve_subdomains(self, domain, wordlist_path):
        print(f"[*] Starting DNS Bruteforce on {domain}")
        found = []
        try:
            with open(wordlist_path, 'r') as f:
                for sub in f.readlines():
                    sub = sub.strip()
                    target = f"{sub}.{domain}"
                    try:
                        ip = socket.gethostbyname(target)
                        print(f"[+] Found {target} -> {ip}")
                        found.append(target)
                    except:
                        pass
        except FileNotFoundError:
            print("[-] Wordlist not found.")
        return found
