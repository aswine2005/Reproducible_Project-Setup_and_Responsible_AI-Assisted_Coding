"""Print the interpreter and key project package versions."""

from importlib.metadata import PackageNotFoundError, version
import platform

from textstats import __version__ as textstats_version

KEY_PACKAGES = ("pytest", "iniconfig", "packaging", "pluggy", "Pygments")


def main() -> int:
    print(f"Python: {platform.python_version()}")
    print(f"textstats: {textstats_version} (local project package)")
    missing_packages = []
    for package in KEY_PACKAGES:
        try:
            installed_version = version(package)
        except PackageNotFoundError:
            print(f"{package}: not installed")
            missing_packages.append(package)
        else:
            print(f"{package}: {installed_version}")
    if missing_packages:
        print("Install the pinned packages with: python -m pip install -r requirements.txt")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
