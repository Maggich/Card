from django.shortcuts import get_object_or_404, redirect, render

from .models import Product

CART_SESSION_ID = "cart"


def _get_cart(request) -> dict:
    """
    Достаём корзину из сессии или создаём новую пустую.
    """
    cart = request.session.get(CART_SESSION_ID)
    if cart is None:
        cart = {}
        request.session[CART_SESSION_ID] = cart
    return cart


def product_list(request):
    products = Product.objects.all()
    return render(request, "store/product_list.html", {"products": products})


def cart_detail(request):
    cart = _get_cart(request)
    cart_items = []
    total_price = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        item_total = product.price * quantity
        cart_items.append(
            {
                "product": product,
                "quantity": quantity,
                "item_total": item_total,
            }
        )
        total_price += item_total

    context = {
        "cart_items": cart_items,
        "total_price": total_price,
    }
    return render(request, "store/cart.html", context)


def cart_add(request, product_id):
    cart = _get_cart(request)
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    request.session.modified = True
    return redirect("cart_detail")


def cart_remove(request, product_id):
    cart = _get_cart(request)
    key = str(product_id)
    if key in cart:
        if cart[key] > 1:
            cart[key] -= 1
        else:
            del cart[key]
        request.session.modified = True
    return redirect("cart_detail")


def cart_clear(request):
    request.session[CART_SESSION_ID] = {}
    request.session.modified = True
    return redirect("cart_detail")


