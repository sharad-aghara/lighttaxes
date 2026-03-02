from abc import ABC, abstractmethod

class BaseAgent(ABC):

    @abstractmethod
    def process(self, input_data: dict, context: dict):
        pass
