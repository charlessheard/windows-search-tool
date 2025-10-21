File Search Tool
A powerful, cross-platform file search utility that allows you to search for text content within files and perform batch operations on the results.

https://img.shields.io/badge/Python-3.6+-blue.svg
https://img.shields.io/badge/Platform-Windows%2520%257C%2520Linux%2520%257C%2520MacOS-lightgrey.svg
https://img.shields.io/badge/License-MIT-green.svg

Features
🔍 Advanced Text Search: Search for specific text content within multiple file types

📁 Flexible Search Scope: Search in current directory, specific paths, or entire drives

🎯 Smart File Filtering: Automatically excludes binary files (ZIP, EXE, etc.) and focuses on text-based files

📋 Batch Operations: Copy or move multiple files at once based on search results

⚡ Cross-Platform: Works on Windows, Linux, and macOS

🛡️ Safety Features: Clear warnings for destructive operations with confirmation prompts

📊 Progress Indicators: Real-time progress updates during large searches

Supported File Types
The tool searches through these text-based file formats:

Text Files: .txt, .md, .log, .cfg, .conf, .ini

Code Files: .py, .js, .html, .css, .sh, .bash

Data Files: .xml, .json, .csv, .yaml, .yml

Documentation: .tex, .rst, .org

Installation
Option 1: Download Pre-built Executable (Windows)
Go to the Releases page

Download the latest FileSearchTool.exe

Run it directly - no installation required

Option 2: Run from Source
Prerequisites: Python 3.6 or higher

Clone the repository:

bash
git clone https://github.com/yourusername/FileSearchTool.git
cd FileSearchTool
Run directly with Python:

bash
python filesearchtool.py
Usage
Basic Usage
bash
# Run interactively
FileSearchTool.exe

# Or from source
python filesearchtool.py
Command Line Search
bash
# Search for specific text directly
FileSearchTool.exe "search phrase"

# Or from source
python filesearchtool.py "search phrase"
Search Options
When running the tool, you can choose from:

Current Directory: Search in the current working directory

Specific Directory: Enter a custom path to search

Entire Drive: Search the entire current drive

Available Drives: List and select from all available drives

Manual Path: Enter any valid file system path

File Operations
After finding files, you can:

Copy: Safely duplicate files to another directory

Move: Relocate files (with safety warnings)

Search Again: Perform a new search with different terms

Quit: Exit the application

Building from Source
Windows Build
Run the provided build script:

bash
build.bat
This will:

Check for Python and PyInstaller

Install dependencies if needed

Build a standalone executable

Clean up temporary files

Manual Build with PyInstaller
bash
pip install pyinstaller
pyinstaller --onefile --console --name FileSearchTool filesearchtool.py
The executable will be created in the dist/ folder.

Examples
Example 1: Finding Configuration Files
text
Search for: "database_url"
Search in: Entire drive
Result: Finds all configuration files containing database connection strings
Example 2: Organizing Documentation
text
Search for: "TODO"
Search in: Project directory
Operation: Copy all files to "TODO_Review" folder
Example 3: Cleaning Up Log Files
text
Search for: "ERROR"
Search in: Logs directory
Operation: Move all error-containing logs to "Errors_Archive"
Safety Features

✅ Move Warning: Clear warning message before any move operations

✅ Confirmation Prompts: Additional confirmation for destructive actions

✅ Error Handling: Graceful handling of permission errors and invalid paths

✅ Progress Tracking: Visual feedback during long operations

Troubleshooting
Common Issues
Q: The search is taking too long
A: Use more specific search paths instead of entire drives. The tool shows progress every 1000 files.

Q: Some files aren't being found
A: The tool only searches text-based files. Check if your file type is in the supported list.

Q: Permission errors during operations
A: Run as administrator (Windows) or use sudo (Linux/Mac) if accessing protected directories.

Q: Build fails on Windows
A: Ensure Python is in your PATH and you have the latest pip version.

Contributing
Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

Development Setup
Fork the repository

Create a feature branch: git checkout -b feature/new-feature

Commit your changes: git commit -am 'Add new feature'

Push to the branch: git push origin feature/new-feature

Submit a pull request

License
This project is licensed under the MIT License - see the LICENSE file for details.

Support
If you find this tool useful, please consider:

⭐ Starring the repository

🐛 Reporting issues

💡 Suggesting new features

🔧 Contributing code

Note: Always backup important files before performing move operations. The developers are not responsible for data loss.