
import re

class ApacheHunter:
    def __init__(self):
        self.sql_injection_patterns = [
            re.compile(r"(?i)(union\s+select|select\s+.*\s+from|insert\s+into|drop\s+table)"),
            re.compile(r"(?i)('.*?OR.*?'.*?='|'.*?AND.*?'.*?=')")
        ]
        self.xss_patterns = [
            re.compile(r"(?i)(<script>|javascript:|onerror=|onload=)")
        ]

    def analyze(self, log_path):
        print(f"[*] Hunting threats in {log_path}")
        try:
            with open(log_path, 'r') as f:
                for line_num, line in enumerate(f, 1):
                    for p in self.sql_injection_patterns:
                        if p.search(line):
                            print(f"[!] SQL Injection detected on line {line_num}: {line.strip()}")
                    for p in self.xss_patterns:
                        if p.search(line):
                            print(f"[!] XSS detected on line {line_num}: {line.strip()}")
        except Exception as e:
            print(f"[-] Error parsing logs: {e}")
