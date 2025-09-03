#!/usr/bin/env python3
"""
Test script for the Enhanced Port Scanner
This script demonstrates various scanning capabilities using localhost for safe testing.
"""

import subprocess
import sys
import time

def run_test(command, description):
    """Run a test command and display results"""
    print(f"\n{'='*60}")
    print(f"TEST: {description}")
    print(f"COMMAND: {command}")
    print(f"{'='*60}")
    
    try:
        start_time = time.time()
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
        end_time = time.time()
        
        print(f"Exit Code: {result.returncode}")
        print(f"Duration: {end_time - start_time:.2f} seconds")
        
        if result.stdout:
            print("\nSTDOUT:")
            print(result.stdout)
        
        if result.stderr:
            print("\nSTDERR:")
            print(result.stderr)
            
    except subprocess.TimeoutExpired:
        print("Command timed out after 30 seconds")
    except Exception as e:
        print(f"Error running command: {e}")
    
    print(f"{'='*60}")

def main():
    """Run various test scenarios"""
    print("Enhanced Port Scanner - Test Suite")
    print("Testing with localhost (127.0.0.1) for safety")
    
    # Test 1: Basic single port scan
    run_test(
        "python port_scanner.py 127.0.0.1 22",
        "Basic single port scan (SSH port)"
    )
    
    # Test 2: Port range scan
    run_test(
        "python port_scanner.py 127.0.0.1 80-85",
        "Port range scan (HTTP and nearby ports)"
    )
    
    # Test 3: Multiple specific ports
    run_test(
        "python port_scanner.py 127.0.0.1 22,80,443,8080",
        "Multiple specific ports scan"
    )
    
    # Test 4: Verbose output
    run_test(
        "python port_scanner.py 127.0.0.1 22 -v",
        "Verbose output scan"
    )
    
    # Test 5: Custom timeout
    run_test(
        "python port_scanner.py 127.0.0.1 22 -t 2.0",
        "Custom timeout scan"
    )
    
    # Test 6: Export to JSON
    run_test(
        "python port_scanner.py 127.0.0.1 22,80 -o test_results.json --format json",
        "Export results to JSON file"
    )
    
    # Test 7: Export to CSV
    run_test(
        "python port_scanner.py 127.0.0.1 22,80 -o test_results.csv --format csv",
        "Export results to CSV file"
    )
    
    # Test 8: Help display
    run_test(
        "python port_scanner.py --help",
        "Display help information"
    )
    
    print("\n" + "="*60)
    print("TEST SUITE COMPLETED")
    print("="*60)
    print("\nCheck the generated output files:")
    print("- test_results.json")
    print("- test_results.csv")
    print("\nNote: Results may vary depending on your local system configuration.")

if __name__ == "__main__":
    main()
