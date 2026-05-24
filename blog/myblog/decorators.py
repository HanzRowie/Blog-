from django.shortcuts import redirect

def admin_only(function):
    def func(request, *args, **kwargs):
        if request.user.is_authenticated:
            if request.user.is_staff and request.user.is_superuser:
                return function(request, *args, **kwargs)
            else:
                return redirect('user_dashboard')
        else:
            return redirect('login')
    return func
            