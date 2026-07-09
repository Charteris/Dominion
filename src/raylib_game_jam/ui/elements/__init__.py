from abc import abstractmethod


class Element:
    @abstractmethod
    def process_inputs(self): ...

    @abstractmethod
    def render(self): ...
