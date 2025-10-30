import csv
import os
from checkmygrade.student import Student
from checkmygrade.course import Course

class Professor:
    CSV_FILE = "professors.csv"
    professors_list = []
    professors_dict = {}

    def __init__(self, professor_id, name, rank, course_id):
        self.professor_id = professor_id
        self.name = name
        self.rank = rank
        self.course_id = course_id

    def __repr__(self):
        return f"Professor({self.professor_id}, {self.name}, {self.rank}, course={self.course_id})"

    def __str__(self):
        return f"{self.name} ({self.professor_id}), {self.rank}, teaches {self.course_id}"

    @classmethod
    def load_from_csv(cls, filename=None):
        """Load all professors from the CSV file into list and dict."""
        if filename is None:
            filename = cls.CSV_FILE
        cls.professors_list.clear()
        cls.professors_dict.clear()
        if not os.path.exists(filename):
            open(filename, 'w').close()
            return
        with open(filename, 'r', newline='') as file:
            reader = csv.reader(file)
            for row in reader:
                if not row:
                    continue
                # Expected format: ProfessorID, Name, Rank, CourseID
                if len(row) >= 4:
                    pid = row[0]
                    name = row[1]
                    rank = row[2]
                    course_id = row[3]
                else:
                    continue
                professor = Professor(pid, name, rank, course_id)
                cls.professors_list.append(professor)
                cls.professors_dict[pid] = professor

    @classmethod
    def save_to_csv(cls, filename=None):
        """Save all professor records to CSV."""
        if filename is None:
            filename = cls.CSV_FILE
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            for prof in cls.professors_list:
                writer.writerow([prof.professor_id, prof.name, prof.rank, prof.course_id])

    @classmethod
    def add_new_professor(cls, professor_id, name, rank, course_id):
        """Add a new professor record to the system."""
        professor_id = professor_id.strip()
        if professor_id == "" or name.strip() == "":
            raise ValueError("Professor ID (email) and name cannot be empty.")
        if professor_id in cls.professors_dict:
            raise ValueError(f"Professor with ID {professor_id} already exists.")
        # If a course is specified, ensure it exists in Course list
        if course_id and course_id not in Course.courses_dict:
            raise ValueError(f"Course {course_id} does not exist. Add the course first.")
        professor = Professor(professor_id, name, rank, course_id)
        cls.professors_list.append(professor)
        cls.professors_dict[professor_id] = professor
        # Append to CSV
        with open(cls.CSV_FILE, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([professor_id, name, rank, course_id])
        return professor

    @classmethod
    def delete_professor(cls, professor_id):
        """Delete a professor by ID (email). Returns True if deleted, False if not found."""
        if professor_id in cls.professors_dict:
            cls.professors_list = [p for p in cls.professors_list if p.professor_id != professor_id]
            del cls.professors_dict[professor_id]
            cls.save_to_csv()
            return True
        else:
            return False

    @classmethod
    def modify_professor_details(cls, professor_id, name=None, rank=None, course_id=None):
        """Modify an existing professor's details. Only provided fields will be updated."""
        if professor_id not in cls.professors_dict:
            return False
        professor = cls.professors_dict[professor_id]
        if name is not None:
            professor.name = name
        if rank is not None:
            professor.rank = rank
        if course_id is not None:
            professor.course_id = course_id
        cls.save_to_csv()
        return True

    @classmethod
    def professors_details(cls):
        """Display details of all professors."""
        for prof in cls.professors_list:
            print(prof)

    def show_course_details_by_professor(self):
        """
        Display a detailed grade report for the course taught by this professor.
        Shows course info, enrolled students with their grades, and course statistics.
        """
        if not self.course_id or self.course_id not in Course.courses_dict:
            print(f"{self.name} is not assigned to any course or course not found.")
            return
        course = Course.courses_dict.get(self.course_id)
        print(f"Course {course.course_id}: {course.course_name} (Credits: {course.credits})")
        print(f"Description: {course.description}")
        students = Student.find_by_course(self.course_id)
        if not students:
            print("No students enrolled in this course.")
        else:
            print("Students enrolled:")
            for s in students:
                print(f" - {s.first_name} {s.last_name}: Grade {s.grade}, Marks {s.marks}")
            # Calculate and display statistics for this course
            avg, median = Student.get_grade_statistics_for_course(self.course_id)
            if avg is not None:
                print(f"Average marks: {avg:.2f}, Median marks: {median:.2f}")
