class MissingGitIgnoreError(Exception):
    def __init__(self, m: str = "Git ignore doesn't exist", file_name: str = ".gitignore"):
        super().__init__(m)
        self.m = m

class PathNotFoundError(Exception):
    def __init__(self, m: str="Path not found"):
        super().__init__(m)

class DirectoryNotFound(Exception):
    def __init__(self, m: str="Directory not found"):
        super().__init__(m)