from django.http import JsonResponse, HttpResponse
from .models import Producto

# Vista para la raíz
def home(request):
    return HttpResponse("<h1>Bienvenido a mi proyecto Django MVT</h1>")

# Vista para la API
def productos_api(request):
    productos = list(Producto.objects.values())
    return JsonResponse(productos, safe=False)
