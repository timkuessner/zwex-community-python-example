import os
import sys


def main() -> int:
    data_dir = os.environ.get("ZWEX_DATA_DIR", "")
    if data_dir and os.path.isdir(data_dir):
        log = os.path.join(data_dir, "install.log")
        if os.path.isfile(log):
            os.remove(log)
    print("pre-remove hook ran; cleaning up.")
    return 0


if __name__ == "__main__":
    sys.exit(main())