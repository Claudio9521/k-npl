from django.shortcuts import redirect

class RedirectNonStaffFromAdmin:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/admin/"):
            if request.user.is_authenticated and not request.user.is_staff:
                return redirect("/")  # oppure /oidc/authenticate/

        return self.get_response(request)