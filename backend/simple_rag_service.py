class RAGService:
    def __init__(self):
        self.documents = []
        self.doc_counter = 0
    def add_document(self, text, metadata=None):
        doc_id = f'doc_{self.doc_counter}'
        self.documents.append({'id': doc_id, 'text': text, 'metadata': metadata or {}})
        self.doc_counter += 1
        return doc_id
    def query(self, query_text, n_results=3):
        if not self.documents:
            return []
        chunks = []
        for doc in self.documents:
            text = doc['text']
            sentences = text.split('\n')
            chunks.extend([s.strip() for s in sentences if s.strip()])
        return chunks[:n_results] if chunks else ['No relevant information found.']
    def clear(self):
        self.documents = []
        self.doc_counter = 0
