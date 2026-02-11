from src.vector_database.vector_db import RAGPipeline
from rerankers import Reranker

svc=RAGPipeline()
vectore_store=svc.vectorstore
llm=svc.llm

def return_ans(query:str):
    retrievar=vectore_store.as_retriever(search_type="similarity",search_kwargs={"k":5})
    context=retrievar.invoke(query)
    # return "\n".join([f"\n{doc.page_content}" for doc in context])\
    res=[]
    for doc in context:
        res.append(doc.page_content)
    reranker = Reranker( model_name="cross-encoder/ms-marco-MiniLM-L-6-v2")         
    results = reranker.rank(query, res)


    return results.top_k(3)
