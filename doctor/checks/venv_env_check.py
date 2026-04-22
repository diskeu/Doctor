from .base_check import BaseCheck
from ..issues import Issues # logging
from pathlib import Path
from ..exceptions import MissingGitIgnoreError, PathNotFoundError

class EnvCheck(BaseCheck):
    ENV_NAMES = {".env", "env", "venv", ".venv"}
    def __init__(self, issues: Issues):
        self.Issues = issues

    def env_check(self) -> Issues:
        for path in self.ENV_NAMES:
            try:
                self.file_check(Path(path), path_is_dir=None)
            except PathNotFoundError:
                # Issues log error
                continue
            try:
                self.check_gitignore(files={Path(path)})
            except MissingGitIgnoreError:
                # Issues log error
                ...
    
