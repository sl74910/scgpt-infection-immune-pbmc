from __future__ import annotations

import importlib.util
import platform
from dataclasses import dataclass


@dataclass
class PackageStatus:
    name: str
    installed: bool


REQUIRED_PACKAGES = [
    "numpy",
    "pandas",
    "scanpy",
    "anndata",
    "torch",
    "sklearn",
    "celltypist",
]


def check_packages() -> list[PackageStatus]:
    return [
        PackageStatus(name=package, installed=importlib.util.find_spec(package) is not None)
        for package in REQUIRED_PACKAGES
    ]


def main() -> None:
    print(f"Python platform: {platform.platform()}")
    for status in check_packages():
        mark = "OK" if status.installed else "MISSING"
        print(f"{mark:7s} {status.name}")


if __name__ == "__main__":
    main()
