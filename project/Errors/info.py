from abc import abstractmethod, ABC

class Info(ABC):
    @abstractmethod
    def __init__(self):
        self.info = []

    @abstractmethod
    def add(self, info):
        self.info += [info]

    def get(self):
        return Info
    
    def print(self):
        for info_element in self.info:
            print(info_element)
        return Info