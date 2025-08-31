from files.pdf_service import PDFService
from lib.errors import BadRequest

services = {"pdf": PDFService}


class ServiceFactory:
    def __init__(self, service: str, *args, **kwargs) -> None:
        if services.get(service):
            self.instance = services[service](*args, **kwargs)
        else:
            raise BadRequest(f"No service for {service}")

    def get_instance(self):
        return self.instance
