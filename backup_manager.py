"""
backup_manager.py
-----------------
Handles creating encrypted and compressed backups of files or folders.

This class allows you to back up any file or directory into a ZIP archive
protected by a password. All backups are saved to a user-defined directory
(default is "backups"). The module also handles backup naming and timestamping.

Author: Group 28
Date: 24 July 2025
"""

import os                                 # For file and path operations
from datetime import datetime             # For generating timestamped backup names
from utils import encrypt_and_compress    # Custom helper for ZIP+encryption

class BackupManager:
    def __init__(self, backup_dir="backups"):
        """
        Constructor for BackupManager.

        Parameters:
        backup_dir (str): Directory where backups will be stored.
                          Default is "backups".

        This ensures the backup directory exists or creates it.
        """
        self.backup_dir = backup_dir
        os.makedirs(self.backup_dir, exist_ok=True)  # Create folder if not present

    def create_backup(self, target_path):
        """
        Creates an encrypted and compressed ZIP backup of a file/folder.

        Parameters:
        target_path (str): Absolute or relative path of file/folder to back up.

        Returns:
        str: Full path to the generated backup file, or None on error.
        """

        # Ensure the path exists before proceeding
        if not os.path.exists(target_path):
            print("[ERROR] The specified path does not exist.")
            return None

        # Prompt user for encryption password (no echo for real apps!)
        password = input("Enter a password to protect the backup: ")

        # Generate a timestamp for uniqueness in backup name
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Extract just the file/folder name without full path
        base_name = os.path.basename(target_path.rstrip("/\\"))

        # Construct backup file name with timestamp
        zip_name = f"{base_name}_backup_{timestamp}.zip"

        # Determine final output path
        backup_path = os.path.join(self.backup_dir, zip_name)

        # Attempt to create the backup using helper utility
        try:
            result = encrypt_and_compress(target_path, backup_path, password)

            if result:
                print(f"[SUCCESS] Backup created at: {backup_path}")
                return backup_path
            else:
                print("[ERROR] Backup creation failed.")
                return None

        except Exception as e:
            # Catch any unexpected error (e.g., file permissions)
            print(f"[EXCEPTION] Backup failed: {e}")
            return None
