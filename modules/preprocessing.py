from document_loader import extract_text_from_pdf
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf_path = os.path.join(BASE_DIR, "data", "Vaishnavi_Parashar RESUME.pdf")
text = extract_text_from_pdf(pdf_path)
cleaned_text = text.lower()

# replace , and . with space
cleaned_text = cleaned_text.replace(",","").replace(".","")

tokens = word_tokenize(cleaned_text)

stop_words = set(stopwords.words("english"))
filtered_tokens = []
for word in tokens:
    if word not in stop_words:
        filtered_tokens.append(word)

lemmatizer = WordNetLemmatizer()
lemmatize_tokens=[]
for word in filtered_tokens:
    lemmatized_word = lemmatizer.lemmatize(word)
    lemmatize_tokens.append(lemmatized_word)
print("Final Tokens:")
print(lemmatize_tokens)