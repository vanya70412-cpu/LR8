import os
import time


# --- 1. Файли для завдань 780 (Унікальні слова) та 781 (Найдовше слово) ---
text_standard = """She sells sea shells on the sea shore;
The shells that she sells are sea shells I'm sure.
So if she sells sea shells on the sea shore,
I'm sure that the shells are sea shore shells."""

with open("input.txt", "w") as f:
    f.write(text_standard)

# Додаткові файли
with open("input_fruits.txt", "w") as f:
    f.write("apple banana apple orange")

with open("input_big.txt", "w") as f:
    f.write("big bigger biggest")

with open("input_python.txt", "w") as f:
    f.write("Python programming language")


# --- 2. Файли для завдання 719 (Пошук за шаблоном) ---
files_719 = [
    "1.txt",
    "ab.py",
    "100_data.csv",
    "xy.py",
    "test.txt",
    "2_file.txt",       
    "abc.py",            
    "1_report.docx",
    "ok.py",
    "no.py",
    "1.py"              
]

for filename in files_719:
    with open(filename, "w") as f:
        f.write("Dummy content")


# --- 3. Файли для завдання 750 (Сортування за часом) ---


with open("old_script.py", "w") as f:
    f.write("# old file")

time.sleep(1.1) 

with open("test1.py", "w") as f:
    f.write("# middle file")

time.sleep(1.1)

with open("requirements.txt", "w") as f:
    f.write("dependency")

time.sleep(1.1)

with open("data_2023.csv", "w") as f:
    f.write("data")

time.sleep(1.1)

with open("new_script.py", "w") as f:
    f.write("# newest file")

