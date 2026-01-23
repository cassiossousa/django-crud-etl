from api.models import Product
from etl.load.base import Loader


class DjangoProductLoader(Loader):
    def load(self, record: dict) -> None:
        Product.objects.update_or_create(
            sku=record["sku"],
            defaults=record,
        )
