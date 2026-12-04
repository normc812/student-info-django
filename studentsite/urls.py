"urls.py"
"author: nblizard"
"sdev220 mod6 django project"
"url: https://github.com/normc812/mod6_program_assign_ncb.git"
"purpose: forms.py for registration app"
# This routes the site's front page to the view.

#   path() maps a URL pattern to a view function.
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),          # built-in admin site
    path("", include("registration.urls")),   # hand everything else to the registration app
]