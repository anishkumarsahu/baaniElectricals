from django.contrib.auth.models import Group

PROPRIETOR_ADMIN = 'Proprietor Admin'


def effective_group_names(user):
    groups = set(user.groups.values_list('name', flat=True))
    if PROPRIETOR_ADMIN in groups:
        groups.add('Admin')
    return groups


def request_group_names(request):
    if not hasattr(request, '_group_name_cache'):
        request._group_name_cache = effective_group_names(request.user)
    return request._group_name_cache


def set_staff_role(user, role):
    group, _ = Group.objects.get_or_create(name=role)
    groups = [group]
    if role == PROPRIETOR_ADMIN:
        admin, _ = Group.objects.get_or_create(name='Admin')
        groups.append(admin)
    user.groups.set(groups)
