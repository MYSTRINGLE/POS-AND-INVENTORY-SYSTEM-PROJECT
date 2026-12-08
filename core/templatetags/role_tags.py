from django import template

register = template.Library()


@register.filter(name="has_role")
def has_role(user, role_names):
    if not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    roles = [r.strip() for r in role_names.split(",")]
    return user.groups.filter(name__in=roles).exists()
