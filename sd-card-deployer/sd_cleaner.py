#!/usr/bin/env python3
"""
SD Card Cleaner - Safely cleans SD cards for deployment
"""

import os
import sys
import shutil
import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description='Clean SD cards for deployment')
    parser.add_argument('--dry-run', action='store_true', help='Simulate without changes')
    parser.add_argument('--target', help='Target directory (default: current)')
    
    args = parser.parse_args()
    
    target_dir = Path(args.target) if args.target else Path.cwd()
    
    print(f"SD Card Cleaner")
    print(f"Target: {target_dir}")
    print(f"Dry run: {args.dry_run}")
    print("-" * 50)
    
    if not target_dir.exists():
        print(f"Error: Target directory does not exist: {target_dir}")
        return 1
    
    # List files that would be deleted
    files_to_delete = []
    total_size = 0
    
    for root, dirs, files in os.walk(target_dir):
        for file in files:
            filepath = Path(root) / file
            # Skip system files and this script
            if filepath.name.startswith('.') or filepath.suffix in ['.py', '.bat']:
                continue
            
            files_to_delete.append(filepath)
            total_size += filepath.stat().st_size
    
    print(f"Found {len(files_to_delete)} files to delete ({total_size / 1024 / 1024:.2f} MB)")
    
    if args.dry_run:
        print("\nDry run - no files will be deleted.")
        print("Files that would be deleted:")
        for filepath in files_to_delete[:10]:  # Show first 10
            print(f"  {filepath}")
        if len(files_to_delete) > 10:
            print(f"  ... and {len(files_to_delete) - 10} more")
    else:
        confirm = input(f"\nDelete {len(files_to_delete)} files? (y/N): ")
        if confirm.lower() == 'y':
            print("Deleting files...")
            deleted_count = 0
            for filepath in files_to_delete:
                try:
                    filepath.unlink()
                    deleted_count += 1
                except Exception as e:
                    print(f"  Error deleting {filepath}: {e}")
            
            print(f"Deleted {deleted_count} files.")
        else:
            print("Operation cancelled.")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())