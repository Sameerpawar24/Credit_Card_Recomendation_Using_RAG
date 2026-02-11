from src.vector_database.vector_db import RAGPipeline
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from src.ai_query.query import return_ans
app=FastAPI()
svc=RAGPipeline()

data="""Issuer: OneCard
Category: Entry-level
Best for: First-time users
Annual fee: Nil
Rewards: Value-based rewards
Lounge access: Limited
Forex markup: 3.5%
Eligibility: Easy approval
Summary: Metal starter card with simple rewards."""

# a=svc.index_pdf(data)
b=svc.get_vstore()
# print(b)


@app.get("/get")
def getv():
    return svc.get_vstore()

@app.post("/index")
def index_(doc:str):
    if not svc.index_pdf(doc):
        return JSONResponse(content="Not Indexed")
    return JSONResponse(content='indexed')


@app.get("/delete")
def delete_():
    
    return svc.delete()



@app.post('/context')
def get_context(query:str):
    context=return_ans(query=query)
    return context


@app.post("/query_filter")
def filter_query(query:str):
    return svc.filter(query)