import csv, os

class LoginUser:
    CSV_FILE = "login.csv"
    # username (email) -> (encrypted_password, role)
    login = {}

    @staticmethod
    def encrypt(pw: str) -> str:
        out = []
        for i, ch in enumerate(pw):
            base = 32
            out.append(chr(base + ((ord(ch) - base + (i + 1)) % 95)))
        return "".join(out)

    @staticmethod
    def decrypt(enc: str) -> str:
        out = []
        for i, ch in enumerate(enc):
            base = 32
            out.append(chr(base + ((ord(ch) - base - (i + 1)) % 95)))
        return "".join(out)

    @classmethod
    def load(cls):
        cls.login.clear()
        if not os.path.exists(cls.CSV_FILE):
            open(cls.CSV_FILE, "w").close()
            return
        with open(cls.CSV_FILE, newline="") as f:
            for row in csv.reader(f):
                if len(row) >= 3:
                    user, enc, role = row[0].strip(), row[1], row[2].strip().lower()
                    if user:
                        cls.login[user] = (enc, role)

    @classmethod
    def register(cls, user: str, pw: str, role: str):
        user, role = user.strip(), role.strip().lower()
        if not user or not pw or role not in ("student", "professor"):
            raise ValueError("Bad credentials/role")
        if user in cls.login:
            raise ValueError("User exists")
        enc = cls.encrypt(pw)
        cls.login[user] = (enc, role)
        with open(cls.CSV_FILE, "a", newline="") as f:
            csv.writer(f).writerow([user, enc, role])

    @classmethod
    def login_user(cls, user: str, pw: str):
        rec = cls.login.get(user)
        if not rec:
            return None
        enc, role = rec
        return role if cls.decrypt(enc) == pw else None
