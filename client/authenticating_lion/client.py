from dataclasses import dataclass
from pathlib import Path
import json, urllib.request, urllib.error
from packages.update_format.package import verify_package

@dataclass
class UpdateInfo:
    version: str
    release_code: str
    download_url: str|None = None
    notes: str = ""

class LionClient:
    def __init__(self, project_id, current_version, base_url="http://127.0.0.1:8000", channel="stable", public_key=None):
        self.project_id=project_id; self.current_version=current_version; self.base_url=base_url.rstrip("/"); self.channel=channel; self.public_key=public_key
    def _get(self,path):
        req=urllib.request.Request(self.base_url+path,headers={"Accept":"application/json"})
        with urllib.request.urlopen(req,timeout=20) as r: return json.loads(r.read())
    def check_updates(self):
        data=self._get(f"/api/v1/projects/{self.project_id}/updates?version={self.current_version}&channel={self.channel}")
        return [UpdateInfo(**x) for x in data["updates"]]
    def get_latest_version(self):
        updates=self.check_updates(); return updates[0].version if updates else self.current_version
    def download_update(self, update: UpdateInfo, destination):
        if not update.download_url: raise ValueError("atualização sem URL")
        with urllib.request.urlopen(update.download_url,timeout=120) as r: Path(destination).write_bytes(r.read())
        return destination
    def verify_update(self, package): return verify_package(package,self.public_key)
    def install_update(self, package, target_dir, allow_scripts=False):
        from client.authenticating_lion.installer import install_package
        return install_package(package,target_dir,self.public_key,allow_scripts=allow_scripts)
    def rollback(self,target_dir):
        from client.authenticating_lion.installer import rollback
        return rollback(target_dir)
    def get_release_notes(self, update): return update.notes
