from django.http import Http404
from django.shortcuts import render

temp_data = [
    {"id": 1, "name": "Pen", "price": 10, "stock": 45},
    {"id": 2, "name": "Pencil", "price": 4, "stock": 45},
    {"id": 3, "name": "Stapler", "price": 230, "stock": 45},
    {"id": 4, "name": "Keyboard", "price": 1344, "stock": 45},
    {"id": 5, "name": "Mobile", "price": 14343, "stock": 45},
    {"id": 6, "name": "Cup", "price": 130, "stock": 45},
    {"id": 7, "name": "Mouse", "price": 1054, "stock": 45},
]


def product_list(request):
    return render(
        request,
        "products/lists.html",
        {"data": temp_data},
    )


def product_detail(request, id):
    # data = Product.objects.get(pk=id)

    try:
        data = next((x for x in temp_data if x["id"] == id))
    except Exception as e:
        raise Http404(f"Product {id} was not found")

    return render(
        request,
        "products/details.html",
        {"data": data},
    )
