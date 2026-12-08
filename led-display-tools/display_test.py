#!/usr/bin/env python3
"""
LED Display Test Tool - Tests display functionality
"""

import argparse
import time

def test_pattern(pattern_type="simple"):
    """Generate test patterns for display"""
    
    patterns = {
        "simple": [
            "Display Test",
            "============",
            "Line 1: OK",
            "Line 2: OK",
            "Line 3: OK",
            "Line 4: OK"
        ],
        "scrolling": [
            "Scrolling text test...",
            "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
            "abcdefghijklmnopqrstuvwxyz",
            "0123456789",
            "!@#$%^&*()"
        ],
        "full": [
            "FULL DISPLAY TEST",
            "=================",
            "All segments active",
            "Maximum brightness",
            "Extended character set",
            "End of test pattern"
        ]
    }
    
    return patterns.get(pattern_type, patterns["simple"])

def main():
    parser = argparse.ArgumentParser(description='Test LED display functionality')
    parser.add_argument('--pattern', choices=['simple', 'scrolling', 'full'], 
                       default='simple', help='Test pattern type')
    parser.add_argument('--delay', type=float, default=1.0, 
                       help='Delay between lines (seconds)')
    
    args = parser.parse_args()
    
    print(f"LED Display Test Tool")
    print(f"Pattern: {args.pattern}")
    print(f"Delay: {args.delay}s")
    print("-" * 30)
    
    pattern = test_pattern(args.pattern)
    
    for i, line in enumerate(pattern, 1):
        print(f"[{i:02d}] {line}")
        time.sleep(args.delay)
    
    print("\nTest complete.")
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())