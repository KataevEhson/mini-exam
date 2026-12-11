from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied
from rest_framework.response import Response




def custom_login_requered(func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_fill_path)
        return func(request, *args, **kwargs)
    return wrapper




        



def custom_permission_requered(req_premissons:list):
    def has_permissions(func):
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect_to_login(request.get_full_path)
            if request.user.is_superuser:
                return func(request, *args, **kwargs)
            user_premissions = [perm.codename for perm in request.user.user_permissions.all()]
            print("user permission", user_premissions)
            print("requered permissions", req_premissons)
            for i in req_premissons:
                if not i in user_premissions:
                    raise PermissionDenied()

            return func(request, *args, **kwargs)
        return wrapper
    return has_permissions






def custom_staff_required(func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            return Response({"message":"Доступ запрешшен страница тока для админа"})

        return func(request, *args, **kwargs)

    return wrapper








def has_permission_or_readonly(req_permissions):
    def decorator(func):
        def wrapper(request, *args, **kwargs):
            if request.method == "GET" or request.user.has_perms(req_permissions):
                return func(request, *args, **kwargs)

            return Response({"detail": "Нет доступа"})

        return wrapper
    return decorator
