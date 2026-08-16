from document_loader import extract_text_from_pdf

import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf_path = os.path.join(BASE_DIR, "data", "Vaishnavi_Parashar RESUME.pdf")

text = extract_text_from_pdf(pdf_path)

chunk_size = 500

chunks = []
#Creates/BREAKS text into chunks
for i in range(0, len(text), chunk_size):
    chunk = text[i:i + chunk_size]
    chunks.append(chunk)

print("Number of chunks:", len(chunks))
#Reads/PRINTS each chunk
for i, chunk in enumerate(chunks):
    print("\n--- Chunk", i + 1, "---")
    print(chunk)
    