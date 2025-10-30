import csv, os, time, statistics
from getpass import getpass
from login_user import LoginUser

STUDENTS_CSV   = "students.csv"     # Email,First,Last,Course_id,GradeLetter,Marks
COURSES_CSV    = "courses.csv"      # Course_id,Course_name,Description,Credits(optional)
PROFESSORS_CSV = "professors.csv"   # Professor_id,Professor_Name,Rank,Course_id

def load_students():
    rows = []
    if not os.path.exists(STUDENTS_CSV):
        open(STUDENTS_CSV, "w").close()
    with open(STUDENTS_CSV, newline="") as f:
        for r in csv.reader(f):
            if len(r) >= 6:
                email, first, last, cid, letter, marks = [x.strip() for x in r[:6]]
                try: marks = int(marks)
                except: marks = None
                rows.append({"email": email, "first": first, "last": last, "cid": cid, "letter": letter, "marks": marks})
    return rows

def save_students(students):
    with open(STUDENTS_CSV, "w", newline="") as f:
        w = csv.writer(f)
        for s in students:
            w.writerow([s["email"], s["first"], s["last"], s["cid"], s.get("letter",""), s["marks"] if s["marks"] is not None else ""])

def load_courses():
    d = {}
    if not os.path.exists(COURSES_CSV):
        open(COURSES_CSV, "w").close()
    with open(COURSES_CSV, newline="") as f:
        for r in csv.reader(f):
            if len(r) >= 2:
                cid, name = r[0].strip(), r[1].strip()
                d[cid] = {"id": cid, "name": name}
    return d

def load_professors():
    d = {}
    if not os.path.exists(PROFESSORS_CSV):
        open(PROFESSORS_CSV, "w").close()
    with open(PROFESSORS_CSV, newline="") as f:
        for r in csv.reader(f):
            if len(r) >= 1:
                pid = r[0].strip()
                name = r[1].strip() if len(r) > 1 else pid
                rank = r[2].strip() if len(r) > 2 else ""
                cid  = r[3].strip() if len(r) > 3 else ""
                d[pid] = {"id": pid, "name": name, "rank": rank, "cid": cid}
    return d

def find_student(students, email):
    for s in students:
        if s["email"] == email:
            return s
    return None

