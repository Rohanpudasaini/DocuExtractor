import asyncio

import aiofiles
import pymupdf
from fastapi import UploadFile

from files.file_service import FileService
from lib.errors import BadRequest


class PDFService(FileService):
    def __init__(self, save_location) -> None:
        self.location = save_location

    async def save(self, file: UploadFile) -> None:
        if file.content_type != "application/pdf":
            raise BadRequest("Invalid file format only PDF is supported")
        async with aiofiles.open(self.location, "wb") as buffer:
            content = await file.read()
            await buffer.write(content)

    async def parse_file(self) -> str:
        def _extract():
            parsed_text = []
            with pymupdf.open(self.location) as document:
                for page in document.pages():
                    parsed_text.append(page.get_text())  # type: ignore
                return "".join(parsed_text)

        return await asyncio.to_thread(_extract)
