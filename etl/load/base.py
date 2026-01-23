from abc import ABC, abstractmethod


class Loader(ABC):
    """Persist transformed records."""

    @abstractmethod
    def load(self, record: dict) -> None:
        """Persist a single transformed record."""
