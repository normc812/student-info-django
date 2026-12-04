"tests.py"
"author: nblizard"
"sdev220 mod6 django project"
"url: https://github.com/normc812/mod6_program_assign_ncb.git"
"purpose: tests for registration forms"


from django.test import TestCase

class FormTests(TestCase):
    # Valid submission shows the summary page with the name formatted First LAST.
    def test_valid(self):
        r = self.client.post("/", {"first_name": "norman", "last_name": "blizard", "student_id": "123",
                                   "major": "Information Technology", "class_standing": "Senior",
                                   "languages": ["Python", "SQL"], "graduation_year": 2027})
        self.assertContains(r, "Student Registration Summary")
        self.assertContains(r, "Python, SQL")
        self.assertContains(r, "Norman BLIZARD")
    # Blank first name, last name, and ID each show an error message.
    def test_blank(self):
        r = self.client.post("/", {"first_name": " ", "last_name": "", "student_id": "",
                                   "major": "Information Technology", "class_standing": "Senior",
                                   "graduation_year": 2027})
        self.assertContains(r, "First Name cannot be blank.")
        self.assertContains(r, "Last Name cannot be blank.")
        self.assertContains(r, "Student ID cannot be blank.")