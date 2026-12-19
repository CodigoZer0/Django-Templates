from datetime import datetime
from django.shortcuts import render


def test_view(request):
    productos = [
        {"nombre": "teclado mecánico", "categoria": "perifericos", "precio": 1250.5, "stock": 12},
        {"nombre": "mouse inalámbrico", "categoria": "perifericos", "precio": 649.9, "stock": 5},
        {"nombre": "monitor 27 pulgadas", "categoria": "pantallas", "precio": 5499.0, "stock": 3},
        {"nombre": "audífonos bluetooth", "categoria": "audio", "precio": 1890.0, "stock": 8},
        {"nombre": "webcam full hd", "categoria": "video", "precio": 980.75, "stock": 0},
        {"nombre": "silla ergonómica", "categoria": "mobiliario", "precio": 4200.0, "stock": 4},
    ]

    context = {
        "titulo": "práctica de templates y filtros en django",
        "descripcion": "En esta vista probamos filtros de texto, números, fechas, ciclos for con atributos de forloop e includes con variables.",
        "fecha_actual": datetime.now(),
        "productos": productos,
        "notas_opcionales": "",
    }
    return render(request, "templates_test/test-view.html", context)


def resumen_view(request):
    destacados = [
        {"nombre": "monitor 27 pulgadas", "categoria": "pantallas", "precio": 5499.0, "stock": 3},
        {"nombre": "silla ergonómica", "categoria": "mobiliario", "precio": 4200.0, "stock": 4},
    ]

    context = {
        "titulo": "resumen de catálogo",
        "productos": destacados,
    }
    return render(request, "templates_test/resumen.html", context)
