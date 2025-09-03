#!/usr/bin/env python3
"""
Enhanced Port Scanner
A comprehensive port scanning tool written in Python3

Features:
- Single IP and port scanning
- CIDR range scanning
- Port range scanning
- List of ports scanning
- List of IPs scanning
- Configurable timeout
- Verbose output
- Export results to file
"""

import socket
import ipaddress
import argparse
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Tuple, Optional
import json
import csv


class PortScanner:
    def __init__(self, timeout: float = 1.0, verbose: bool = False):
        """
        Initialize the port scanner
        
        Args:
            timeout: Connection timeout in seconds
            verbose: Enable verbose output
        """
        self.timeout = timeout
        self.verbose = verbose
        self.results = []
        
    def scan_port(self, ip: str, port: int) -> Tuple[str, int, bool, str]:
        """
        Scan a single port on a single IP
        
        Args:
            ip: Target IP address
            port: Target port number
            
        Returns:
            Tuple of (ip, port, is_open, service_name)
        """
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(self.timeout)
            
            result = sock.connect_ex((ip, port))
            sock.close()
            
            if result == 0:
                service_name = self.get_service_name(port)
                if self.verbose:
                    print(f"[+] {ip}:{port} - OPEN ({service_name})")
                return ip, port, True, service_name
            else:
                if self.verbose:
                    print(f"[-] {ip}:{port} - CLOSED")
                return ip, port, False, ""
                
        except socket.error as e:
            if self.verbose:
                print(f"[!] {ip}:{port} - ERROR: {e}")
            return ip, port, False, f"ERROR: {e}"
        except Exception as e:
            if self.verbose:
                print(f"[!] {ip}:{port} - UNEXPECTED ERROR: {e}")
            return ip, port, False, f"UNEXPECTED ERROR: {e}"
    
    def get_service_name(self, port: int) -> str:
        """
        Get common service name for a port
        
        Args:
            port: Port number
            
        Returns:
            Service name string
        """
        common_ports = {
            21: "FTP",
            22: "SSH",
            23: "Telnet",
            25: "SMTP",
            53: "DNS",
            80: "HTTP",
            110: "POP3",
            143: "IMAP",
            443: "HTTPS",
            993: "IMAPS",
            995: "POP3S",
            1433: "MSSQL",
            3306: "MySQL",
            3389: "RDP",
            5432: "PostgreSQL",
            5900: "VNC",
            6379: "Redis",
            8080: "HTTP-Alt",
            8443: "HTTPS-Alt",
            27017: "MongoDB"
        }
        return common_ports.get(port, "Unknown")
    
    def parse_ip_range(self, ip_input: str) -> List[str]:
        """
        Parse IP input to list of IPs
        
        Args:
            ip_input: IP address, CIDR range, or comma-separated list
            
        Returns:
            List of IP addresses
        """
        ips = []
        
        # Handle comma-separated IPs
        if ',' in ip_input:
            for ip in ip_input.split(','):
                ips.extend(self.parse_ip_range(ip.strip()))
            return ips
        
        # Handle CIDR notation
        if '/' in ip_input:
            try:
                network = ipaddress.ip_network(ip_input, strict=False)
                return [str(ip) for ip in network.hosts()]
            except ValueError as e:
                print(f"Error parsing CIDR range {ip_input}: {e}")
                return []
        
        # Single IP
        try:
            ipaddress.ip_address(ip_input)
            return [ip_input]
        except ValueError as e:
            print(f"Error parsing IP address {ip_input}: {e}")
            return []
    
    def parse_port_range(self, port_input: str) -> List[int]:
        """
        Parse port input to list of ports
        
        Args:
            port_input: Port number, port range, or comma-separated list
            
        Returns:
            List of port numbers
        """
        ports = []
        
        # Handle comma-separated ports
        if ',' in port_input:
            for port in port_input.split(','):
                ports.extend(self.parse_port_range(port.strip()))
            return ports
        
        # Handle port range (e.g., 1-1024)
        if '-' in port_input:
            try:
                start, end = map(int, port_input.split('-'))
                if start > end:
                    start, end = end, start
                return list(range(start, end + 1))
            except ValueError as e:
                print(f"Error parsing port range {port_input}: {e}")
                return []
        
        # Single port
        try:
            port = int(port_input)
            if 1 <= port <= 65535:
                return [port]
            else:
                print(f"Port {port} is out of range (1-65535)")
                return []
        except ValueError as e:
            print(f"Error parsing port {port_input}: {e}")
            return []
    
    def scan_targets(self, ips: List[str], ports: List[int], max_workers: int = 100) -> List[dict]:
        """
        Scan multiple IPs and ports using threading
        
        Args:
            ips: List of IP addresses to scan
            ports: List of ports to scan
            max_workers: Maximum number of concurrent threads
            
        Returns:
            List of scan results
        """
        total_scans = len(ips) * len(ports)
        completed_scans = 0
        
        print(f"Starting scan of {len(ips)} IP(s) and {len(ports)} port(s)")
        print(f"Total scans: {total_scans}")
        print(f"Timeout: {self.timeout}s")
        print("-" * 50)
        
        start_time = time.time()
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # Submit all scan tasks
            future_to_scan = {
                executor.submit(self.scan_port, ip, port): (ip, port)
                for ip in ips for port in ports
            }
            
            # Process completed scans
            for future in as_completed(future_to_scan):
                ip, port, is_open, service = future.result()
                completed_scans += 1
                
                if is_open:
                    result = {
                        'ip': ip,
                        'port': port,
                        'status': 'OPEN',
                        'service': service,
                        'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
                    }
                    self.results.append(result)
                
                # Progress indicator
                if completed_scans % 100 == 0 or completed_scans == total_scans:
                    progress = (completed_scans / total_scans) * 100
                    print(f"Progress: {completed_scans}/{total_scans} ({progress:.1f}%)")
        
        end_time = time.time()
        scan_duration = end_time - start_time
        
        print("-" * 50)
        print(f"Scan completed in {scan_duration:.2f} seconds")
        print(f"Found {len(self.results)} open ports")
        
        return self.results
    
    def export_results(self, filename: str, format: str = 'txt'):
        """
        Export scan results to file
        
        Args:
            filename: Output filename
            format: Output format ('txt', 'json', 'csv')
        """
        if not self.results:
            print("No results to export")
            return
        
        try:
            if format == 'json':
                with open(filename, 'w') as f:
                    json.dump(self.results, f, indent=2)
            elif format == 'csv':
                with open(filename, 'w', newline='') as f:
                    writer = csv.DictWriter(f, fieldnames=self.results[0].keys())
                    writer.writeheader()
                    writer.writerows(self.results)
            else:  # txt format
                with open(filename, 'w') as f:
                    f.write("Port Scan Results\n")
                    f.write("=" * 50 + "\n\n")
                    for result in self.results:
                        f.write(f"IP: {result['ip']}\n")
                        f.write(f"Port: {result['port']}\n")
                        f.write(f"Status: {result['status']}\n")
                        f.write(f"Service: {result['service']}\n")
                        f.write(f"Timestamp: {result['timestamp']}\n")
                        f.write("-" * 30 + "\n")
            
            print(f"Results exported to {filename}")
            
        except Exception as e:
            print(f"Error exporting results: {e}")
    
    def print_summary(self):
        """Print a summary of scan results"""
        if not self.results:
            print("No open ports found")
            return
        
        print("\n" + "=" * 60)
        print("SCAN SUMMARY")
        print("=" * 60)
        
        # Group by IP
        ip_groups = {}
        for result in self.results:
            ip = result['ip']
            if ip not in ip_groups:
                ip_groups[ip] = []
            ip_groups[ip].append(result)
        
        for ip, ports in ip_groups.items():
            print(f"\nIP: {ip}")
            print(f"Open ports: {len(ports)}")
            print("-" * 40)
            
            # Sort ports by number
            sorted_ports = sorted(ports, key=lambda x: x['port'])
            for port_info in sorted_ports:
                print(f"  {port_info['port']:>5} - {port_info['service']}")
        
        print("\n" + "=" * 60)


