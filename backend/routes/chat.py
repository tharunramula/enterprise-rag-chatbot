from fastapi import APIRouter
from pydantic import BaseModel
import chromadb
import ollama
import traceback

router = APIRouter()

# Connect to ChromaDB
client = chromadb.PersistentClient(path="backend/chroma_db")
collection = client.get_collection("documents")


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(request: ChatRequest):

    print("\n==============================")
    print("QUESTION:", request.question)
    print("==============================")

    try:

        # Create embedding
        embedding = ollama.embeddings(
            model="nomic-embed-text",
            prompt=request.question
        )["embedding"]

        print("✓ Embedding created")

        # Search ChromaDB
        results = collection.query(
            query_embeddings=[embedding],
            n_results=3
        )

        print("✓ ChromaDB search completed")

        # Debug
        print(results)

        if (
            not results["documents"]
            or len(results["documents"][0]) == 0
        ):
            return {
                "answer": "No relevant information found in the uploaded documents.",
                "sources": []
            }

        documents = results["documents"][0]
        metadata = results["metadatas"][0]

        context = "\n\n".join(documents)

        prompt = f"""
You are an AI assistant.

Answer ONLY using the information provided in the context below.

If the answer is not found in the context, say:
"I couldn't find that information in the uploaded documents."

Context:

{context}

Question:

{request.question}

Answer:
"""

        print("✓ Sending prompt to Ollama")

        response = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        print("✓ Ollama responded")

        sources = []

        for item in metadata:
            if isinstance(item, dict) and "source" in item:
                if item["source"] not in sources:
                    sources.append(item["source"])

        return {
            "answer": response["message"]["content"],
            "sources": sources
        }

    except Exception as e:

        print("\n========== ERROR ==========")
        traceback.print_exc()
        print("===========================\n")

        return {
            "answer": str(e),
            "sources": []
        }