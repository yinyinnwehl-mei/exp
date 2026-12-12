
from sentence_transformers import SentenceTransformer

# 1. Load our multilingual model
model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

# 2. Prepare two example sentences
sentences = [
    "Plants need sunlight to grow.",
    "အပင်များ ကြီးထွားရန် နေရောင်ခြည် လိုအပ်သည်။"
]

# 3. Convert sentences into embeddings
embeddings = model.encode(sentences)

# 4. Display the results
print("Number of sentences:", len(sentences))
print("Embedding shape:", embeddings.shape)

print("\nTest completed successfully!")

