class Student:
    # District code -> tuition per credit hour
    TUITION_RATES = {
        "I": 250.00,   # in district
        "O": 500.00,   # out of district
        "X": 800.00,   # international
        "G": 250.00,   # reciprocity (same as in district)
    }
    DEFAULT_RATE = 500.00  # any other code is treated as out of district

    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.enrolled_credits = enrolled_credits

    def tuition_owed(self):
        rate = self.TUITION_RATES.get(self.district_code, self.DEFAULT_RATE)
        return self.enrolled_credits * rate


if __name__ == "__main__":
    students = [
        Student("Richard", "Goodrich", "I", 12),
        Student("Wichard", "Woodwich", "O", 9),
        Student("Snitchard", "Badpoor", "X", 15),
        Student("Fletchard", "Goodarrow", "G", 6),
    ]
    for s in students:
        print(f"{s.first_name} {s.last_name} ({s.district_code}, "
              f"{s.enrolled_credits} credits): ${s.tuition_owed():,.2f}")
