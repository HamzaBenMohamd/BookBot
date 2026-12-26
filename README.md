# BookBot

BookBot is a lightweight command-line Python project that reads a text file and generates a quick statistical report, including total word count and alphabetical character frequency analysis.

## Features
- Reads any local `.txt` file via command-line arguments
- Counts total words in the document
- Calculates and sorts alphabetical character frequencies from most to least common
- Clean, formatted CLI output

## Requirements
- Python 3.x

## Usage
1. Clone the repository:
   ```bash
   git clone https://github.com/HamzaBenMohamd/BookBot.git
   cd BookBot
   ```
2. Run BookBot by passing the path to a text file:
   ```bash
   python3 main.py books/frankenstein.txt
   ```

## Example Output
```text
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
e: 44538
t: 29493
a: 25894
...
============= END ===============
```
