class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class SleepAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        try:
            sleep_data = list(
                filter(
                    lambda student: student['sleep_hours'] != '',
                    self.students
                )
            )

            low_sleep_students = list(
                filter(
                    lambda student: float(student['sleep_hours']) < 6,
                    sleep_data
                )
            )

            high_sleep_students = list(
                filter(
                    lambda student: float(student['sleep_hours']) >= 6,
                    sleep_data
                )
            )

            low_sleep_gpas = list(
                map(lambda student: float(student['GPA']), low_sleep_students)
            )

            high_sleep_gpas = list(
                map(lambda student: float(student['GPA']), high_sleep_students)
            )

            low_avg = 0
            high_avg = 0

            if len(low_sleep_gpas) > 0:
                low_avg = sum(low_sleep_gpas) / len(low_sleep_gpas)

            if len(high_sleep_gpas) > 0:
                high_avg = sum(high_sleep_gpas) / len(high_sleep_gpas)

            self.result = {
                "total_students": len(self.students),
                "low_sleep": len(low_sleep_students),
                "high_sleep": len(high_sleep_students),
                "gpa_difference": round(high_avg - low_avg, 2)
            }

        except Exception as error:
            print(f"Analysis error: {error}")

    def print_results(self):
        print("=" * 40)
        print("SLEEP ANALYSIS REPORT")
        print("=" * 40)

        super().print_results()

        print("=" * 40)

    def __str__(self):
        return f"SleepAnalyser: Sleep Statistics, {len(self.students)} students"


class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        gpas = list(
            map(lambda student: float(student['GPA']), self.students)
        )

        high_performers = list(
            filter(lambda gpa: gpa > 3.5, gpas)
        )

        self.result = {
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": len(high_performers)
        }

    def print_results(self):
        print("=" * 40)
        print("GPA ANALYSIS REPORT")
        print("=" * 40)

        super().print_results()

        print("=" * 40)

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"