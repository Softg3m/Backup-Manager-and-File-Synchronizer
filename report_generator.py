"""
report_generator.py
-------------------
Generates a backup report showing:

- Total number of backup files
- Total disk space used by backups
- Estimated recovery time based on file size

Author: Group 28
Date: 24 July 2025
"""

import os  # For directory and file size operations

class ReportGenerator:
    def __init__(self, backup_dir="backups"):
        """
        Initializes the ReportGenerator with the backup folder path.

        Parameters:
        backup_dir (str): Folder containing the backup ZIP files.
                          Defaults to "backups".
        """
        self.backup_dir = backup_dir

    def generate_report(self):
        """
        Scans the backup directory and prints a report including:
        - Number of backups found
        - Total size of all backups in MB and GB
        - Estimated recovery time (1 minute per 100MB)
        """

        total_files = 0     # To count number of ZIP backups
        total_bytes = 0     # To accumulate total backup size

        print("\n=== Backup Report ===")

        # Check if the backup directory exists
        if not os.path.exists(self.backup_dir):
            print(f"[ERROR] Backup directory '{self.backup_dir}' not found.")
            return

        # Check if the directory is empty
        if not os.listdir(self.backup_dir):
            print(f"[INFO] No backup files found in '{self.backup_dir}'.")
            return

        # Loop through each file in the backup directory
        for filename in os.listdir(self.backup_dir):
            # Only consider .zip files as backups
            if filename.endswith(".zip"):
                # Construct full path to file
                full_path = os.path.join(self.backup_dir, filename)

                try:
                    # Get the size of this backup file in bytes
                    file_size = os.path.getsize(full_path)
                    total_files += 1
                    total_bytes += file_size
                except Exception as e:
                    print(f"[WARNING] Could not read file: {filename} ({e})")

        # Convert bytes to megabytes and gigabytes
        total_mb = total_bytes / (1024 * 1024)
        total_gb = total_mb / 1024

        # Estimate recovery time based on size
        estimated_recovery_minutes = round(total_mb / 100)

        # Output the report summary
        print(f"Total Backup Files: {total_files}")
        print(f"Total Size: {total_mb:.2f} MB ({total_gb:.2f} GB)")
        print(f"Estimated Recovery Time: {estimated_recovery_minutes} minute(s)")

        # In case there were no .zip files
        if total_files == 0:
            print("[INFO] No .zip backup files were found.")

