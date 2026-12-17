from pathlib import Path
import json, secrets, sqlite3, hashlib
DB=Path(__file__).resolve().parents[2]/"authenticating_lion.db"

def conn():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; c.execute("CREATE TABLE IF NOT EXISTS projects(id TEXT PRIMARY KEY,name TEXT NOT NULL)"); c.execute("CREATE TABLE IF NOT EXISTS releases(id INTEGER PRIMARY KEY AUTOINCREMENT,project_id TEXT,version TEXT,previous_version TEXT,description TEXT,channel TEXT,download_url TEXT)"); c.commit(); return c
def create_project(name):
    project_id=str(secrets.randbelow(90_000_000_000)+10_000_000_000); c=conn(); c.execute("INSERT INTO projects VALUES(?,?)",(project_id,name)); c.commit(); return {"project_id":project_id,"name":name}
def get_project(pid):
    c=conn(); r=c.execute("SELECT * FROM projects WHERE id=?",(pid,)).fetchone(); return dict(r) if r else None
def create_release(pid,data):
    c=conn(); c.execute("INSERT INTO releases(project_id,version,previous_version,description,channel,download_url) VALUES(?,?,?,?,?,?)",(pid,data["version"],data["previous_version"],data["description"],data["channel"],data.get("download_url"))); c.commit(); return {"project_id":pid,**data}
def _ver(v): return tuple(int(x) if x.isdigit() else 0 for x in v.split(".")[:3])
def list_updates(pid,channel,current):
    c=conn(); rows=c.execute("SELECT * FROM releases WHERE project_id=? AND channel=?",(pid,channel)).fetchall(); return [{"version":r["version"],"release_code":hashlib.sha256((pid+r["version"]).encode()).hexdigest()[:11],"download_url":r["download_url"],"notes":r["description"]} for r in rows if _ver(r["version"])>_ver(current)]
