from abc import ABC
from ..Errors.errors import Errors

errors_container = Errors()

class MHType(ABC):
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if '__new__' not in cls.__dict__:
            errors_container.add(
                f"Класс {cls.__name__} должен переопределить метод __new__"
            )

class IntType(MHType):
    def __new__(cls):
        return int
    
if errors_container.print():
    print(IntType())