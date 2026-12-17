from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from server.services import db

app=FastAPI(title="Authenticating Lion Server",version="0.1.0")

class ProjectIn(BaseModel): name:str=Field(min_length=1,max_length=120)
class ReleaseIn(BaseModel): version:str; previous_version:str="0.0.0"; description:str=""; channel:str="stable"; download_url:Optional[str]=None

@app.get("/health")
def health(): return {"status":"ok","service":"authenticating-lion"}
@app.post("/api/v1/projects")
def create_project(item:ProjectIn): return db.create_project(item.name)
@app.get("/api/v1/projects/{project_id}")
def get_project(project_id:str):
    p=db.get_project(project_id)
    if not p: raise HTTPException(404,"projeto não encontrado")
    return p
@app.post("/api/v1/projects/{project_id}/releases")
def create_release(project_id:str,item:ReleaseIn):
    if not db.get_project(project_id): raise HTTPException(404,"projeto não encontrado")
    return db.create_release(project_id,item.model_dump())
@app.get("/api/v1/projects/{project_id}/updates")
def updates(project_id:str,version:str="0.0.0",channel:str="stable"):
    return {"updates":db.list_updates(project_id,channel,version)}
