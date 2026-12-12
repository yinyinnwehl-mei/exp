import json

# 1. Load the knowledge database

with open("knowledge_database.json", "r", encoding="utf-8") as f:
    all_chunks = json.load(f)

print("Knowledge database loaded successfully!")
print("Total chunks:", len(all_chunks))
print("TEST: Python is running this file!")
# 2. Create a keyword search function

def search_knowledge(keyword):

    results = []

    for chunk in all_chunks:

        if keyword.lower() in chunk["text"].lower():

            results.append(chunk)

    return results
# 3. Ask the user for a keyword

keyword = input("What do you want to search for? ")

# 4. Search the knowledge database

results = search_knowledge(keyword)

# 5. Display the results

print("\nSearch results:", len(results))

for result in results[:5]:

    print("\nSubject:", result["subject"])
    print("Page:", result["page"])
    print("Text:", result["text"])