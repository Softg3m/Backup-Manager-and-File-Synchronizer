"""
restore_manager.py
------------------
Handles restoring (decrypting and extracting) encrypted backup ZIP files.

This module allows the user to:
- Select a backup zip file.
- Enter the password used during encryption.
- Extract the contents into a selected destination folder.

Uses only built-in Python zipfile module (ZipCrypto).

Author: Group 28
Date: 24 July 2025
"""

import os
import zipfile

class RestoreManager:
    def restore_backup(self, zip_path, extract_to):
        """
        Extracts a password-protected ZIP file using ZipCrypto encryption.

        Parameters:
        zip_path (str): The path to the encrypted zip file.
        extract_to (str): The destination folder to extract contents into.

        Returns:
        None
        """
        # Validate file path
        if not os.path.exists(zip_path):
            print("❌ Error: Backup file not found.")
            return

        # Ask user for password
        password = input("🔐 Enter the password to extract this backup: ").encode()

        # Ensure the extraction folder exists
        os.makedirs(extract_to, exist_ok=True)

        try:
            with zipfile.ZipFile(zip_path, 'r') as zipf:
                # Set password for extraction
                zipf.setpassword(password)

                # Extract contents
                zipf.extractall(path=extract_to)
                print(f"✅ Backup successfully restored to: {extract_to}")

        except RuntimeError:
            print("❌ Error: Incorrect password or corrupt ZIP file.")
        except zipfile.BadZipFile:
            print("❌ Error: Not a valid ZIP file.")
        except Exception as e:
            print(f"❌ Restore failed: {e}")
