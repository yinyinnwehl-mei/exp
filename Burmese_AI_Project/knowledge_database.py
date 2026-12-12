
import os
import re
import json

# 1. Find the extracted textbook folder
folder_path = "extracted_text"

# 2. Get all text files
text_files = [
    file for file in os.listdir(folder_path)
    if file.lower().endswith(".txt")
]

print("Textbooks found:", len(text_files))


# 3. Create a function to identify textbook information
def get_metadata(filename):

    if "english" in filename.lower():
        subject = "English"
        language = "English"

    elif "mathematics" in filename.lower():
        subject = "Mathematics"
        language = "Burmese"

    elif "myanmar" in filename.lower():
        subject = "Myanmar"
        language = "Burmese"

    elif "science" in filename.lower():
        subject = "Science"
        language = "Burmese"

    elif "လူမှုရေး" in filename:
        subject = "Social Studies"
        language = "Burmese"

    else:
        subject = "Moral Education"
        language = "Burmese"

    return {
        "grade": 5,
        "subject": subject,
        "language": language
    }


# 4. Create a function to divide text into chunks
def create_chunks(text, chunk_size=500, overlap=50):

    chunks = []
    start = 0

    while start < len(text):

        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# 5. Read textbooks and create metadata
all_chunks = []

for file in text_files:

    file_path = os.path.join(folder_path, file)

    with open(file_path, "r", encoding="utf-8") as f:
        textbook_text = f.read()

    metadata = get_metadata(file)

    print("\nProcessing:", file)
    print("Subject:", metadata["subject"])
    print("Language:", metadata["language"])

    # Separate the textbook into pages
    pages = re.split(
        r"--- Page (\d+) ---",
        textbook_text
    )

    chunk_number = 0

    # Read each page
    for i in range(1, len(pages), 2):

        page_number = int(pages[i])
        page_text = pages[i + 1].strip()

        # Divide each page into chunks
        chunks = create_chunks(page_text)

        for chunk in chunks:

            if not chunk.strip():
                continue

            chunk_number += 1

            all_chunks.append({
                "textbook": file,
                "grade": metadata["grade"],
                "subject": metadata["subject"],
                "language": metadata["language"],
                "page": page_number,
                "chunk_number": chunk_number,
                "text": chunk
            })


# 6. Show the results
print("\n==========================")
print("Total chunks:", len(all_chunks))
print("==========================")

print("\nExample metadata:")
print(all_chunks[0])
print(all_chunks[0])
# 7. Save all chunks into a JSON file

output_file = "knowledge_database.json"

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(all_chunks, f, ensure_ascii=False, indent=4)

print("\nKnowledge database saved successfully!")