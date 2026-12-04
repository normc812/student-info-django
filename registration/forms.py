"forms.py"
"author: nblizard"
"sdev220 mod6 django project"
"url: https://github.com/normc812/mod6_program_assign_ncb.git"
"purpose: forms.py for registration app"

# Import Django's forms library so we can describe each widget in Python.
from django import forms

# Track choices for the Major drop-down list:  
MAJOR_CHOICES = [
    ("Mechanical Engineering", "Mechanical Engineering"),
    ("Electrical Engineering", "Electrical Engineering"),
    ("Information Technology", "Information Technology"),
    ("Mechanical Engineering Technology", "Mechanical Engineering Technology"),
    ("Electrical Engineering Technology", "Electrical Engineering Technology"),
    ("Software Engineering", "Software Engineering"),
    ("Mathematics", "Mathematics"),
    ("physics", "Physics"),
    ("Chemistry", "Chemistry"), 
    ("Biology", "Biology"),
    ("Business Administration", "Business Administration"),
    ("Accounting", "Accounting"),
    ("Finance", "Finance"),
    ("Marketing", "Marketing"),
    ("Management", "Management"),
    ("Economics", "Economics"),
    ("Psychology", "Psychology"),
    ("Sociology", "Sociology"),
    ("Political Science", "Political Science"),
    ("History", "History"),
    ("English", "English"),
    ("Philosophy", "Philosophy"),
]

# Grade level choices for the Class Standing radio buttons.
STANDING_CHOICES = [
    ("Freshman", "Freshman"),
    ("Sophomore", "Sophomore"),
    ("Junior", "Junior"),
    ("Senior", "Senior"),
    ("Graduate", "Graduate"),
]

# Programming Languages known for the checkboxes.
LANGUAGE_CHOICES = [
    ("Python", "Python"),
    ("Java", "Java"),
    ("JavaScript", "JavaScript"),
    ("C++", "C++"),
    ("SQL", "SQL"),
    ("HTML/CSS", "HTML/CSS"),
    ("Ruby", "Ruby"),
    ("PHP", "PHP"),
    ("Swift", "Swift"),
    ("Kotlin", "Kotlin"),
]

# The form class: each attribute is a widget 
class StudentForm(forms.Form):
    # Text box; required=True means blank input fails validation.
        # Text box for the first name; blank input fails validation.
    first_name = forms.CharField(label="First Name", max_length=50, required=True,
                                 error_messages={"required": "First Name cannot be blank."})
    # Text box for the last name; also required.
    last_name = forms.CharField(label="Last Name", max_length=50, required=True,
                                error_messages={"required": "Last Name cannot be blank."})
    # Text box for the ID; also required.
    student_id = forms.CharField(label="Student ID", max_length=20, required=True,
                                 error_messages={"required": "Student ID cannot be blank."})
    # Drop-down list (Select widget is the default for ChoiceField).
    major = forms.ChoiceField(label="Major", choices=MAJOR_CHOICES)
    # Radio buttons instead of a drop-down.
    class_standing = forms.ChoiceField(label="Class Standing", choices=STANDING_CHOICES,
                                       widget=forms.RadioSelect, initial="Freshman")
    # Checkboxes; user may pick zero or more, so not required.
    languages = forms.MultipleChoiceField(label="Programming Languages Known", choices=LANGUAGE_CHOICES,
                                          widget=forms.CheckboxSelectMultiple, required=False)
    # Number input limited to a sensible range of years.
    graduation_year = forms.IntegerField(label="Expected Graduation Year", min_value=2010, max_value=2050,
                                         widget=forms.NumberInput)
    # Multi-line text area for optional comments.
    comments = forms.CharField(label="Comments", required=False,
                               widget=forms.Textarea(attrs={"rows": 4, "cols": 40}))

    # Extra check: a name made of only spaces counts as blank too.
    def clean_student_name(self):
        name = self.cleaned_data["student_name"].strip()  # remove leading/trailing spaces
        if not name:  # nothing left after stripping
            raise forms.ValidationError("Student Name cannot be blank.")
        return name  # return the cleaned value

    # Same blank-with-spaces check for the Student ID.
        # Clean the name: reject blanks, then format as "First LAST".
    def clean_student_name(self):
        name = self.cleaned_data["student_name"].strip()  # remove leading/trailing spaces
        if not name:  # nothing left after stripping
            raise forms.ValidationError("Student Name cannot be blank.")
        parts = name.split()  # break the name into words, ignoring extra spaces
        if len(parts) == 1:  # only one word typed
            return parts[0].title()  # treat it as a first name: leading capital only
        first_names = [p.title() for p in parts[:-1]]  # every word but the last gets a leading cap
        last_name = parts[-1].upper()  # last word goes to full capitals
        return " ".join(first_names + [last_name])  # put the words back together with single spaces
        # Clean the first name: reject blanks, give each word a leading capital.
        
    def clean_first_name(self):
        first = self.cleaned_data["first_name"].strip()  # remove leading/trailing spaces
        if not first:  # nothing left after stripping
            raise forms.ValidationError("First Name cannot be blank.")
        return " ".join(w.title() for w in first.split())  # "norman c" becomes "Norman C"

    # Clean the last name: reject blanks, convert to full capitals.
    def clean_last_name(self):
        last = self.cleaned_data["last_name"].strip()  # remove leading/trailing spaces
        if not last:  # nothing left after stripping
            raise forms.ValidationError("Last Name cannot be blank.")
        return " ".join(last.split()).upper()  # "van buren" becomes "VAN BUREN"

    # Runs after the field checks above; joins the two names into one value.
    def clean(self):
        cleaned = super().clean()  # let Django finish its normal checks first
        first = cleaned.get("first_name")  # None if that field failed validation
        last = cleaned.get("last_name")  # None if that field failed validation
        if first and last:  # only combine when both names passed
            cleaned["student_name"] = f"{first} {last}"  # e.g. "Norman BLIZARD"
        return cleaned  # hand the finished data back to the view