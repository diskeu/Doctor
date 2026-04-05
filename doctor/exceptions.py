from dataclasses import dataclass

@dataclass
class MissingGitIgnoreError(Exception):
    m: str = "Git ignore doesn't exist"
    file_name: str = ".gitignore"

    def __post_init__(self): super().__init__(self.m)