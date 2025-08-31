import aiofiles
from fastapi import UploadFile

from lib.errors import BadRequest


class FileService:
    def __init__(self, save_loacation) -> None:
        self.location = save_loacation

    async def save(self, file: UploadFile):
        if file.content_type != "application/pdf":
            raise BadRequest("Invalid file format only PDF is supported")
        async with aiofiles.open(self.location, "wb") as buffer:
            content = await file.read()
            await buffer.write(content)
