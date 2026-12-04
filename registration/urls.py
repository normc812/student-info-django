"urls.py"
"author: nblizard"
"sdev220 mod6 django project"
"url: https://github.com/normc812/mod6_program_assign_ncb.git"
"purpose: forms.py for registration app"
# This routes the site's front page to the view.

# path() maps a URL pattern to a view function.
from django.urls import path
from . import views

# The app's URL list: the site root shows the student form.
urlpatterns = [
    path("", views.student_form, name="student_form"),
]