# System Administrator Automation Tools

Collection of scripts and utilities for automating system administration tasks.

[Read in Russian](README_RU.md)

## Contents

### Windows Diagnostics
- `network_diagnostic.bat` - Comprehensive network diagnostics with routing table, listening ports
- `system_report.bat` - Complete system report with drivers and network adapter details
- `resource_monitor.bat` - Real-time CPU and RAM usage monitoring
- `disk_smart_check.bat` - S.M.A.R.T. disk health status checking
- `cleanup_temp_dns.bat` - Temporary files cleanup and DNS cache flush
- `disable_telemetry.bat` - Windows telemetry blocking via hosts file (requires admin)

### SD Card Deployer
- `sd_cleaner.py` - Safe SD card cleaning

### LED Display Tools
- `display_test.py` - LED display functionality testing

### Backup Scripts
- `incremental_backup.py` - Incremental backup system

## Usage

Each tool includes its own documentation. General usage:

```bash
# Windows diagnostics
cd windows-diagnostics
network_diagnostic.bat
system_report.bat
resource_monitor.bat
disk_smart_check.bat
cleanup_temp_dns.bat
disable_telemetry.bat

# SD card cleaning
cd ..
python sd-card-deployer/sd_cleaner.py --dry-run --target /path/to/sd

# Display testing
python led-display-tools/display_test.py --pattern scrolling --delay 0.5

# Incremental backup
python backup-scripts/incremental_backup.py --source /data --dest /backups
```

## Requirements

- Python 3.8+ (for Python scripts)
- Windows (for batch scripts)
- Appropriate permissions for system operations

## Safety Notes

1. **Always test in dry-run mode first**
2. **Verify targets before destructive operations**
3. **Keep backups of important data**
4. **Use in test environments before production**

## License

MIT License