from ekip.utils.common import (
    ensure_directory,
    generate_timestamp,
    get_file_size,
)

# Create a test folder
folder = ensure_directory("demo_folder")
print("Folder:", folder)

# Generate timestamp
print("Timestamp:", generate_timestamp())

# Check README file size (or any file that exists)
print("README Size (MB):", get_file_size("README.md"))