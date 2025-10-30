import csv
import os

class Student:
    CSV_FILE = "students.csv"
    students_list = []
    students_dict = {}

    def __init__(self, email_address, first_name, last_name, course_id, grade, marks):
        self.email_address = email_address
        self.first_name = first_name
        self.last_name = last_name
        self.course_id = course_id
        self.grade = grade
        # ensure marks is stored as int if provided
        self.marks = int(marks) if marks is not None and marks != "" else None

    def __repr__(self):
        return f"Student({self.email_address}, {self.first_name}, {self.last_name}, {self.course_id}, {self.grade}, {self.marks})"

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email_address}) - Course: {self.course_id}, Grade: {self.grade}, Marks: {self.marks}"

    @classmethod
    def load_from_csv(cls, filename=None):
        """Load all student records from the CSV file into the class list and dict."""
        if filename is None:
            filename = cls.CSV_FILE
        cls.students_list.clear()
        cls.students_dict.clear()
        if not os.path.exists(filename):
            # If file doesn't exist, create an empty file
            open(filename, 'w').close()
            return
        with open(filename, mode='r', newline='') as file:
            reader = csv.reader(file)
            for row in reader:
                if not row:
                    continue
                # Expected CSV format: Email, FirstName, LastName, CourseID, Grade, Marks
                email, first_name, last_name, course_id, grade, marks = row
                student = Student(email, first_name, last_name, course_id, grade, marks)
                cls.students_list.append(student)
                cls.students_dict[email] = student

    @classmethod
    def save_to_csv(cls, filename=None):
        """Save all student records from the class list to the CSV file."""
        if filename is None:
            filename = cls.CSV_FILE
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            for student in cls.students_list:
                writer.writerow([
                    student.email_address, student.first_name, student.last_name,
                    student.course_id, student.grade,
                    student.marks if student.marks is not None else ""
                ])

    @classmethod
    def add_new_student(cls, email, first_name, last_name, course_id, marks, grade=None):
        """
        Add a new student with given details. Compute letter grade from marks if grade not provided.
        Returns the new Student object or raises ValueError if email already exists or data is invalid.
        """
        email = email.strip()
        if email == "" or first_name.strip() == "" or last_name.strip() == "" or course_id.strip() == "":
            raise ValueError("Student email, name, and course ID cannot be empty.")
        if email in cls.students_dict:
            raise ValueError(f"Student with email {email} already exists.")
        # Determine grade from marks if not explicitly provided
        if grade is None:
            try:
                # Use Grade class to get letter grade if available
                from checkmygrade.grade import Grade
                if marks is not None:
                    grade = Grade.get_letter_grade(float(marks))
                else:
                    grade = ""
            except ImportError:
                grade = ""
        student = Student(email, first_name, last_name, course_id, grade, marks)
        # Update in-memory structures
        cls.students_list.append(student)
        cls.students_dict[email] = student
        # Append new record to CSV file
        with open(cls.CSV_FILE, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([email, first_name, last_name, course_id, grade, marks])
        return student

    @classmethod
    def delete_student(cls, email):
        """
        Delete a student by email. Returns True if deleted, False if not found.
        """
        if email in cls.students_dict:
            # Remove from list and dict
            cls.students_list = [s for s in cls.students_list if s.email_address != email]
            del cls.students_dict[email]
            # Save updated list to CSV
            cls.save_to_csv()
            return True
        else:
            return False

    @classmethod
    def update_student_record(cls, email, first_name=None, last_name=None, course_id=None, marks=None, grade=None):
        """
        Update fields of an existing student record. Only non-None fields are updated.
        If marks is updated (and grade not provided), the letter grade is recalculated.
        Returns True if updated, or False if student not found.
        """
        if email not in cls.students_dict:
            return False
        student = cls.students_dict[email]
        # Update provided fields
        if first_name is not None:
            student.first_name = first_name
        if last_name is not None:
            student.last_name = last_name
        if course_id is not None:
            student.course_id = course_id
        if marks is not None:
            student.marks = int(marks)
            # Recalculate grade from marks if no grade explicitly given
            if grade is None:
                try:
                    from checkmygrade.grade import Grade
                    grade = Grade.get_letter_grade(float(marks))
                except ImportError:
                    grade = student.grade
        if grade is not None:
            student.grade = grade
        # Persist changes to file
        cls.save_to_csv()
        return True

    @classmethod
    def display_records(cls):
        """Print all students' records in a readable format."""
        for student in cls.students_list:
            print(student)

    def check_my_grades(self):
        """Print and return the letter grade for this student."""
        print(f"Grade for {self.first_name} {self.last_name}: {self.grade}")
        return self.grade

    def check_my_marks(self):
        """Print and return the numeric marks for this student."""
        print(f"Marks for {self.first_name} {self.last_name}: {self.marks}")
        return self.marks

    @classmethod
    def search_by_name(cls, name_query):
        """
        Search students by first or last name (case-insensitive).
        Returns a list of matching Student objects and prints the time taken.
        """
        import time
        start = time.perf_counter()
        q = name_query.lower()
        results = [s for s in cls.students_list 
                   if q in s.first_name.lower() or q in s.last_name.lower()]
        end = time.perf_counter()
        duration_ms = (end - start) * 1000.0
        print(f"Search for '{name_query}' took {duration_ms:.4f} ms and found {len(results)} result(s).")
        return results

    @classmethod
    def search_by_grade(cls, grade_query):
        """
        Search students by letter grade (exact match, case-insensitive).
        Returns a list of matching Student objects and prints the search time.
        """
        import time
        start = time.perf_counter()
        g = grade_query.lower()
        results = [s for s in cls.students_list if s.grade.lower() == g]
        end = time.perf_counter()
        duration_ms = (end - start) * 1000.0
        print(f"Search for grade '{grade_query}' took {duration_ms:.4f} ms and found {len(results)} result(s).")
        return results

    @classmethod
    def sort_by_name(cls, descending=False):
        """
        Sort the student records by name (last name, then first name).
        Returns the sorted list and prints the time taken for sorting.
        """
        import time
        start = time.perf_counter()
        sorted_list = sorted(cls.students_list, key=lambda s: (s.last_name, s.first_name), reverse=descending)
        end = time.perf_counter()
        duration_ms = (end - start) * 1000.0
        order = "descending" if descending else "ascending"
        print(f"Sorting by name ({order}) took {duration_ms:.4f} ms.")
        # Update internal list and dict to the sorted order
        cls.students_list = sorted_list
        cls.students_dict = {s.email_address: s for s in cls.students_list}
        return cls.students_list

    @classmethod
    def sort_by_marks(cls, descending=False):
        """
        Sort the student records by numeric marks.
        Returns the sorted list and prints the time taken for sorting.
        """
        import time
        start = time.perf_counter()
        # Use -inf for None marks to sort them first (or last depending on order)
        sorted_list = sorted(cls.students_list, 
                             key=lambda s: (s.marks if s.marks is not None else -float('inf')), 
                             reverse=descending)
        end = time.perf_counter()
        duration_ms = (end - start) * 1000.0
        order = "descending" if descending else "ascending"
        print(f"Sorting by marks ({order}) took {duration_ms:.4f} ms.")
        cls.students_list = sorted_list
        cls.students_dict = {s.email_address: s for s in cls.students_list}
        return cls.students_list

    @classmethod
    def get_grade_statistics_for_course(cls, course_id):
        """
        Calculate the average and median marks for a given course.
        Returns a tuple (average, median). If no marks available, returns (None, None).
        """
        marks = [s.marks for s in cls.students_list if s.course_id == course_id and s.marks is not None]
        if not marks:
            return None, None
        avg = sum(marks) / len(marks)
        marks.sort()
        n = len(marks)
        if n % 2 == 1:
            median = marks[n//2]
        else:
            median = (marks[n//2 - 1] + marks[n//2]) / 2
        return avg, median

    @classmethod
    def find_by_course(cls, course_id):
        """Return a list of all students enrolled in the given course_id."""
        return [s for s in cls.students_list if s.course_id == course_id]
