class GradeCalculator:
    def calculate_total(self, marks):
        if not marks:
            return 0
        return sum(marks.values())

    def calculate_average(self, marks):
        if not marks:
            return 0
        return self.calculate_total(marks) / len(marks)

    def calculate_grade(self, average):
        if average >= 85:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "F"
