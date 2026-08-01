import chromadb
import ollama

# Connect to ChromaDB
client = chromadb.PersistentClient(path="backend/chroma_db")
collection = client.get_collection("documents")


def ask_question(question):

    embedding = ollama.embeddings(
        model="nomic-embed-text",
        prompt=question
    )["embedding"]

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    documents = results["documents"][0]
    metadata = results["metadatas"][0]

    context = "\n\n".join(documents)

    prompt = f"""
You are an AI assistant.

Answer ONLY using the information provided below.

If the answer is not present, reply:

"I couldn't find that information in the uploaded documents."

Context:

{context}

Question:

{question}

Answer:
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    sources = list(set(item["source"] for item in metadata))

    return {
        "answer": response["message"]["content"],
        "sources": sources
    }


if __name__ == "__main__":

    print("=" * 60)
    print("Enterprise RAG Chatbot")
    print("=" * 60)

    while True:

        question = input("\nAsk a question: ")

        if question.lower() == "exit":
            break

        result = ask_question(question)

        print("\nANSWER")
        print("=" * 60)
        print(result["answer"])

        print("\nSOURCES")
        print("=" * 60)

        for source in result["sources"]:
            print(source)