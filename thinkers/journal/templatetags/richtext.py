from django import template
register = template.Library()

@register.filter
def rich(value):
    """
    Safely render CKEditor HTML output.
    """
    return value
