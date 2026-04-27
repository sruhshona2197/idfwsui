class FileManager:
    def __init__(self, filename, is_open=False):
        self.filename = filename
        self.is_open = is_open

    def open_file(self):
        if self.is_open:
            print("Allaqachon ochiq")
        else:
            self.is_open = True
            print(f"{self.filename} ochildi")

    def close_file(self):
        if self.is_open:
            self.is_open = False
            print(f"{self.filename} yopildi")
        else:
            print("Fayl allaqachon yopiq")
