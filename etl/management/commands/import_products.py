from pathlib import Path

from django.core.management.base import BaseCommand

from etl.extract.json_file import JSONFileExtractor
from etl.load.django_orm import DjangoProductLoader
from etl.pipeline import ETLPipeline
from etl.transform.product import ProductTransformer


class Command(BaseCommand):
    help = "Import products using ETL pipeline."

    def handle(self, *args, **options):
        pipeline = ETLPipeline(
            extractor=JSONFileExtractor(Path("data/products.json")),
            transformer=ProductTransformer(),
            loader=DjangoProductLoader(),
        )

        count = pipeline.run()
        self.stdout.write(self.style.SUCCESS(f"Imported {count} product(s)"))
