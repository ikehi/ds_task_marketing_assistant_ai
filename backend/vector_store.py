import faiss
import numpy as np
import pickle
import os
from typing import List, Dict, Any, Tuple
from config import Config
from embeddings import EmbeddingManager

class VectorStore:
    def __init__(self):
        self.index = None
        self.documents = []
        self.embedding_manager = EmbeddingManager()
        self.index_path = Config.FAISS_INDEX_PATH
        self.documents_path = f"{Config.FAISS_INDEX_PATH}_documents.pkl"
        self.load_or_create_index()
    
    def load_or_create_index(self):
        """Load existing FAISS index or create a new one"""
        try:
            if os.path.exists(self.index_path) and os.path.exists(self.documents_path):
                # Load existing index
                self.index = faiss.read_index(self.index_path)
                with open(self.documents_path, 'rb') as f:
                    self.documents = pickle.load(f)
                print(f"✅ Loaded existing FAISS index with {self.index.ntotal} documents")
            else:
                # Create new index
                dimension = self.embedding_manager.get_embedding_dimension()
                self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
                self.documents = []
                print(f"✅ Created new FAISS index with dimension {dimension}")
        except Exception as e:
            print(f"⚠️  Error loading index, creating new one: {str(e)}")
            # If loading fails, create new index
            dimension = self.embedding_manager.get_embedding_dimension()
            self.index = faiss.IndexFlatIP(dimension)
            self.documents = []
            # Remove corrupted files
            if os.path.exists(self.index_path):
                os.remove(self.index_path)
            if os.path.exists(self.documents_path):
                os.remove(self.documents_path)
    
    def save_index(self):
        """Save the FAISS index and documents to disk"""
        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        faiss.write_index(self.index, self.index_path)
        with open(self.documents_path, 'wb') as f:
            pickle.dump(self.documents, f)
    
    def add_documents(self, documents: List[Dict[str, Any]]):
        """
        Add documents to the vector store
        
        Args:
            documents: List of document dictionaries with 'text' and 'metadata' keys
        """
        try:
            if not documents:
                return
            
            # Extract texts for embedding
            texts = [doc['text'] for doc in documents]
            
            # Generate embeddings
            embeddings = self.embedding_manager.generate_embeddings(texts)
            
            # Add to FAISS index
            self.index.add(embeddings.astype('float32'))
            
            # Store documents
            self.documents.extend(documents)
            
            # Save to disk
            self.save_index()
            
            print(f"✅ Added {len(documents)} documents to vector store")
            
        except Exception as e:
            print(f"⚠️  Error adding documents: {str(e)}")
            raise
    
    def search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Search for similar documents
        
        Args:
            query: Search query
            top_k: Number of top results to return
            
        Returns:
            List of similar documents with scores
        """
        try:
            # Check if index is empty
            if self.index.ntotal == 0:
                return []
            
            # Generate query embedding
            query_embedding = self.embedding_manager.generate_query_embedding(query)
            
            # Search in FAISS index
            scores, indices = self.index.search(
                query_embedding.reshape(1, -1).astype('float32'), 
                min(top_k, self.index.ntotal)  # Don't search for more than available
            )
            
            # Get documents and rerank
            candidate_docs = []
            for idx in indices[0]:
                if idx < len(self.documents) and idx >= 0:  # Check for valid index
                    candidate_docs.append(self.documents[idx]['text'])
            
            # Rerank using Cohere
            if candidate_docs:
                reranked_results = self.embedding_manager.rerank_results(query, candidate_docs, top_k)
                
                # Map back to original documents
                results = []
                for result in reranked_results:
                    doc_idx = result['index']
                    if doc_idx < len(self.documents):
                        doc = self.documents[doc_idx].copy()
                        doc['relevance_score'] = result['relevance_score']
                        results.append(doc)
                
                return results
            else:
                return []
                
        except Exception as e:
            print(f"⚠️  Search error: {str(e)}")
            return []
    
    def get_all_documents(self) -> List[Dict[str, Any]]:
        """Get all documents in the vector store"""
        return self.documents.copy()
    
    def delete_document(self, document_id: str):
        """
        Delete a document from the vector store
        
        Args:
            document_id: ID of the document to delete
        """
        # Find document index
        doc_idx = None
        for i, doc in enumerate(self.documents):
            if doc.get('id') == document_id:
                doc_idx = i
                break
        
        if doc_idx is not None:
            # Remove from documents list
            self.documents.pop(doc_idx)
            
            # Rebuild index (FAISS doesn't support deletion)
            self.rebuild_index()
    
    def rebuild_index(self):
        """Rebuild the FAISS index from scratch"""
        if not self.documents:
            # Create empty index
            dimension = self.embedding_manager.get_embedding_dimension()
            self.index = faiss.IndexFlatIP(dimension)
            self.save_index()
            return
        
        # Generate embeddings for all documents
        texts = [doc['text'] for doc in self.documents]
        embeddings = self.embedding_manager.generate_embeddings(texts)
        
        # Create new index
        dimension = self.embedding_manager.get_embedding_dimension()
        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings.astype('float32'))
        
        # Save to disk
        self.save_index()
    
    def get_index_stats(self) -> Dict[str, Any]:
        """Get statistics about the vector store"""
        return {
            'total_documents': len(self.documents),
            'index_size': self.index.ntotal if self.index else 0,
            'embedding_dimension': self.embedding_manager.get_embedding_dimension()
        } 