import chromadb
import ollama
import hashlib

class RAGService:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.get_or_create_collection(name="medical_docs")
    
    def add_document(self, text, metadata=None):
        doc_id = hashlib.md5(text.encode()).hexdigest()[:12]
        chunks = [text[i:i+500] for i in range(0, len(text), 450)]
        for i, chunk in enumerate(chunks):
            try:
                emb = ollama.embeddings(model="nomic-embed-text", prompt=chunk)
                self.collection.add(ids=[f"{doc_id}_{i}"], embeddings=[emb['embedding']], documents=[chunk], metadatas=[metadata or {}])
            except:
                pass
        return doc_id
    
    def query(self, question, n_results=3):
        try:
            emb = ollama.embeddings(model="nomic-embed-text", prompt=question)
            results = self.collection.query(query_embeddings=[emb['embedding']], n_results=n_results)
            return results['documents'][0] if results['documents'] else []
        except:
            return []
    
    def clear(self):
        try:
            self.client.delete_collection("medical_docs")
            self.collection = self.client.create_collection(name="medical_docs")
        except:
            pass
