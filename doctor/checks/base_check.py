# class for executing basic file structure checks
from pathlib import Path
from ..exceptions import MissingGitIgnoreError

class BaseCheck():
    def file_check(self, *paths: Path) -> bool:
        for path in paths:
            if not path.exists():
                raise FileNotFoundError(path)
        return True
            
    def check_gitignore(self, *, files: set[str]) -> set:
        """
        Raises
            MissingGitIgnoreError

        Returns
            set of the non-mentioned files
        """
        try:
            with open(".gitignore", "r") as gitignore:
                lines = gitignore.readlines()

        except FileNotFoundError:
            raise MissingGitIgnoreError
        
        for line in lines:
            sep_lines = line.split()
            for line in sep_lines:
                if line == "#" in line: break
                if line in files: files.pop(line)
        return files
    