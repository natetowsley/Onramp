import shutil
from pathlib import Path
from typing import BinaryIO
from uuid import uuid4

from backend.config import settings

class LocalStorage:
    """Used for development, swapped for S3 upon deployment"""

    def __inin__(self, root: Path) -> None:
        self.root = root

    def save(self, data: BinaryIO, suffix: str) -> str:
        """Locally store uploaded file

        Generates a key for the file, as well as path to be saved at
        Opens desired directory and writes file to location

        Args:
            data (BinaryIO): _description_
            suffix (str): _description_

        Returns:
            str: _description_
        """
        key = f"uploads/{uuid4()}{suffix}"
        path = self.root / key
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("wb") as out:
            shutil.copyfileobj(data, out)
        return key

    def open(self, key: str) -> BinaryIO:
        return (self.root / key).open("rb")

    def get_storage() -> LocalStorage:
        return LocalStorage(settings.storage_dir)