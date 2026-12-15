
import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Load the knowledge database
with open("knowledge_database.json", "r", encoding="utf-8") as f:
    all_chunks = json.load(f)

# 2. Load the saved embeddings
embeddings = np.load("textbook_embeddings.npy")

# 3. Load our multilingual model
model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

# 4. Create a search function
def semantic_search(question):

    # Convert the question into an embedding
    question_embedding = model.encode([question])

    # Compare the question with textbook chunks
    similarities = cosine_similarity(
        question_embedding,
        embeddings
    )[0]

    # Find the 5 most similar chunks
    best_indices = np.argsort(similarities)[::-1][:2]

    # Return the search results
    results = []

    for index in best_indices:
        chunk = all_chunks[index]

        results.append({
            "subject": chunk["subject"],
            "page": chunk["page"],
            "text": chunk["text"],
            "similarity": float(similarities[index])
        })

    return results

# Run this part only when we execute this file directly
if __name__ == "__main__":

    # 5. Ask the user a question
    question = input("Ask a question: ")

    # 6. Search the textbooks
    results = semantic_search(question)

    # 7. Display the results
    for result in results:
        print("\n-------------------------")
        print("Subject:", result["subject"])
        print("Page:", result["page"])
        print("Similarity:", round(result["similarity"], 3))
        print("Text:", result["text"])