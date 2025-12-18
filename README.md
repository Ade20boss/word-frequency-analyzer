# Word Frequency Analyzer

A Python-based text analysis tool that parses documents to identify key themes by calculating word frequency. It features an integrated "Stop Word" filter to ignore common, non-descriptive language (like "the", "and", "is"), ensuring that the results reflect the actual content of the file.

## 🚀 Features

* **Intelligent Filtering:** Automatically removes punctuation (`Hello!` -> `hello`) and case-sensitivity issues.
* **Stop Word Exclusion:** Ignores a predefined set of 23 common English words to improve analysis relevance.
* **Manual Ranking Algorithm:** Implements a custom sorting logic to identify the Top 5 occurring words without relying on external libraries like `collections`.
* **Robust Input Handling:** Gracefully manages missing files, permission errors, and encoding issues.

## 🛠️ Installation

No external libraries are required. Runs on standard Python 3.

```bash
git clone https://github.com/Ade20boss/word-frequency-analyzer.git
cd word-frequency-analyzer

```

## 📖 Usage

1. Run the script:
```bash
python word_frequency_analyzer.py

```


2. Enter the absolute or relative path to your text file when prompted.

### Example Output

**Input File (`speech.txt`):**

> "I have a dream that one day this nation will rise up. I have a dream that my four little children will one day live in a nation where they will not be judged by the color of their skin but by the content of their character."

**Console Output:**

```text
Opening file...
File opened successfully

Cleaning and processing file data...
File data processed successfully

Finding the most frequent used words...
Most frequent used words found successfully

Displaying results...
Word: 'dream' - Count: 2
Word: 'nation' - Count: 2
Word: 'will' - Count: 3
Word: 'day' - Count: 2
Word: 'character' - Count: 1

```

*(Note: Common words like "I", "have", "a", "that" are filtered out)*

## 🧠 How It Works

1. **Tokenization:** The script reads the file line-by-line and splits lines into individual words.
2. **Sanitization:** It strips punctuation and converts all text to lowercase.
3. **Filtration:** It checks every word against a `STOP_WORDS` set. If matched, the word is discarded.
4. **Aggregation:** It builds a dictionary of `{word: count}`.
5. **Ranking:** It performs a "find-max-and-remove" loop 5 times to extract the top keywords.

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

### 3. Repository Details

* **Repository Name:** `word-frequency-analyzer`
* **Description:** A Python tool that parses text files to identify top keywords, featuring punctuation cleaning and stop-word filtering.
