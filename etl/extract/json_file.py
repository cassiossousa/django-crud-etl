import json
from pathlib import Path

from etl.extract.base import Extractor


class JSONFileExtractor(Extractor):
    def __init__(self, path: Path):
        self.path = path

    def extract(self):
        with self.path.open() as f:
            return json.load(f)
