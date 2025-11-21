import glob
import os

def sort_files():
    try:
        pattern = input("Введіть шаблон файлів (наприклад *.py): ")
        
        files = glob.glob(pattern)
        files.sort(key=os.path.getmtime)
        
        print("Відсортовані файли:")
        print(files)
    except Exception:
        print("Error")

if __name__ == "__main__":
    sort_files()
