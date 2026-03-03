import csv
import os

DEFAULT_CSV_FILE = "cafe_data.csv"
DEFAULT_HEADER = ["Cafe Name", "Location", "Open", "Close", "Coffee", "Wifi", "Power"]


class CafeManager:

    def __init__(self, data_file=DEFAULT_CSV_FILE):
        self._data_file = data_file

    def get_cafes(self):
        try:
            with open(file=self._data_file, mode="r", encoding="utf-8", newline='') as f:
                reader = csv.reader(f)
                cafe_header = []
                cafe_list = []
                for row in reader:
                    if len(cafe_header) == 0:
                        cafe_header = row
                        print(cafe_header)
                    else:
                        cafe_list.append(row)
        except FileNotFoundError as ex:
            cafe_header = DEFAULT_HEADER
            cafe_list = []
            print(ex)
            print("Displaying the default header.")
        return cafe_header, cafe_list

    def add_cafe(self, new_entry):
        if not os.path.isfile(self._data_file):
            with open(file=self._data_file, mode="w", encoding="utf-8", newline='') as f:
                header = ','.join(DEFAULT_HEADER)
                f.write(header)
        new_row = ','.join(new_entry)
        with open(file=self._data_file, mode="a", encoding="utf-8", newline='') as f:
            f.write('\n' + new_row)
