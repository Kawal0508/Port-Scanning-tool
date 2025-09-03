# Enhanced Port Scanner

A comprehensive and feature-rich port scanning tool written in Python3, majorly inspired by Nmap, and also by the [Simple-Port-Scanner](https://github.com/3ndG4me/Simple-Port-Scanner) project.

## Features

- **Flexible Target Specification**: Support for single IPs, CIDR ranges, and comma-separated IP lists
- **Port Range Scanning**: Scan single ports, port ranges, or comma-separated port lists
- **High Performance**: Multi-threaded scanning with configurable worker threads
- **Service Detection**: Automatic identification of common services running on open ports
- **Export Options**: Save results in TXT, JSON, or CSV formats
- **Progress Tracking**: Real-time progress indicators during scans
- **Configurable Timeouts**: Adjustable connection timeouts for different network conditions
- **Verbose Output**: Detailed logging for debugging and analysis

## Installation

### Prerequisites
- Python 3.6 or higher
- No external dependencies required (uses only Python standard library)

### Setup
1. Clone or download the repository
2. Ensure Python 3.6+ is installed
3. Make the script executable (Linux/Mac):
   ```bash
   chmod +x port_scanner.py
   ```

## Usage

### Basic Syntax
```bash
python port_scanner.py <target> <ports> [options]
```

### Arguments
- `target`: Target IP(s) - can be:
  - Single IP: `192.168.1.1`
  - CIDR range: `192.168.1.0/24`
  - Comma-separated list: `192.168.1.1,192.168.1.2,192.168.1.3`

- `ports`: Target port(s) - can be:
  - Single port: `22`
  - Port range: `1-1024`
  - Comma-separated list: `22,80,443,8080`

### Options
- `-t, --timeout`: Connection timeout in seconds (default: 1.0)
- `-w, --workers`: Maximum number of concurrent threads (default: 100)
- `-v, --verbose`: Enable verbose output
- `-o, --output`: Output filename for results
- `--format`: Output format - txt, json, or csv (default: txt)

## Examples

### Basic Scans
```bash
# Scan single IP and port
python port_scanner.py 192.168.1.1 22

# Scan single IP, port range
python port_scanner.py 192.168.1.1 1-1024

# Scan CIDR range, single port
python port_scanner.py 192.168.1.0/24 22

# Scan single IP, multiple specific ports
python port_scanner.py 192.168.1.1 22,80,443,8080
```

### Advanced Scans
```bash
# Scan multiple IPs, port range with verbose output
python port_scanner.py 192.168.1.1,192.168.1.2,192.168.1.3 1-100 -v

# Scan with custom timeout and worker threads
python port_scanner.py 192.168.1.0/24 1-1024 -t 2.0 -w 200

# Export results to JSON file
python port_scanner.py 192.168.1.1 1-65535 -o results.json --format json

# Export results to CSV file
python port_scanner.py 192.168.1.0/24 22,80,443 -o scan_results.csv --format csv
```

### Network Discovery Examples
```bash
# Quick network scan (common ports)
python port_scanner.py 192.168.1.0/24 22,23,25,53,80,110,143,443,993,995

# Web server discovery
python port_scanner.py 192.168.1.0/24 80,443,8080,8443

# Database server discovery
python port_scanner.py 192.168.1.0/24 1433,3306,5432,27017,6379
```

## Output Formats

### Console Output
The scanner provides real-time feedback including:
- Scan progress indicators
- Open port discoveries
- Summary statistics
- Scan duration

### File Export Options

#### TXT Format (Default)
```
Port Scan Results
==================================================

IP: 192.168.1.1
Port: 22
Status: OPEN
Service: SSH
Timestamp: 2024-01-15 14:30:25
------------------------------
IP: 192.168.1.1
Port: 80
Status: OPEN
Service: HTTP
Timestamp: 2024-01-15 14:30:26
------------------------------
```

#### JSON Format
```json
[
  {
    "ip": "192.168.1.1",
    "port": 22,
    "status": "OPEN",
    "service": "SSH",
    "timestamp": "2024-01-15 14:30:25"
  },
  {
    "ip": "192.168.1.1",
    "port": 80,
    "status": "OPEN",
    "service": "HTTP",
    "timestamp": "2024-01-15 14:30:26"
  }
]
```

#### CSV Format
```csv
ip,port,status,service,timestamp
192.168.1.1,22,OPEN,SSH,2024-01-15 14:30:25
192.168.1.1,80,OPEN,HTTP,2024-01-15 14:30:26
```

## Performance Tuning

### Thread Count
- **Default**: 100 concurrent threads
- **Fast networks**: Increase to 200-500 for better performance
- **Slow networks**: Decrease to 50 or lower to avoid overwhelming targets

### Timeout Settings
- **Local networks**: 0.5-1.0 seconds
- **Internet targets**: 2.0-5.0 seconds
- **Slow connections**: 10.0+ seconds

### Example Performance Commands
```bash
# Fast local network scan
python port_scanner.py 192.168.1.0/24 1-1024 -w 500 -t 0.5

# Conservative internet scan
python port_scanner.py 8.8.8.8 1-1000 -w 50 -t 3.0
```

## Security and Legal Considerations

⚠️ **IMPORTANT**: This tool is for educational and authorized testing purposes only.

### Legal Use Cases
- Testing your own networks and systems
- Authorized penetration testing
- Network administration and troubleshooting
- Security research with proper permissions

### Unauthorized Use
- Scanning networks you don't own or have permission to test
- Attempting to gain unauthorized access to systems
- Any activity that could be considered network reconnaissance without permission

### Best Practices
1. **Always obtain permission** before scanning any network
2. **Use responsibly** and within legal boundaries
3. **Respect rate limits** to avoid overwhelming targets
4. **Document your activities** for compliance purposes

## Troubleshooting

### Common Issues

#### Permission Denied
```bash
# On Linux/Mac, make script executable
chmod +x port_scanner.py

# Or run with python explicitly
python3 port_scanner.py 127.0.0.1 22
```

#### No Results Found
- Check if target IPs are reachable (ping test)
- Verify firewall settings aren't blocking scans
- Try increasing timeout values
- Check if target ports are actually open

#### Slow Performance
- Reduce worker thread count
- Increase timeout values
- Check network bandwidth and latency
- Consider scanning smaller port ranges

#### Memory Issues
- Reduce worker thread count
- Scan smaller IP ranges at a time
- Use more conservative timeout values

### Debug Mode
Enable verbose output to see detailed scan progress:
```bash
python port_scanner.py 192.168.1.1 22 -v
```

## Contributing

Contributions are welcome! Please feel free to submit:
- Bug reports
- Feature requests
- Code improvements
- Documentation updates

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Major inspiration: Nmap (`https://nmap.org/`)
- Also inspired by the [Simple-Port-Scanner](https://github.com/3ndG4me/Simple-Port-Scanner) project
- Built with Python standard library for maximum compatibility
- Designed for educational and authorized security testing purposes

---

**Remember**: Always use this tool responsibly and only on networks you own or have explicit permission to test.
