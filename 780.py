def count_unique_words():
    try:
        with open("input.txt", "r") as f:
            text = f.read()
            
        words = text.split()
        unique_words = set(words)
        
        print(f"Кількість унікальних слів: {len(unique_words)}")
        
    except FileNotFoundError:
        print("Error: Файл input.txt не знайдено")

if __name__ == "__main__":
    count_unique_words()
