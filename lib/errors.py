from fastapi import HTTPException


class BadRequest(HTTPException):
    def __init__(self, msg) -> None:
        super().__init__(400, msg,)

