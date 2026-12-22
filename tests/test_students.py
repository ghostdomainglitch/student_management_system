import unittest
from students import students, find_student, register_students, update_student, delete_student
from unittest.mock import patch
from copy import deepcopy
class TestFindStudent(unittest.TestCase):
    

    def setUp(self):
        self.original_students = deepcopy(students)
        students.clear()
        students.append({
            "name": "John",
            "age": 20,
            "course": "Computer Science"
        })

    def tearDown(self):
        students.clear()
        students.extend(self.original_students)

    def test_find_existing_student(self):
        result = find_student("John")
        self.assertIsNotNone(result)

    def test_find_non_existing_student(self):
        result = find_student("Emeka")
        self.assertIsNone(result)

    def test_find_student_case_insensitive(self):
        result = find_student("JOHN")
        self.assertIsNotNone(result)

    def test_find_student_returns_correct_details(self):
        result = find_student("John")

        self.assertEqual(result["name"], "John")
        self.assertEqual(result["age"], 20)
        self.assertEqual(result["course"], "Computer Science")

    def test_find_student_with_extra_spaces(self):
        result = find_student(" John ")
        self.assertIsNotNone(result)

    def test_find_student_with_empty_search(self):
        result = find_student("")
        self.assertIsNone(result)

    def test_register_student(self):
        user_inputs = ["Emeka", "21", "Mathematics", "no"]

        with patch("builtins.input", side_effect=user_inputs):
            register_students()

        self.assertEqual(len(students), 2)
        self.assertEqual(students[1]["name"], "Emeka")
        self.assertEqual(students[1]["age"], 21)
        self.assertEqual(students[1]["course"], "Mathematics")

    def test_register_student_rejects_invalid_age(self):
        user_inputs = ["Emeka", "abc", "0", "21", "Mathematics", "no"]

        with patch("builtins.input", side_effect=user_inputs):
            register_students()

        self.assertEqual(students[1]["age"], 21)

    def test_register_multiple_students(self):
        user_inputs = [
            "Emeka", "21", "Mathematics", "yes",
            "Ada", "19", "Physics", "no"
        ]

        with patch("builtins.input", side_effect=user_inputs):
            register_students()

        self.assertEqual(len(students), 3)
        self.assertEqual(students[1]["name"], "Emeka")
        self.assertEqual(students[2]["name"], "Ada")

    def test_update_existing_student(self):
        user_inputs = ["John", "Mathematics", "22"]

        with patch("builtins.input", side_effect=user_inputs):
            result = update_student()

        self.assertTrue(result)
        self.assertEqual(students[0]["course"], "Mathematics")
        self.assertEqual(students[0]["age"], 22)

    def test_update_non_existing_student(self):
        user_inputs = ["Emeka"]

        with patch("builtins.input", side_effect=user_inputs):
            result = update_student()

        self.assertFalse(result)
        self.assertEqual(len(students), 1)

    def test_delete_existing_student(self):
        user_inputs = ["John"]

        with patch("builtins.input", side_effect=user_inputs):
            result = delete_student()

        self.assertTrue(result)
        self.assertEqual(len(students), 0)
    def test_delete_non_existing_student(self):
        user_inputs = ["Emeka"]

        with patch("builtins.input", side_effect=user_inputs):
            result = delete_student()

        self.assertFalse(result)
        self.assertEqual(len(students), 1)

    def test_update_student_rejects_invalid_age(self):
        user_inputs = ["John", "Mathematics", "abc", "0", "22"]

        with patch("builtins.input", side_effect=user_inputs):
            result = update_student()

        self.assertTrue(result)
        self.assertEqual(students[0]["age"], 22)
        self.assertEqual(students[0]["course"], "Mathematics")