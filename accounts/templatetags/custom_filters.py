from django import template

register = template.Library()

@register.filter
def multiply(value, arg):
    """Multiply numeric values safely."""
    try:
        return float(value) * float(arg)
    except (ValueError, TypeError):
        return ''
