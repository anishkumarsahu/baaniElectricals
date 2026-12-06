from django import template

from home.roles import effective_group_names

register = template.Library()


@register.filter(name='has_group')
def has_group(user, group_name):
    return group_name in effective_group_names(user)

@register.filter(name='convert')
def formatINR(number):
    s, *d = str(number).partition(".")
    r = ",".join([s[x-2:x] for x in range(-3, -len(s), -2)][::-1] + [s[-3:]])
    return "".join([r] + d)