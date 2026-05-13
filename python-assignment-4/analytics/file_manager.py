import os


class FileManager:
    def __init__(self, file_path):
        self.file_path = file_path

    def check_file(self):
        if os.path.exists(self.file_path):
            print(f"File found: {self.file_path}")
        else:
            raise FileNotFoundError(f"File not found: {self.file_path}")

    def create_output_folder(self):
        if not os.path.exists("output"):
            os.mkdir("output")
            print("Output folder created.")
        else:
            print("Output folder already exists.")