from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Producto

@api_view(['GET'])
def productos_api(request):
    productos = Producto.objects.all().values('id', 'nombre', 'precio')
    return Response(list(productos))
from django.http import HttpResponse

def home(request):
    return HttpResponse("Bienvenido a la API de productos")
