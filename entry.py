"""
main.py
-------
Main entry point for the Backup Manager and File Synchronizer project.

This script provides a command-line interface (CLI) for performing
backup and restore operations, managing retention policies, 
comparing files, and generating reports.

Key Features:
- File comparison using SHA256 checksums
- Encrypted and compressed backups
- Backup retention policies (by number or age)
- Backup report generation
- Secure backup restoration

Author: Group 28
Date: 24 July 2025
"""

# Import custom modules (must be present in your project folder)
from file_synchronizer import FileSynchronizer      # For comparing file checksums
from backup_manager import BackupManager            # For creating encrypted/compressed backups
from retention_policy import RetentionPolicy        # For deleting old backups

# Main CLI function
def main():
    """
    Displays a menu-driven command-line interface to perform
    backup-related tasks.
    """

    # Welcome header
    print("=== Welcome to the Backup Manager CLI ===")

    # Keep running the CLI menu in a loop until user chooses to exit
    while True:
        print("\nMain Menu:")
        print("1. Compare two files")                     # File diff checker
        print("2. Create a backup of a file or folder")   # Encrypted & zipped
        print("3. Apply backup retention policy")         # Auto-deletion by age/count
        print("4. Generate backup report")                # Disk usage, recovery time
        print("5. Restore a backup")                      # Extract encrypted backup
        print("6. Exit")                                  # End program

        # Ask user for their choice of operation
        choice = input("Enter your choice (1-6): ").strip()

        try:
            # ---------------------------
            # OPTION 1: Compare two files
            # ---------------------------
            if choice == "1":
                # Prompt user for file paths
                file1 = input("Enter the path of the first file: ").strip()
                file2 = input("Enter the path of the second file: ").strip()

                # Instantiate FileSynchronizer
                sync = FileSynchronizer()

                # Call method to check if files differ using checksum
                if sync.files_are_different(file1, file2):
                    print("The files are different.")
                else:
                    print("The files are the same.")

            # ---------------------------
            # OPTION 2: Create a backup
            # ---------------------------
            elif choice == "2":
                # Ask user for file/folder to back up
                path = input("Enter the path to the file or folder to back up: ").strip()

                # Instantiate BackupManager and call create_backup
                manager = BackupManager()
                manager.create_backup(path)

            # --------------------------------------
            # OPTION 3: Apply backup retention rules
            # --------------------------------------
            elif choice == "3":
                print("Retention Policy Options:")
                print("1. Keep only the last 10 backups")                # Useful for limited space
                print("2. Delete backups older than 30 days")           # Useful for stale data

                # Sub-option to choose policy
                sub_choice = input("Choose 1 or 2: ").strip()

                # Instantiate RetentionPolicy
                retention = RetentionPolicy()

                # Apply selected policy
                if sub_choice == "1":
                    retention.keep_last_10_backups()
                elif sub_choice == "2":
                    retention.delete_backups_older_than_30_days()
                else:
                    print("Invalid retention option.")

            # -------------------------------
            # OPTION 4: Generate backup report
            # -------------------------------
            elif choice == "4":
                # Delayed import to avoid circular dependencies
                from report_generator import ReportGenerator

                # Instantiate and call report generator
                report = ReportGenerator()
                report.generate_report()

            # ----------------------------
            # OPTION 5: Restore a backup
            # ----------------------------
            elif choice == "5":
                from restore_manager import RestoreManager

                # Get encrypted ZIP file and output directory
                zip_path = input("Enter the path of the encrypted ZIP file: ").strip()
                extract_to = input("Enter the folder path to restore files to: ").strip()

                # Instantiate restore tool and extract
                restorer = RestoreManager()
                restorer.restore_backup(zip_path, extract_to)

            # ---------------------------
            # OPTION 6: Exit the program
            # ---------------------------
            elif choice == "6":
                print("Exiting Backup Manager. Goodbye!")
                break

            # ----------------------------------
            # Invalid input that isn't 1-6
            # ----------------------------------
            else:
                print("Invalid menu option. Please enter a number between 1 and 6.")

        # Catch and report errors to prevent crashing
        except Exception as e:
            print(f"An error occurred: {e}")
            print("Please check your input and try again.")

# ----------------------------------------
# Entry point when the script is executed
# ----------------------------------------
if __name__ == "__main__":
    main()
