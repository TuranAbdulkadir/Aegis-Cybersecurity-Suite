#!/usr/bin/env python3
import argparse
import sys
from aegis.core.engine import AegisEngine

def banner():
    print('''
    █████╗ ███████╗ ██████╗ ██╗███████╗
   ██╔══██╗██╔════╝██╔════╝ ██║██╔════╝
   ███████║█████╗  ██║  ███╗██║███████╗
   ██╔══██║██╔══╝  ██║   ██║██║╚════██║
   ██║  ██║███████╗╚██████╔╝██║███████║
   ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═╝╚══════╝
   AEGIS CYBERSECURITY SUITE v1.0 - The Ultimate Defensive Toolkit
    ''')

def main():
    banner()
    parser = argparse.ArgumentParser(description="Aegis Cybersecurity Suite")
    parser.add_argument("--module", type=str, help="Module to execute (e.g., crypto, network, forensics, osint, logs)")
    parser.add_argument("--target", type=str, help="Target IP, File, or Domain")
    args = parser.parse_args()
    
    if not args.module:
        parser.print_help()
        sys.exit(1)
        
    engine = AegisEngine()
    engine.run(args.module, args.target)

if __name__ == "__main__":
    main()
