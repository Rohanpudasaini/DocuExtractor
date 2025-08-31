from abc import ABC, abstractmethod

from fastapi import UploadFile


class FileService(ABC):
    @abstractmethod
    def __init__(self, save_location) -> None: ...

    @abstractmethod
    async def save(self, file: UploadFile) -> None: ...

    @abstractmethod
    async def parse_file(self) -> str: ...
