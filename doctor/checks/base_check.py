# class for executing basic file structure checks
from pathlib import Path
from ..exceptions import MissingGitIgnoreError, PathNotFoundError, DirectoryNotFound

class BaseCheck():
    def file_check(self, *paths: Path, path_is_dir: bool | None = False) -> bool:
        for path in paths:
            if not path.exists():
                raise PathNotFoundError
            if path_is_dir == True:
                if not path.is_dir(): raise DirectoryNotFound
            if path_is_dir == False:
                if not path.is_file(): raise FileNotFoundError
        return True
            
    def check_gitignore(self, *, files: set[str]) -> set:
        """
        Raises
            MissingGitIgnoreError

        Returns
            set of the non-mentioned files
        """
        try:
            self.file_check(".gitignore")
        except (FileNotFoundError, PathNotFoundError):
            raise MissingGitIgnoreError
        
        with open(".gitignore", "r") as gitignore:
            lines = gitignore.readlines()
        
        for line in lines:
            sep_lines = line.split()
            for line in sep_lines:
                if line == "#" in line: break
                if line in files: files.pop(line)
        return files
    