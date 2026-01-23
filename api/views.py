import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from api.repositories import ProductRepository
from api.serializers import product_to_dict
from api.services import ProductService

service = ProductService(repository=ProductRepository())


@csrf_exempt
def products_view(request):
    """Base view to handle endpoints without IDs (list, create)."""
    if request.method == "GET":
        products = service.list_products()
        return JsonResponse([product_to_dict(p) for p in products], safe=False)

    if request.method == "POST":
        data = json.loads(request.body)
        product = service.create_product(data)
        return JsonResponse(product_to_dict(product), status=201)

    return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def product_detail_view(request, product_id: int):
    """Gets all details of a product by its database ID."""
    try:
        if request.method == "GET":
            product = service.get_product(product_id)
            return JsonResponse(product_to_dict(product))

        if request.method == "PUT":
            data = json.loads(request.body)
            product = service.update_product(product_id, data)
            return JsonResponse(product_to_dict(product))

        if request.method == "DELETE":
            service.delete_product(product_id)
            return JsonResponse({}, status=204)

        return JsonResponse({"error": "Method not allowed"}, status=405)

    except ValueError as exc:
        return JsonResponse({"error": str(exc)}, status=404)
