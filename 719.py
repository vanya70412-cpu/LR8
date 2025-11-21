import glob

def find_files():
    try:
        print("Шукаємо файли за шаблоном 1*.*:")
        files_1 = glob.glob("1*.*")
        print(files_1)
        
        print("Шукаємо файли за шаблоном ??.py:")
        files_2 = glob.glob("??.py")
        print(files_2)
    except Exception:
        print("Error")

if __name__ == "__main__":
    find_files()
