import shutil


def check_disk_space():
    path = "/"

    # Ask the user for the warning threshold
    warning_threshold = float(
        input("Enter warning threshold percentage (e.g. 20): ")
    )

    total, used, free = shutil.disk_usage(path)

    total_gb = total / (1024 ** 3)
    used_gb = used / (1024 ** 3)
    free_gb = free / (1024 ** 3)
    free_percent = (free / total) * 100

    print(f"\nDisk usage for: {path}")
    print(f"Total: {total_gb:.2f} GB")
    print(f"Used:  {used_gb:.2f} GB")
    print(f"Free:  {free_gb:.2f} GB ({free_percent:.1f}%)")

    if free_percent < warning_threshold:
        print("WARNING: Low disk space")


if __name__ == "__main__":
    check_disk_space()
