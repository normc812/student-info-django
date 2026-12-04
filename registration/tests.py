"tests.py"
"author: nblizard"
"sdev220 mod6 django project"
"url: https://github.com/normc812/mod6_program_assign_ncb.git"
"purpose: tests for registration forms"


from django.test import TestCase

class FormTests(TestCase):
    # Valid submission shows the summary page with the name formatted First LAST.
    def test_valid(self):
        r = self.client.post("/", {"student_name": "norman blizard", "student_id": "123", "major": "Information Technology",
                                   "class_standing": "Senior", "languages": ["Python", "SQL"], "graduation_year": 2027})
        self.assertContains(r, "Student Registration Summary")
        self.assertContains(r, "Python, SQL")
        self.assertContains(r, "Norman BLIZARD")
    # Blank name and ID show error messages.
    def test_blank(self):
        r = self.client.post("/", {"student_name": " ", "student_id": "", "major": "Information Technology",
                                   "class_standing": "Senior", "graduation_year": 2027})
        self.assertContains(r, "Student Name cannot be blank.")
        self.assertContains(r, "Student ID cannot be blank.")