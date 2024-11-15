from django.shortcuts import render
import requests

def index(request):
    return render(request, 'index.html')

def home(request):
    return render(request, 'home.html')

def PaginaDeFiltradoView(request):
    # Obtener el término de búsqueda desde la solicitud del usuario
    query = request.GET.get('query', 'repuestos')  # Búsqueda por defecto "repuestos autos"
    sort_by = request.GET.get('sort_by', 'relevance')  # Ordenar por defecto: "relevance"

    # Solicitud a la API de Mercado Libre
    api_mercadolibre_url = f"https://api.mercadolibre.com/sites/MLC/search?q={query}&sort={sort_by}"
    response_mercadolibre = requests.get(api_mercadolibre_url)
    
    if response_mercadolibre.status_code == 200:
        data_mercadolibre = response_mercadolibre.json()  # Convertir la respuesta a JSON
        productos_mercadolibre = data_mercadolibre.get('results', [])  # Obtener la lista de productos
    else:
        productos_mercadolibre = []  # Si hay un error, asignamos una lista vacía

    # Solicitud a la API de eBay (es necesario un token de autorización)
    api_ebay_url = f"https://api.ebay.com/buy/browse/v1/item_summary/search?q={query}&category_ids=6000&limit=10"
    headers_ebay = {
        "Authorization": "Bearer <TU_ACCESS_TOKEN>",  # Debes reemplazar <TU_ACCESS_TOKEN> con un token válido de eBay
        "Content-Type": "application/json"
    }
    response_ebay = requests.get(api_ebay_url, headers=headers_ebay)

    if response_ebay.status_code == 200:
        data_ebay = response_ebay.json()  # Convertir la respuesta a JSON
        productos_ebay = data_ebay.get('itemSummaries', [])  # Obtener la lista de productos
    else:
        productos_ebay = []  # Si hay un error, asignamos una lista vacía

    # Pasar los productos al template
    return render(request, 'PaginaDeFiltrado.html', {
        'productos_mercadolibre': productos_mercadolibre,
        'productos_ebay': productos_ebay,
        'query': query,
        'sort_by': sort_by
    })
