def find_longest_word():
    try:
        with open("input.txt", "r") as f:
            text = f.read()

        words = text.split()
        
        if not words:
            print("Файл порожній")
            return

        longest = ""
        for word in words:
            if len(word) > len(longest):
                longest = word
        
        print(f"Найдовше слово: {longest}")
        
    except FileNotFoundError:
        print("Error: Файл input.txt не знайдено")

if __name__ == "__main__":
    find_longest_word()
