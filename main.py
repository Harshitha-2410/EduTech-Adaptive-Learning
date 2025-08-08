from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import random
from transformers import pipeline

app=FastAPI()

df=pd.read_csv("edtech_adaptive_learning_dataset.csv")

class inp(BaseModel):
    user_id:int
    topic:str
    time_spent:int
    quiz_score:int
    preference:str
    feedback:str
    rating:int

class feedback(BaseModel):
    feedback:str

@app.get("/")
def root():
    return {"message":"Welcome"}

@app.post("/submit")
def form_sub(data:inp):
    global df
    inp=pd.DataFrame([data.dict()])
    df=pd.concat([df,inp],ignore_index=True)
    df.to_csv("edtech_adaptive_learning_dataset.csv",index=False)
    return {"message":"Stored Successfully"}

@app.get("/recommend/{userid}")
def recommendor(userid:int):
    user=df[df["user_id"]==userid]
    if user.empty:
        return {"message":"User not found"}
    vistied=user["topic"].unique().tolist()
    alltopics=df["topic"].unique().tolist()
    notvisited=list(set(alltopics)-set(vistied))
    rec=random.sample(notvisited,k=min(3,len(notvisited)))
    return {"Recommended":rec}

@app.post("/feedback")
def feedback_analysis(fb:feedback):
    ml=pipeline("sentiment-analysis")
    res=ml(fb.feedback)
    return {"Feedback":res[0]}