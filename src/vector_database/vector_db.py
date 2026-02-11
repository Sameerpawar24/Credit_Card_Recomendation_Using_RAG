from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from typing import Optional, List, Dict
from langchain_core.documents import Document
from config import settings
from langchain_groq import ChatGroq
from pydantic import BaseModel
from langchain_community.document_loaders import TextLoader
from pydantic import BaseModel, Field
from typing import Literal
import json
from src.schema.structured_output_schema import CreditCardProfile,CreditCardSchema
from src.utils.metadata_normlize import normalize_metadata
from dotenv import load_dotenv


load_dotenv()

class RAGPipeline:
    def __init__(
        self,
        persist_dir: Optional[str] = None,
        chunk_size: Optional[int] = None,
        chunk_overlap: Optional[int] = None,
    ):
        self.persist_dir = persist_dir or settings.QUAD_DIR
        self.chunk_size = chunk_size or settings.VECTOR_CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or settings.VECTOR_CHUNK_OVERLAP

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0.2,
            
        )

        self.vectorstore = Chroma(
            collection_name="credit_card_docs",
            persist_directory=self.persist_dir,
            embedding_function=self.embeddings,
        )
        self.c=1

    # ---------------- INDEX PDF ----------------
    def index_pdf(self, data:str):

        structured_llm=self.llm.with_structured_output(CreditCardSchema)
        
        # docs = data.load()

        meta=structured_llm.invoke(data).model_dump()
        meta=normalize_metadata(meta)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
        )

        split_docs = splitter.split_text(data)

        documents = [
            Document(
        page_content=chunk,
        metadata={
            **meta,
            "chunk_id": self.c

        }
    )
    for chunk in split_docs
]
        
        ids = [f"{meta['card_id']}_{self.c}" for i in range(len(documents))]
        self.c=self.c+1
        self.vectorstore.add_documents(documents, ids=ids)
        self.vectorstore.persist()
        
        return len(documents)

    
    def get_vstore(self):
        return self.vectorstore.get()
    

    def delete(self):
        self.vectorstore.delete(ids="SBI_REWARDS_001_6")





    # # ---------------- QUERY ----------------
    # def query(
    #     self,
    #     query_text: str,
    #     k: int = 4,
    #     filters: Optional[Dict] = None,
    # ) -> str:
    #     search_kwargs = {"k": k}

    #     if filters:
    #         search_kwargs["filter"] = filters

    #     retriever = self.vectorstore.as_retriever(
    #         search_type="similarity",
    #         search_kwargs=search_kwargs,
    #     )

    #     docs: List[Document] = retriever.invoke(query_text)
    #     return "\n\n".join(d.page_content for d in docs)




