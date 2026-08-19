import os
from urllib.parse import urlparse
import nltk
import requests
from bs4 import BeautifulSoup as web
from sumy.nlp.tokenizers import Tokenizer
from sumy.parsers.plaintext import PlaintextParser
from sumy.summarizers.lsa import LsaSummarizer

# Ensure required NLTK dependencies are downloaded
for resource in ["tokenizers/punkt", "tokenizers/punkt_tab"]:
    try:
        nltk.data.find(resource)
    except LookupError:
        nltk.download(resource.split("/")[-1], quiet=True)

# 1. Fetch content from URL with robust handling
user_input = input("Enter a valid URL or search term: ").strip()

# Smart URL parsing
if not user_input.startswith(("http://", "https://")):
    if "." not in user_input:
        user_input = f"{user_input}.com"
    url = f"https://{user_input}"
else:
    url = user_input

print(f"Fetching content from: {url}...")

try:
    # Added timeout so the script doesn't freeze forever if a site is down
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # Crashes gracefully if 404 or 500 error
except requests.exceptions.RequestException as e:
    print(f"❌ Failed to retrieve the website: {e}")
    exit()

soup = web(response.text, "html.parser")

# 2. Extract and compile all paragraph text
all_paragraphs = [paragraph.text.strip() for paragraph in soup.find_all("p") if paragraph.text.strip()]
if not all_paragraphs:
    print("⚠️ No paragraph text found on this webpage.")
    exit()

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
