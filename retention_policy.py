"""
retention_policy.py
-------------------
Handles automatic deletion of old backups based on two retention rules:

1. Keeps only the 10 most recent backup files.
2. Deletes any backup file older than 30 days (based on last modified time).

These retention strategies help manage disk usage efficiently by
removing outdated or excessive backups automatically.

Author: Group 28
Date: 24 July 2025
"""

import os       # For file path and deletion operations
import time     # For time comparisons to calculate file age

class RetentionPolicy:
    def __init__(self, backup_dir="backups"):
        """
        Initializes the RetentionPolicy class with the backup directory path.

        Parameters:
        backup_dir (str): The folder where encrypted .zip backup files are stored.
        """
        self.backup_dir = backup_dir  # Store the backup directory path

    def keep_last_10_backups(self):
        """
        Retains only the 10 most recent backup files by sorting them by filename
        (which includes a timestamp). Older backups beyond the 10th are deleted.
        """
        # Get list of all .zip backup files in the backup directory
        backups = [f for f in os.listdir(self.backup_dir) if f.endswith(".zip")]

        # Sort backups in descending order (most recent first based on name)
        backups.sort(reverse=True)

        # Loop through backups beyond the first 10 and delete them
        for old_backup in backups[10:]:
            full_path = os.path.join(self.backup_dir, old_backup)
            os.remove(full_path)
            print(f"[INFO] Deleted excess backup: {old_backup}")

    def delete_backups_older_than_30_days(self):
        """
        Deletes any backup file (.zip) that is older than 30 days
        based on the file's last modified time.
        """
        # Current system time in seconds since epoch
        now = time.time()

        # Age threshold: 30 days converted to seconds
        max_age_seconds = 30 * 24 * 60 * 60  # 2,592,000 seconds

        # Loop through each .zip backup file in the directory
        for filename in os.listdir(self.backup_dir):
            if filename.endswith(".zip"):
                full_path = os.path.join(self.backup_dir, filename)

                # Get the last modified time of the file
                modified_time = os.path.getmtime(full_path)

                # If file is older than 30 days, delete it
                if now - modified_time > max_age_seconds:
                    os.remove(full_path)
                    print(f"[INFO] Deleted backup older than 30 days: {filename}")
