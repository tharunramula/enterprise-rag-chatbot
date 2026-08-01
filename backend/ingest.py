from pypdf import PdfReader
import os
import chromadb
import ollama

# ChromaDB client
client = chromadb.PersistentClient(path="backend/chroma_db")

collection = client.get_or_create_collection(
    name="documents"
)


def read_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def chunk_text(text, chunk_size=700, overlap=150):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


def ingest_documents():

    folder = "backend/data"

    # Clear existing collection so re-indexing doesn't create duplicates
    try:
        client.delete_collection("documents")
    except Exception:
        pass

    global collection
    collection = client.get_or_create_collection(
        name="documents"
    )

    doc_id = 0

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            pdf_path = os.path.join(folder, file)

            print("=" * 60)
            print(file)
            print("=" * 60)

            text = read_pdf(pdf_path)

            chunks = chunk_text(text)

            print(f"Total Chunks: {len(chunks)}")

            for chunk in chunks:

                embedding = ollama.embeddings(
                    model="nomic-embed-text",
                    prompt=chunk
                )["embedding"]

                collection.add(
                    ids=[str(doc_id)],
                    embeddings=[embedding],
                    documents=[chunk],
                    metadatas=[{"source": file}]
                )

                doc_id += 1

    print("\nDone!")


if __name__ == "__main__":
    ingest_documents()