N Blizard

A Django app for SDEV 220 that collects student information through an HTML form and shows a Student Registration Summary page after the form is submitted.

## Form Widgets

First Name and Last Name use text boxes, and so does Student ID. Major is a drop-down list, Class Standing uses radio buttons, Programming Languages Known uses checkboxes, Expected Graduation Year is a number input, and Comments is a multi-line text area. A Submit button sends the form.

## Split Name Fields

The assignment lists a single Student Name text box. This app splits it into First Name and Last Name boxes so the name can be formatted the same way every time. Both boxes are required, so the rule that Student Name cannot be blank still applies, and a box with only spaces counts as blank. After validation, the first name gets a leading capital on each word and the last name is changed to full capitals, so "norman blizard" becomes "Norman BLIZARD". The form's clean() method then joins the two into one student_name value, and the results page shows it on the single Student Name line the assignment asks for.

## Validation

If First Name, Last Name, or Student ID is blank, the form page reloads with a red error message and a note beside each empty box. If everything is valid, the collected values are passed to the results page.

## Run

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

Open http://127.0.0.1:8000/ in a browser.

## Tests

    python manage.py test

One test submits a valid form and checks the summary page, including the Norman BLIZARD formatting. The other submits blank names and ID and checks that all three error messages appear.