def main():
    """Main function to handle command line arguments and run the scanner"""
    parser = argparse.ArgumentParser(
        description="Enhanced Port Scanner - A comprehensive port scanning tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s 192.168.1.1 22                    # Scan single IP and port
  %(prog)s 192.168.1.1 1-1024               # Scan single IP, port range
  %(prog)s 192.168.1.0/24 22                # Scan CIDR range, single port
  %(prog)s 192.168.1.1 22,80,443            # Scan single IP, multiple ports
  %(prog)s 192.168.1.1,192.168.1.2 1-100   # Scan multiple IPs, port range
        """
    )
    
    parser.add_argument('target', help='Target IP(s): single IP, CIDR range, or comma-separated list')
    parser.add_argument('ports', help='Target port(s): single port, port range, or comma-separated list')
    parser.add_argument('-t', '--timeout', type=float, default=1.0, 
                       help='Connection timeout in seconds (default: 1.0)')
    parser.add_argument('-w', '--workers', type=int, default=100,
                       help='Maximum number of concurrent threads (default: 100)')
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Enable verbose output')
    parser.add_argument('-o', '--output', help='Output filename for results')
    parser.add_argument('--format', choices=['txt', 'json', 'csv'], default='txt',
                       help='Output format (default: txt)')
    
    args = parser.parse_args()
    
    # Create scanner instance
    scanner = PortScanner(timeout=args.timeout, verbose=args.verbose)
    
    try:
        # Parse targets
        ips = scanner.parse_ip_range(args.target)
        if not ips:
            print("Error: No valid IP addresses found")
            sys.exit(1)
        
        ports = scanner.parse_port_range(args.ports)
        if not ports:
            print("Error: No valid ports found")
            sys.exit(1)
        
        # Run scan
        results = scanner.scan_targets(ips, ports, args.workers)
        
        # Print summary
        scanner.print_summary()
        
        # Export results if requested
        if args.output:
            scanner.export_results(args.output, args.format)
        
    except KeyboardInterrupt:
        print("\n\nScan interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
