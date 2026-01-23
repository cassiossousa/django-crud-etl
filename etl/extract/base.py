from abc import ABC, abstractmethod
from typing import Iterable


class Extractor(ABC):
    """Extract raw data from a source."""

    @abstractmethod
    def extract(self) -> Iterable[dict]:
        """Return raw extracted records."""
