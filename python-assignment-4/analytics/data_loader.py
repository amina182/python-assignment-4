import csv


class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.students = []

    def load(self):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                self.students = list(reader)

            print(f"Loaded {len(self.students)} students.")

        except FileNotFoundError:
            print("CSV file not found.")

        except Exception as error:
            print(f"Error while loading CSV: {error}")

    def preview(self, rows=5):
        print("\nPreview data:")

        for student in self.students[:rows]:
            print(student)