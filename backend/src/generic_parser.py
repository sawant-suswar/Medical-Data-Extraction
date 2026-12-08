from abc import ABC,abstractmethod

class Generic_Parser(ABC):
    def __init__(self,text):
        self.text = text

    @abstractmethod
    def parse(self):
        pass

