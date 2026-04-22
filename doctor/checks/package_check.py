from .base_check import BaseCheck
from ..exceptions import PathNotFoundError
from pathlib import Path
# from ..issues import Issues
import subprocess
import sys

class PackageCheck(BaseCheck):
    def __init__(self, issues):
        self.issues = issues

    @property
    def requirements(self) -> dict[str, str]:
        if (packages := getattr(self, "_packages", None)):
            return packages
        freeze = subprocess.run(
            [sys.executable, "-m", "pip", "freeze"],
            capture_output=True
        )
        freeze_str: str = freeze.stdout.decode()
        packages = {
            package: version
            for freeze_line in (
                line.split("==")
                for line in
                freeze_str.split("\n")
                if line
            )
            for package, version in freeze_line
            if not freeze_line.lstrip().startswith("#")
        }
        self._packages = packages

        return packages
    
    def validate_requirements(self):
        path = Path("requirements.txt")
        package_file = []
        try:
            package_file: list[str] = (
                requirements.split("\n")
                for requirements in
                path.read_text() if
                self.file_check(path)
            )
        except PathNotFoundError:
            # log
            ...
        except FileNotFoundError:
            # log
            ...
        for package_line in package_file:
            package, version = package_line.split("==")
            if file_package_version := (self.requirements.get(package)):
                if file_package_version != version:
                    # log
                    ...
            else:
                # log
                ...

