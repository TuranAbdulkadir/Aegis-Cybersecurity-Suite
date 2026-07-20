
import socket
import concurrent.futures

class NetworkScanner:
    def __init__(self, target):
        self.target = target
        self.common_ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 3306, 3389, 8080, 8443]

    def scan_port(self, port):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((self.target, port))
        sock.close()
        if result == 0:
            return port
        return None

    def scan(self):
        print(f"[*] Starting TCP Connect Scan on {self.target}")
        open_ports = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            futures = [executor.submit(self.scan_port, port) for port in self.common_ports]
            for future in concurrent.futures.as_completed(futures):
                port = future.result()
                if port:
                    print(f"[+] Port {port} is OPEN")
                    open_ports.append(port)
        return open_ports
