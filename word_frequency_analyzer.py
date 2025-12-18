import string
import time
file_path = "/home/kernelghost/Downloads/projects/New_beginning/test.txt"
STOP_WORDS = {"the", "and", "is", "in", "to", "of", "a", "for", "on", "with", "as", "by", "at", "it", "this", "that", "from", "or", "an", "be", "are", "was", "were"}
try:
    with open(file_path, 'r') as file_handler:
        print("\nOpening file...")
        time.sleep(1)
        print("File opened successfully")
        print("\nCleaning and processing file data...")
        time.sleep(1)
        file_data = {}
        new_file_data = {}
        for line in file_handler:
            words = line.split()
            for word in words:
                word = word.strip(string.punctuation).lower()
                if word in STOP_WORDS or not word:
                    continue
                file_data[word] = file_data.get(word, 0) + 1
        time.sleep(1)
        print("File data processed successfully")
        print("\nFinding the most frequent used words...")
        if file_data:
            for i in range(min(5, len(file_data))):
                maximum = max(file_data.values())
                for key, value in file_data.items():
                    if value == maximum:
                        max_key = key
                        break
                new_file_data[max_key] = maximum
                del file_data[max_key]
            time.sleep(1)
            print("Most frequent used words found successfully")
        else:
            print("The file is empty or contains no valid words.")
        print("\nDisplaying results...")
        time.sleep(1)
        for j in new_file_data.items():
            print(f"word: {j[0]} - count: {j[1]}")
        print("Process completed successfully")
except FileNotFoundError:
    print("File not found. Check file path and try again")

