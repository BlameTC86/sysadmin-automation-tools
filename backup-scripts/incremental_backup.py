#!/usr/bin/env python3
"""
Incremental Backup Tool - Creates incremental backups with rotation
"""

import os
import shutil
import hashlib
import json
from datetime import datetime
from pathlib import Path
import argparse

class IncrementalBackup:
    def __init__(self, source_dir, backup_dir):
        self.source_dir = Path(source_dir)
        self.backup_dir = Path(backup_dir)
        self.manifest_file = self.backup_dir / "backup_manifest.json"
        
        # Create backup directory if needed
        self.backup_dir.mkdir(parents=True, exist_ok=True)
    
    def calculate_file_hash(self, filepath):
        """Calculate MD5 hash of file"""
        hash_md5 = hashlib.md5()
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    
    def load_manifest(self):
        """Load backup manifest"""
        if self.manifest_file.exists():
            with open(self.manifest_file, 'r') as f:
                return json.load(f)
        return {}
    
    def save_manifest(self, manifest):
        """Save backup manifest"""
        with open(self.manifest_file, 'w') as f:
            json.dump(manifest, f, indent=2)
    
    def backup(self, dry_run=False):
        """Perform incremental backup"""
        print(f"Backup from: {self.source_dir}")
        print(f"Backup to: {self.backup_dir}")
        
        manifest = self.load_manifest()
        current_files = {}
        backed_up = 0
        skipped = 0
        
        # Scan source directory
        for root, dirs, files in os.walk(self.source_dir):
            for file in files:
                filepath = Path(root) / file
                rel_path = filepath.relative_to(self.source_dir)
                
                # Calculate hash
                file_hash = self.calculate_file_hash(filepath)
                current_files[str(rel_path)] = {
                    'hash': file_hash,
                    'size': filepath.stat().st_size,
                    'modified': filepath.stat().st_mtime
                }
                
                # Check if file needs backup
                if str(rel_path) not in manifest or manifest[str(rel_path)]['hash'] != file_hash:
                    dest_path = self.backup_dir / rel_path
                    
                    if dry_run:
                        print(f"  [DRY] Would backup: {rel_path}")
                    else:
                        # Create destination directory
                        dest_path.parent.mkdir(parents=True, exist_ok=True)
                        
                        # Copy file
                        shutil.copy2(filepath, dest_path)
                        print(f"  [+] Backed up: {rel_path}")
                    
                    backed_up += 1
                else:
                    skipped += 1
        
        if not dry_run:
            # Update manifest
            manifest.update(current_files)
            self.save_manifest(manifest)
        
        print(f"\nSummary:")
        print(f"  Files backed up: {backed_up}")
        print(f"  Files skipped (unchanged): {skipped}")
        print(f"  Total files scanned: {backed_up + skipped}")
        
        return backed_up

def main():
    parser = argparse.ArgumentParser(description='Incremental backup tool')
    parser.add_argument('--source', required=True, help='Source directory')
    parser.add_argument('--dest', required=True, help='Destination directory')
    parser.add_argument('--dry-run', action='store_true', help='Simulate backup')
    
    args = parser.parse_args()
    
    backup = IncrementalBackup(args.source, args.dest)
    backup.backup(args.dry_run)
    
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())