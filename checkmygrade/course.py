import csv
import os

class Course:
    CSV_FILE = "courses.csv"
    courses_list = []
    courses_dict = {}

    def __init__(self, course_id, course_name, description="", credits=0):
        self.course_id = course_id
        self.course_name = course_name
        self.description = description
        try:
            self.credits = int(credits)
        except:
            self.credits = 0

    def __repr__(self):
        return f"Course({self.course_id}, {self.course_name}, credits={self.credits})"

    def __str__(self):
        return f"{self.course_id}: {self.course_name} (Credits: {self.credits}) - {self.description}"

    @classmethod
    def load_from_csv(cls, filename=None):
        """Load all courses from the CSV file into list and dict."""
        if filename is None:
            filename = cls.CSV_FILE
        cls.courses_list.clear()
        cls.courses_dict.clear()
        if not os.path.exists(filename):
            open(filename, 'w').close()
            return
        with open(filename, 'r', newline='') as file:
            reader = csv.reader(file)
            for row in reader:
                if not row:
                    continue
                # Expected format: CourseID, CourseName, Description, Credits (credits may be optional)
                if len(row) == 3:
                    cid, name, desc = row
                    credits = 0
                else:
                    cid, name, desc, credits = row
                course = Course(cid, name, desc, credits)
                cls.courses_list.append(course)
                cls.courses_dict[cid] = course

    @classmethod
    def save_to_csv(cls, filename=None):
        """Save all courses to the CSV file."""
        if filename is None:
            filename = cls.CSV_FILE
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            for course in cls.courses_list:
                writer.writerow([course.course_id, course.course_name, course.description, course.credits])

    @classmethod
    def add_new_course(cls, course_id, course_name, description="", credits=0):
        """Add a new course record. Returns the Course object, or raises ValueError if duplicate or invalid."""
        course_id = course_id.strip()
        if course_id == "" or course_name.strip() == "":
            raise ValueError("Course ID and name cannot be empty.")
        if course_id in cls.courses_dict:
            raise ValueError(f"Course with ID {course_id} already exists.")
        course = Course(course_id, course_name, description, credits)
        cls.courses_list.append(course)
        cls.courses_dict[course_id] = course
        # Append to CSV file
        with open(cls.CSV_FILE, 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([course_id, course_name, description, credits])
        return course

    @classmethod
    def delete_course(cls, course_id):
        """Delete a course by ID. Returns True if deleted, False if not found."""
        if course_id in cls.courses_dict:
            cls.courses_list = [c for c in cls.courses_list if c.course_id != course_id]
            del cls.courses_dict[course_id]
            cls.save_to_csv()
            return True
        else:
            return False

    @classmethod
    def update_course(cls, course_id, course_name=None, description=None, credits=None):
        """Update an existing course's details. Returns True if updated, False if not found."""
        if course_id not in cls.courses_dict:
            return False
        course = cls.courses_dict[course_id]
        if course_name is not None:
            course.course_name = course_name
        if description is not None:
            course.description = description
        if credits is not None:
            try:
                course.credits = int(credits)
            except:
                pass
        cls.save_to_csv()
        return True

    @classmethod
    def display_courses(cls):
        """Print all courses in the system."""
        for course in cls.courses_list:
            print(course)
