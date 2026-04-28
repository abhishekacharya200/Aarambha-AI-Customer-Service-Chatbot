from abc import ABC, abstractmethod


class BaseTool(ABC):
    name: str = ''
    description: str = ''

    @abstractmethod
    def run(self, entities: dict, session_id: str) -> str:
        pass

    def __call__(self, entities: dict, session_id: str) -> str:
        return self.run(entities, session_id)
