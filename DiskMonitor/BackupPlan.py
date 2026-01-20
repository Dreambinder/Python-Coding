import shutil
import os
import sys


def check_disk_space():
    # Filesystem path to check
    path = "/"

    # Read warning threshold from environment variable (default: 20%)
    warning_threshold = float(os.getenv("WARNING_THRESHOLD", 20))

    # Get disk usage statistics (bytes)
    total, used, free = shutil.disk_usage(path)

    # Calculate free space percentage
    free_percent = (free / total) * 100

    # Print summary
    print(f"Disk usage for: {path}")
    print(f"Free space: {free_percent:.1f}%")
    print(f"Warning threshold: {warning_threshold}%")

    # Jenkins / CI decision via exit codes
    if free_percent < warning_threshold:
        print("WARNING: Low disk space")
        sys.exit(1)  # Fail pipeline

    print("OK: Disk space within limits")
    sys.exit(0)      # Pass pipeline


if __name__ == "__main__":
    check_disk_space()
