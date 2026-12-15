# 1. Import our semantic search function
from semantic_search import semantic_search

# 2. Import Ollama
import ollama

# 3. Create a function to generate an answer
# 3. Detect the student's question language
def detect_language(question):

    for character in question:

        if "\u1000" <= character <= "\u109F":
            return "Burmese"

    return "English"

def generate_answer(question, textbook_context):

    # Detect the question language
    answer_language = detect_language(question)

    print("Detected language:", answer_language)

    response = ollama.chat(
        model="hf.co/aisingapore/Nemotron-SEA-LION-v5-E4B-GGUF:Q4_K_M",
        messages=[
            {
                "role": "system",
                "content": f"""
You are a helpful Grade 5 textbook assistant.

ANSWER STYLE:
1. Use very simple Burmese suitable for Grade 5 children.
2. Use short and clear sentences.
3. Avoid difficult words and complicated grammar.
4. Do not repeat the same information.
5. Use numbered points when listing several facts.
6. Keep the answer short and easy to understand.

ACCURACY RULES:
1. Use only the provided textbook information.
2. Read all the provided passages before answering.
3. Include all important information relevant to the question.
4. Do not ignore important facts found in different passages.
5. Do not invent information.
6. If the textbook information is unclear or insufficient, explain that honestly.

Keep your answer clear and suitable for Grade 5 students.
                """
            },
            {
                "role": "user",
                "content": f"""
Student's question:
{question}

Textbook information:
{textbook_context}

Please answer the student's question using the textbook information.
                """
            }
        ]
    )

    return response["message"]["content"]

# 4. Ask the student a question
question = input("Ask your textbook question: ")

# 5. Find relevant textbook information
results = semantic_search(question)

# 6. Prepare the textbook information
textbook_context = ""

for result in results:
    textbook_context += (
        f"Subject: {result['subject']}\n"
        f"Page: {result['page']}\n"
        f"Text: {result['text']}\n\n"
    )

print("\n========== DEBUG: TEXTBOOK CONTEXT ==========")
print(textbook_context)

# 7. Generate an answer using Qwen
print("\nDEBUG: Starting answer generation...")

answer = generate_answer(question, textbook_context)

print("DEBUG: Answer generation finished!")

# 8. Display the answer
print("\n========== CHATBOT ANSWER ==========")
print(answer)

# 9. Display the textbook sources
print("\n========== TEXTBOOK SOURCES ==========")

for result in results:
    print(
        f"{result['subject']} - Page {result['page']}"
    )