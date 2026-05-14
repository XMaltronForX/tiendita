def cantidad_carrito(request):
    carrito = request.session.get('carrito', {})

    cantidad_total = 0

    for item in carrito.values():
        cantidad_total += item['cantidad']

    return {
        'cantidad_carrito': cantidad_total
    }