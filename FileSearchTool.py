#!/usr/bin/env python3
"""
Windows-Optimized File Search and Manager Tool
Searches for text within files and allows copying/moving operations
"""

import os
import sys
import shutil
import platform
from pathlib import Path
from datetime import datetime

# Define the log file name
LOG_FILE = "file_operation_log.txt"

# Windows-specific: Enable ANSI color codes in Windows 10+
if platform.system() == 'Windows':
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    except:
        pass

class Colors:
    """ANSI color codes that work on Windows 10+"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    BOLD = '\033[1m'
    END = '\033[0m'

class FileSearchManager:
    def __init__(self):
        # COMBINED SET: Contains every file type you want to read the content of.
        self.searchable_extensions = {
            # Standard Text and Documents
            '.txt', '.md', '.log', '.cfg', '.conf', '.ini',
            '.xml', '.json', '.csv', '.yaml', '.yml', '.tex',
            '.data', '.settings', '.info', '.sql',

            # Code/Script Files
            '.sh', '.bash', '.py', '.js', '.html', '.css', '.c', '.cpp',
            '.bat', '.cmd', '.ps1',  # Added Windows script files
        }

        self.binary_extensions = {
            '.zip', '.exe', '.bin', '.o', '.so', '.dll', '.pyc',
            '.class', '.jar', '.war', '.ear', '.tar', '.gz',
            '.bz2', '.7z', '.rar', '.jpg', '.jpeg', '.png', '.gif',
            '.bmp', '.tiff', '.pdf', '.doc', '.docx', '.xls', '.xlsx',
            '.ppt', '.pptx', '.msi', '.sys'  # Added more Windows binaries
        }

    def get_available_drives(self):
        """Get list of available drives on Windows system"""
        if platform.system() == 'Windows':
            import string
            drives = []
            for drive in string.ascii_uppercase:
                drive_path = f"{drive}:\\"
                if os.path.exists(drive_path):
                    try:
                        # Get drive info
                        drive_name = f"Drive {drive}:"
                        # Try to get volume label
                        try:
                            import ctypes
                            volume_name_buffer = ctypes.create_unicode_buffer(1024)
                            ctypes.windll.kernel32.GetVolumeInformationW(
                                ctypes.c_wchar_p(drive_path),
                                volume_name_buffer,
                                ctypes.sizeof(volume_name_buffer),
                                None, None, None, None, 0
                            )
                            if volume_name_buffer.value:
                                drive_name = f"Drive {drive}: ({volume_name_buffer.value})"
                        except:
                            pass
                        drives.append((drive_path, drive_name))
                    except:
                        drives.append((drive_path, f"Drive {drive}:"))
            return drives
        else:
            # For non-Windows systems, return root directory
            return [("/", "Root Directory")]

    def select_search_location(self):
        """Let user select where to search - current directory, specific path, or drive"""
        print(f"\n{Colors.BOLD}{Colors.BLUE}SELECT SEARCH LOCATION{Colors.END}")
        print("=" * 40)
        print("1) Search in current directory")
        print("2) Search in specific directory/path")
        
        if platform.system() == 'Windows':
            print("3) Search in entire drive")
            print("4) List all available drives")
        
        print("5) Manually enter path")
        
        while True:
            try:
                choice = input(f"\n{Colors.CYAN}Enter your choice [1-5]: {Colors.END}").strip()
                
                if choice == '1':
                    return "."
                
                elif choice == '2':
                    path = input(f"{Colors.CYAN}Enter directory path: {Colors.END}").strip()
                    if os.path.isdir(path):
                        return path
                    else:
                        print(f"{Colors.RED}Invalid directory: {path}{Colors.END}")
                
                elif choice == '3' and platform.system() == 'Windows':
                    drives = self.get_available_drives()
                    if drives:
                        print(f"\n{Colors.BOLD}Available Drives:{Colors.END}")
                        for i, (drive_path, drive_name) in enumerate(drives, 1):
                            print(f"{Colors.YELLOW}{i}.{Colors.END} {drive_name} - {drive_path}")
                        
                        try:
                            drive_choice = int(input(f"\n{Colors.CYAN}Select drive [1-{len(drives)}]: {Colors.END}").strip())
                            if 1 <= drive_choice <= len(drives):
                                return drives[drive_choice - 1][0]
                            else:
                                print(f"{Colors.RED}Invalid selection{Colors.END}")
                        except ValueError:
                            print(f"{Colors.RED}Please enter a number{Colors.END}")
                    else:
                        print(f"{Colors.RED}No drives found{Colors.END}")
                
                elif choice == '4' and platform.system() == 'Windows':
                    drives = self.get_available_drives()
                    if drives:
                        print(f"\n{Colors.BOLD}Available Drives:{Colors.END}")
                        for drive_path, drive_name in drives:
                            # Show free space if available
                            try:
                                free_bytes = shutil.disk_usage(drive_path).free
                                free_gb = free_bytes / (1024**3)
                                total_bytes = shutil.disk_usage(drive_path).total
                                total_gb = total_bytes / (1024**3)
                                print(f"  {drive_name} - {drive_path} ({free_gb:.1f} GB free of {total_gb:.1f} GB)")
                            except:
                                print(f"  {drive_name} - {drive_path}")
                        print()  # Empty line for readability
                    else:
                        print(f"{Colors.RED}No drives found{Colors.END}")
                
                elif choice == '5':
                    path = input(f"{Colors.CYAN}Enter full path to search: {Colors.END}").strip()
                    if os.path.exists(path):
                        return path
                    else:
                        print(f"{Colors.RED}Path does not exist: {path}{Colors.END}")
                
                else:
                    print(f"{Colors.RED}Invalid choice. Please enter 1-5.{Colors.END}")
                    
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Selection cancelled.{Colors.END}")
                return None
            except Exception as e:
                print(f"{Colors.RED}Error: {e}{Colors.END}")

    def log_operation(self, operation, source_path, dest_path, status="SUCCESS"):
        """Appends an entry to the log file."""
        timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")

        # Log entry format: [Timestamp] [Operation] [Status] | Source Path -> Destination Path
        log_entry = f"{timestamp} [{operation:<4}] [{status:<7}] | Source: {source_path} -> Destination: {dest_path}\n"

        try:
            with open(LOG_FILE, 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except Exception as e:
            # Fallback print if logging fails
            print(f"{Colors.RED}CRITICAL LOGGING ERROR: Failed to write to {LOG_FILE}: {e}{Colors.END}")

    def is_searchable_text(self, file_path):
        """Check if file is a type we should attempt to read and search."""
        ext = Path(file_path).suffix.lower()
        if not ext:
            return True

        return ext in self.searchable_extensions

    def safe_read_file(self, file_path):
        """Safely read a text file, handling common encoding issues including Windows-specific ones"""
        # Windows often uses cp1252 or latin-1, so prioritize those
        encodings = ['utf-8', 'cp1252', 'latin-1', 'iso-8859-1', 'utf-16', 'utf-16-le', 'utf-8-sig']

        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding, errors='ignore') as f:
                    return f.read()
            except (UnicodeDecodeError, PermissionError, OSError):
                continue
        return None

    def _check_and_search_file(self, file_path, search_text_lower):
        """Helper method to encapsulate the file filtering and searching logic."""

        if not self.is_searchable_text(file_path):
            return False

        content = self.safe_read_file(file_path)

        if content is None:
            print(f"{Colors.YELLOW}Warning: Failed to read (encoding/permission issue): {os.path.relpath(file_path)}{Colors.END}")
            return False

        return search_text_lower in content.lower()

    def search_files(self, search_text, search_path="."):
        """Search for files containing the given text, ensuring the root directory is checked."""
        found_files = []
        search_text_lower = search_text.lower()
        search_root = os.path.abspath(search_path)

        print(f"\n{Colors.CYAN}Searching for: '{search_text}'{Colors.END}")
        print(f"{Colors.CYAN}Starting in directory: {search_root}{Colors.END}")
        print(f"{Colors.YELLOW}This may take a while for large directories/drives...{Colors.END}")
        print()

        try:
            # 1. EXPLICITLY CHECK FILES IN THE ROOT DIRECTORY
            for filename in os.listdir(search_root):
                file_path = os.path.join(search_root, filename)
                if not os.path.isfile(file_path):
                    continue

                if self._check_and_search_file(file_path, search_text_lower):
                    found_files.append(file_path)

            # 2. RECURSIVELY CHECK SUBDIRECTORIES
            for root, dirs, files in os.walk(search_root):
                # Skip hidden directories (starting with .)
                dirs[:] = [d for d in dirs if not d.startswith('.')]

                for file in files:
                    file_path = os.path.join(root, file)

                    if self._check_and_search_file(file_path, search_text_lower):
                        found_files.append(file_path)

        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}Search interrupted by user.{Colors.END}")
            return []
        except Exception as e:
            print(f"{Colors.RED}Error during search: {e}{Colors.END}")
            return []

        return sorted(list(set(found_files)))

    def show_move_warning(self):
        """Display warning for move operations"""
        print(f"{Colors.RED}{Colors.BOLD}")
        print("╔══════════════════════════════════════════════════╗")
        print("║          W A R N I N G - PERMANENT MOVE          ║")
        print("╠══════════════════════════════════════════════════╣")
        print("║ Moving files is PERMANENT. Files will be         ║")
        print("║ removed from their original locations.           ║")
        print("║ Make sure you have backups if needed.            ║")
        print("╚══════════════════════════════════════════════════╝")
        print(f"{Colors.END}")

    def normalize_path(self, path_str):
        """Normalize paths for Windows (handle both / and \ separators)"""
        return os.path.normpath(path_str)

    def copy_files(self, files, dest_dir):
        """Copy files to destination directory and log the operation."""
        dest_dir = self.normalize_path(dest_dir)
        success_count = 0

        for file_path in files:
            dest_path = os.path.join(dest_dir, os.path.basename(file_path))
            operation_status = "SUCCESS"

            try:
                # Handle destination file already existing by renaming the copy
                if os.path.exists(dest_path):
                    name, ext = os.path.splitext(os.path.basename(file_path))
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    dest_path = os.path.join(dest_dir, f"{name}_COPY_{timestamp}{ext}")

                shutil.copy2(file_path, dest_path)
                print(f"{Colors.GREEN}✓ Copied: {os.path.basename(file_path)}{Colors.END}")
                success_count += 1

            except Exception as e:
                print(f"{Colors.RED}✗ Failed to copy {os.path.basename(file_path)}: {e}{Colors.END}")
                operation_status = "FAILED"
            finally:
                # Log the outcome regardless of success/failure
                self.log_operation("COPY", file_path, dest_path, operation_status)

        print(f"\n{Colors.BOLD}Copy operation completed: {success_count}/{len(files)} files copied{Colors.END}")

    def move_files(self, files, dest_dir):
        """Move files to destination directory and log the operation."""
        dest_dir = self.normalize_path(dest_dir)
        success_count = 0

        for file_path in files:
            dest_path = os.path.join(dest_dir, os.path.basename(file_path))
            operation_status = "SUCCESS"

            try:
                # Handle destination file already existing by renaming the moved file
                if os.path.exists(dest_path):
                    name, ext = os.path.splitext(os.path.basename(file_path))
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    dest_path = os.path.join(dest_dir, f"{name}_MOVED_{timestamp}{ext}")

                shutil.move(file_path, dest_path)
                print(f"{Colors.GREEN}✓ Moved: {os.path.basename(file_path)}{Colors.END}")
                success_count += 1

            except Exception as e:
                print(f"{Colors.RED}✗ Failed to move {os.path.basename(file_path)}: {e}{Colors.END}")
                operation_status = "FAILED"
            finally:
                # Log the outcome regardless of success/failure
                self.log_operation("MOVE", file_path, dest_path, operation_status)

        print(f"\n{Colors.BOLD}Move operation completed: {success_count}/{len(files)} files moved{Colors.END}")

    def handle_file_operations(self, search_text, found_files):
        """Handle file operations menu"""
        while True:
            print(f"\n{Colors.BOLD}What would you like to do?{Colors.END}")
            print("1) Copy files to another directory (Logs to: file_operation_log.txt)")
            print("2) Move files to another directory (Logs to: file_operation_log.txt)")
            print("3) Search again")
            print("4) Change search location")
            print("5) Quit")

            try:
                choice = input(f"\n{Colors.CYAN}Enter your choice [1-5]: {Colors.END}").strip()

                if choice == '1':
                    dest_dir = input(f"{Colors.CYAN}Enter destination directory for copying: {Colors.END}").strip()
                    dest_dir = self.normalize_path(dest_dir)

                    if dest_dir and os.path.isdir(dest_dir):
                        self.copy_files(found_files, dest_dir)
                    else:
                        print(f"{Colors.RED}✗ Invalid directory: {dest_dir}{Colors.END}")

                elif choice == '2':
                    self.show_move_warning()
                    confirm = input(f"{Colors.YELLOW}Are you sure you want to move these files? (yes/no): {Colors.END}").strip().lower()
                    if confirm in ['yes', 'y']:
                        dest_dir = input(f"{Colors.CYAN}Enter destination directory for moving: {Colors.END}").strip()
                        dest_dir = self.normalize_path(dest_dir)

                        if dest_dir and os.path.isdir(dest_dir):
                            self.move_files(found_files, dest_dir)
                        else:
                            print(f"{Colors.RED}✗ Invalid directory: {dest_dir}{Colors.END}")
                    else:
                        print(f"{Colors.YELLOW}Move operation cancelled.{Colors.END}")

                elif choice == '3':
                    return True, None  # Search again with same location

                elif choice == '4':
                    return True, True  # Change search location

                elif choice == '5':
                    print(f"{Colors.GREEN}Goodbye!{Colors.END}")
                    return False, None

                else:
                    print(f"{Colors.RED}Invalid choice. Please enter 1, 2, 3, 4, or 5.{Colors.END}")

                if choice in ['1', '2']:
                    another = input(f"\n{Colors.CYAN}Would you like to perform another operation? (yes/no): {Colors.END}").strip().lower()
                    if another not in ['yes', 'y']:
                        print(f"{Colors.GREEN}Goodbye!{Colors.END}")
                        return False, None
                    else:
                        return True, None

            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}Operation cancelled by user.{Colors.END}")
                return False, None
            except Exception as e:
                print(f"{Colors.RED}An error occurred: {e}{Colors.END}")


def main():
    if len(sys.argv) > 1 and sys.argv[1] in ['-h', '--help']:
        print(f"{Colors.BOLD}Windows File Search Tool{Colors.END}")
        print("="*50)
        print("Usage: python searchmyfiles.py [search_text]")
        print("If no search text provided, you'll be prompted for it.")
        print("\nOptions:")
        print("  -h, --help    Show this help message")
        return

    search_text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else None

    if not search_text:
        print(f"{Colors.BOLD}{Colors.BLUE}")
        print("╔════════════════════════════════════════╗")
        print("║    Windows File Search Tool            ║")
        print("╚════════════════════════════════════════╝")
        print(f"{Colors.END}")
        print(f"{Colors.CYAN}Note: Search is case-insensitive{Colors.END}")

    manager = FileSearchManager()
    
    # Initial search location selection
    search_path = manager.select_search_location()
    if search_path is None:
        return

    if not search_text:
        search_text = input(f"\n{Colors.CYAN}Enter the text to search for: {Colors.END}").strip()
        if not search_text:
            print(f"{Colors.RED}No search text provided. Exiting.{Colors.END}")
            return

    while True:
        found_files = manager.search_files(search_text, search_path)

        if found_files:
            print(f"\n{Colors.GREEN}{Colors.BOLD}Found {len(found_files)} file(s) containing '{search_text}':{Colors.END}")
            for i, file_path in enumerate(found_files, 1):
                # Display path relative to current directory
                rel_path = os.path.relpath(file_path)
                print(f"{Colors.YELLOW}{i}.{Colors.END} {rel_path}")

            # Handle file operations
            continue_search, change_location = manager.handle_file_operations(search_text, found_files)
            
            if not continue_search:
                break
            elif change_location:
                # User wants to change search location
                new_search_path = manager.select_search_location()
                if new_search_path is not None:
                    search_path = new_search_path
                
                new_search = input(
                    f"\n{Colors.CYAN}Enter new text to search for (or press Enter to use previous: '{search_text}'): {Colors.END}"
                ).strip()
                if new_search:
                    search_text = new_search
            else:
                # User wants to search again with same location
                new_search = input(
                    f"\n{Colors.CYAN}Enter new text to search for (or press Enter to use previous: '{search_text}'): {Colors.END}"
                ).strip()
                if new_search:
                    search_text = new_search
            print()

        else:
            print(f"{Colors.RED}No files found containing '{search_text}'{Colors.END}")
            print(f"\n{Colors.YELLOW}Search tips:{Colors.END}")
            print("- The search includes files with NO extension (e.g., 'README').")
            print("- Make sure you're in the right directory")

            try_again = input(f"\n{Colors.CYAN}Would you like to search for different text? (yes/no): {Colors.END}").strip().lower()
            if try_again in ['yes', 'y']:
                search_text = input(f"{Colors.CYAN}Enter the text to search for: {Colors.END}").strip()
                print()
            else:
                print(f"{Colors.GREEN}Goodbye!{Colors.END}")
                break

if __name__ == "__main__":
    try:
        # Check if the log file exists and prompt to delete it for a clean start
        if os.path.exists(LOG_FILE):
             print(f"\n{Colors.YELLOW}Log file '{LOG_FILE}' exists.{Colors.END}")
             delete_log = input(f"{Colors.CYAN}Do you want to clear the old log file? (yes/no): {Colors.END}").strip().lower()
             if delete_log in ['yes', 'y']:
                 os.remove(LOG_FILE)
                 print(f"{Colors.GREEN}'{LOG_FILE}' cleared.{Colors.END}")
             else:
                 print(f"{Colors.YELLOW}Appending new entries to '{LOG_FILE}'.{Colors.END}")

        main()

        # On Windows, pause before closing (like "Press any key to continue...")
        if platform.system() == 'Windows':
            input(f"\n{Colors.CYAN}Press Enter to exit...{Colors.END}")

    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Program interrupted by user. Goodbye!{Colors.END}")
        if platform.system() == 'Windows':
            input(f"\n{Colors.CYAN}Press Enter to exit...{Colors.END}")
    except Exception as e:
        print(f"{Colors.RED}Unexpected error: {e}{Colors.END}")
        if platform.system() == 'Windows':
            input(f"\n{Colors.CYAN}Press Enter to exit...{Colors.END}")