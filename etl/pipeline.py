from etl.extract.base import Extractor
from etl.load.base import Loader
from etl.transform.base import Transformer


class ETLPipeline:
    """Coordinates extraction, transformation and loading."""

    def __init__(
        self,
        extractor: Extractor,
        transformer: Transformer,
        loader: Loader,
    ):
        self.extractor = extractor
        self.transformer = transformer
        self.loader = loader

    def run(self) -> int:
        count = 0

        for raw in self.extractor.extract():
            transformed = self.transformer.transform(raw)
            self.loader.load(transformed)
            count += 1

        return count
