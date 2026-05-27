from django.shortcuts import redirect
from functools import wraps


def admin_protection(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.is_authenticated and request.user.is_staff:
            return view_func(request, *args, **kwargs)
        return redirect('admin.login')  # change if your login URL name is different
    return wrapper