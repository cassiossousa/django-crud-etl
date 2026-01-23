class ProductImportService:
    """
    Coordinates the ETL pipeline.
    """

    def __init__(self, transformer, loader):
        self.transformer = transformer
        self.loader = loader

    def import_product(self, raw: dict):
        transformed = self.transformer.transform(raw)
        return self.loader.load(transformed)
