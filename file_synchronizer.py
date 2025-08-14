"""
file_synchronizer.py
--------------------
Handles file synchronization tasks such as calculating file checksums
and checking if files have changed for incremental backup purposes.

The core of this module is SHA256 hashing to determine whether two files
are different, useful for incremental backup systems.

Author: Group 28
Date: 24 July 2025
"""

import hashlib   # For generating SHA256 checksums
import os        # For file existence checks

class FileSynchronizer:
    def __init__(self):
        """
        Constructor for FileSynchronizer.
        (Reserved for future use if instance variables are needed.)
        """
        pass

    def calculate_checksum(self, file_path):
        """
        Calculates the SHA256 checksum of a file.

        Parameters:
        file_path (str): Path to the file to be hashed.

        Returns:
        str: The hexadecimal string of the file's SHA256 checksum,
             or None if an error occurs.
        """

        # Initialize SHA256 hash object
        sha256 = hashlib.sha256()

        try:
            # Open file in binary read mode
            with open(file_path, 'rb') as f:
                while True:
                    # Read file in small chunks (4KB) for memory efficiency
                    chunk = f.read(4096)
                    if not chunk:
                        break
                    sha256.update(chunk)  # Add chunk to hash object

            # Return final checksum as a hexadecimal string
            return sha256.hexdigest()

        except FileNotFoundError:
            print(f"[ERROR] File not found: {file_path}")
            return None

        except PermissionError:
            print(f"[ERROR] Permission denied: {file_path}")
            return None

        except Exception as e:
            print(f"[EXCEPTION] Failed to calculate checksum: {e}")
            return None

    def files_are_different(self, file1, file2):
        """
        Compares two files by their SHA256 checksums to detect differences.

        Parameters:
        file1 (str): Path to the first file.
        file2 (str): Path to the second file.

        Returns:
        bool:
            - True if files are different or an error occurs.
            - False if files have identical content.
        """

        # Get checksums for both files
        checksum1 = self.calculate_checksum(file1)
        checksum2 = self.calculate_checksum(file2)

        # If either file could not be read or hashed, treat them as different
        if checksum1 is None or checksum2 is None:
            return True

        # Return comparison result
        return checksum1 != checksum2
