"view.py"
"author: nblizard"
"sdev220 mod6 django project"
"url: https://github.com/normc812/mod6_program_assign_ncb.git"
# purpose: views.py for registration app
# Opening the page sends a GET request and shows an empty form. 
# from ast import If Clicking Submit sends a POST request, which is the event,
# and the view validates it. 
# If validation fails, the form comes back with error messages. 
# If it passes, the collected values go to the results page."
# render builds an HTML page from a template plus data.


from django.shortcuts import render
# get the form class from forms.py.
from .forms import StudentForm


# One view handles both showing the form (GET) and processing it (POST).
def student_form(request):
    # The Submit button sends a POST request - this is the "event".
    if request.method == "POST":
        form = StudentForm(request.POST)  # fill the form with submitted data
        if form.is_valid():  # runs all validation, including blank-name/ID checks
            data = form.cleaned_data  # dictionary of the collected values
            # Pass the values to the results page template.
            return render(request, "registration/results.html", {"data": data})
        # If invalid, fall through and redisplay the form with error messages.
    else:
        form = StudentForm()  # GET request: show an empty form
    # Show the form page (empty, or with errors after a failed submit).
    return render(request, "registration/form.html", {"form": form})
