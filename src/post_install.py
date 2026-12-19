import os
import sys


def main() -> int:
    name = os.environ.get("ZWEX_TOOL_NAME", "?")
    version = os.environ.get("ZWEX_TOOL_VERSION", "?")
    previous = os.environ.get("ZWEX_PREVIOUS_VERSION")
    data_dir = os.environ.get("ZWEX_DATA_DIR", "")

    if data_dir:
        os.makedirs(data_dir, exist_ok=True)
        with open(os.path.join(data_dir, "install.log"), "a", encoding="utf-8") as log:
            action = f"updated {previous} ->" if previous else "installed"
            log.write(f"{action} {version}\n")

    print(f"{name} {version} ready (post-install hook ran).")
    return 0


if __name__ == "__main__":
    sys.exit(main())