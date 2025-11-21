import os
import sys

def get_current_path():
    try:
        full_path = os.path.abspath(sys.argv[0])
        print(f"Шлях до файлу: {full_path}")
    except Exception:
        print("Error")

if __name__ == "__main__":
    get_current_path()
