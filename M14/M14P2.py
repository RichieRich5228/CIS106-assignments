class Student:
    IN_DISTRICT_RATE = 250.00
    OUT_DISTRICT_RATE = 500.00

    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.enrolled_credits = enrolled_credits

    def tuition_owed(self):
        if self.district_code == "I":
            return self.enrolled_credits * self.IN_DISTRICT_RATE
        return self.enrolled_credits * self.OUT_DISTRICT_RATE  # anything other than I


if __name__ == "__main__":
    s1 = Student("Richard", "Goodrich", "I", 12)
    s2 = Student("Luna", "Richgood", "O", 9)
    for s in (s1, s2):
        print(f"{s.first_name} {s.last_name} ({s.district_code}, "
              f"{s.enrolled_credits} credits): ${s.tuition_owed():,.2f}")