import os
import nltk
import requests
from bs4 import BeautifulSoup as web
from sumy.nlp.tokenizers import Tokenizer
from sumy.parsers.plaintext import PlaintextParser
from sumy.summarizers.lsa import LsaSummarizer

# Ensure required NLTK dependency is downloaded
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt", quiet=True)

# 1. Fetch content from URL
a = input("Enter the search query or URL: ")
url = a if a.startswith(("http://", "https://")) else f"https://{a}.com"

response = requests.get(url)
soup = web(response.text, "html.parser")

# 2. Extract and compile all paragraph text
all_paragraphs = [paragraph.text for paragraph in soup.find_all("p")]
full_text = "\n".join(all_paragraphs)

# 3. Save full text to a file
os.makedirs("folder", exist_ok=True)
with open("folder/w.txt", "w", encoding="utf-8") as file:
    file.write(full_text)

# 4. Summarize the complete compiled text
parser = PlaintextParser.from_string(full_text, Tokenizer("english"))
summarizer = LsaSummarizer()

print("\n--- Summary ---")
for sentence in summarizer(parser.document, 5):
    print(sentence)