def professor_menu(user, students, courses, profs):
    prof = profs.get(user)
    prof_name = prof["name"] if prof else user
    # all courses this prof teaches (by matching professor_id in professors.csv)
    taught = set([p["cid"] for p in profs.values() if p["id"] == user and p["cid"]])
    print(f"\nWelcome Professor {prof_name}! Your course(s): {', '.join(sorted(taught)) if taught else '(none)'}")

    while True:
        print("\nProfessor Menu")
        print("1) Add Student")
        print("2) Modify Student")
        print("3) Delete Student")
        print("4) Display All Students (your courses)")
        print("5) Search Student (name/email)")
        print("6) Sort Students by Name")
        print("7) Sort Students by Marks")
        print("8) Course Stats (avg/median)")
        print("9) Logout")
        choice = input("Choose: ").strip()

        if choice == "1":
            email = input("Student email (unique): ").strip()
            if not email or find_student(students, email):
                print("Email empty or already exists."); continue
            first = input("First name: ").strip()
            last  = input("Last name: ").strip()
            if not taught:
                print("You have no assigned course in professors.csv"); continue
            if len(taught) == 1:
                cid = next(iter(taught))
                print(f"Assigning course: {cid}")
            else:
                cid = input(f"Course id {sorted(taught)}: ").strip()
                if cid not in taught:
                    print("Invalid course id."); continue
            marks_s = input("Marks (0-100): ").strip()
            try: marks = int(marks_s)
            except: print("Bad marks."); continue
            letter = letter_from_marks(marks)
            students.append({"email": email, "first": first, "last": last, "cid": cid, "letter": letter, "marks": marks})
            save_students(students)
            print("Student added.")

        elif choice == "2":
            email = input("Student email to modify: ").strip()
            s = find_student(students, email)
            if not s: print("Not found."); continue
            if taught and s["cid"] not in taught: print("Not your course."); continue
            nf = input(f"New first (enter to keep '{s['first']}'): ").strip()
            nl = input(f"New last  (enter to keep '{s['last']}'): ").strip()
            nc = input(f"New course (enter to keep '{s['cid']}'): ").strip()
            nm = input(f"New marks  (enter to keep '{s['marks']}'): ").strip()
            if nf: s["first"] = nf
            if nl: s["last"]  = nl
            if nc:
                if taught and nc not in taught: print("Not your course; course unchanged.")
                else: s["cid"] = nc
            if nm:
                try:
                    s["marks"] = int(nm); s["letter"] = letter_from_marks(s["marks"])
                except: print("Bad marks; unchanged.")
            save_students(students); print("Updated.")

        elif choice == "3":
            email = input("Student email to delete: ").strip()
            s = find_student(students, email)
            if not s: print("Not found."); continue
            if taught and s["cid"] not in taught: print("Not your course."); continue
            students.remove(s); save_students(students); print("Deleted.")

        elif choice == "4":
            mine = [s for s in students if (not taught) or s["cid"] in taught]
            if not mine: print("No students."); continue
            print("\nEmail\tFirst Last\tCourse\tMarks\tGrade")
            for s in mine:
                cname = courses.get(s["cid"], {}).get("name", s["cid"])
                print(f"{s['email']}\t{s['first']} {s['last']}\t{cname}\t{s['marks']}\t{s['letter']}")

        elif choice == "5":
            q = input("Search term: ").strip().lower()
            t0 = time.perf_counter()
            res = [s for s in students if ((not taught) or s["cid"] in taught) and (q in s["email"].lower() or q in s["first"].lower() or q in s["last"].lower())]
            dt = (time.perf_counter()-t0)*1000
            if not res: print("No match.")
            else:
                for s in res:
                    print(f"{s['email']}  {s['first']} {s['last']}  {s['cid']}  {s['marks']}  {s['letter']}")
            print(f"Search took {dt:.3f} ms.")

        elif choice == "6":
            mine = [s for s in students if (not taught) or s["cid"] in taught]
            mine.sort(key=lambda s: (s["last"].lower(), s["first"].lower()))
            for s in mine:
                print(f"{s['last']}, {s['first']}  {s['email']}  {s['cid']}  {s['marks']}  {s['letter']}")

        elif choice == "7":
            mine = [s for s in students if (not taught) or s["cid"] in taught]
            mine.sort(key=lambda s: (s["marks"] if s["marks"] is not None else -1))
            for s in mine:
                print(f"{s['marks']:>3}  {s['email']}  {s['first']} {s['last']}  {s['cid']}  {s['letter']}")

        elif choice == "8":
            if not taught: print("No assigned courses."); continue
            for cid in sorted(taught):
                marks = [s["marks"] for s in students if s["cid"] == cid and s["marks"] is not None]
                if not marks: 
                    print(f"{cid}: no data"); 
                else:
                    avg = sum(marks)/len(marks)
                    med = statistics.median(marks)
                    print(f"{cid}: avg={avg:.2f}  median={med:.2f}")

        elif choice == "9":
            break

        else:
            print("Choose 1-9.")

def letter_from_marks(m):
    # default A/B/C/D/F scale per lab
    if   m >= 90: return "A"
    elif m >= 80: return "B"
    elif m >= 70: return "C"
    elif m >= 60: return "D"
    else:         return "F"

def student_menu(user, students, courses):
    me = next((s for s in students if s["email"] == user), None)
    if not me:
        print("No student record found.")
        return
    while True:
        print("\nStudent Menu")
        print("1) Check My Grade")
        print("2) Logout")
        c = input("Choose: ").strip()
        if c == "1":
            cname = courses.get(me["cid"], {}).get("name", me["cid"])
            print(f"{cname} ({me['cid']}): marks={me['marks']}  grade={me['letter']}")
        elif c == "2":
            break
        else:
            print("Choose 1 or 2.")

def main():
    LoginUser.load()
    print("=== CheckMyGrade ===")
    # quick login prompt
    for _ in range(5):
        user = input("Email (or 'exit'): ").strip()
        if user.lower() == "exit": return
        pw = getpass("Password: ")
        role = LoginUser.login_user(user, pw)
        if role:
            print(f"Logged in as {role}.")
            courses = load_courses()
            profs   = load_professors()
            students= load_students()
            if role == "professor":
                professor_menu(user, students, courses, profs)
            else:
                student_menu(user, students, courses)
            return
        else:
            print("Bad credentials.")
    print("Too many attempts.")

if __name__ == "__main__":
    main()
