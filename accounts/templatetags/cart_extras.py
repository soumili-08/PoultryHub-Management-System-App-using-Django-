from django import template

register = template.Library()

@register.filter
def cart_total_quantity(cart):
    """
    Returns the total number of items in the cart.
    Example: 2 items of medicine A + 3 items of medicine B = 5
    """
    return sum(item['quantity'] for item in cart)

@register.filter
def cart_total_price(cart):
    """
    Returns the total price of all items in the cart.
    Assumes each cart item is a dict with 'quantity' and 'price' keys.
    """
    return sum(item['quantity'] * item['price'] for item in cart)

@register.filter
def cart_item_subtotal(item):
    """
    Returns subtotal for a single cart item.
    Assumes item is a dict with 'quantity' and 'price'.
    """
    return item['quantity'] * item['price']
