from abc import ABC, abstractmethod


class Transformer(ABC):
    """Transform raw records into domain-ready data."""

    @abstractmethod
    def transform(self, record: dict) -> dict:
        """Transform a single record."""
