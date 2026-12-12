
import json
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Load our knowledge database
with open("knowledge_database.json", "r", encoding="utf-8") as f:
    all_chunks = json.load(f)

print("Total textbook chunks:", len(all_chunks))

# 2. Load our multilingual model
model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

# 3. Collect the text from every chunk
texts = [chunk["text"] for chunk in all_chunks]

# 4. Convert text into embeddings
embeddings = model.encode(
    texts,
    show_progress_bar=True
)

# 5. Save the embeddings
np.save("textbook_embeddings.npy", embeddings)

print("\nEmbedding shape:", embeddings.shape)
print("Embeddings saved successfully!")
