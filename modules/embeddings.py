from sentence_transformers import SentenceTransformer
from chunking import chunks
# Load the pre-trained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")
# Convert all text chunks into numerical embeddings
embeddings = model.encode(chunks)
# Display the embeddings
print("Number of chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("First chunk:", chunks[0])
print("First embedding:", embeddings[0])
