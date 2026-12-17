from __future__ import annotations
import base64, hashlib, json, os, tempfile, zipfile
from pathlib import Path
from typing import Iterable

try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
except ImportError:
    Ed25519PrivateKey = Ed25519PublicKey = None

class PackageError(ValueError): pass

MAIN_EXTENSIONS = {".upd", ".update"}
ADDON_EXTENSION = ".upd-add"

def _canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()

def _safe(name: str):
    p=Path(name)
    if p.is_absolute() or ".." in p.parts or "\\" in name or name.startswith("/"):
        raise PackageError(f"caminho inseguro: {name}")

def _manifest(project_name, project_id, version, previous_version, description, update_type, files, minimum_version=None, channel="stable", package_type="update", parent_release_code=None):
    return {"project_name":project_name,"project_id":project_id,"release_code":release_code(project_name,version),"version":version,"previous_version":previous_version,"update_type":update_type,"package_type":package_type,"parent_release_code":parent_release_code,"description":description,"minimum_version":minimum_version or previous_version,"channel":channel,"files":files,"scripts":[],"format_version":1}

def release_code(project_name: str, version: str) -> str:
    raw=hashlib.sha256(f"{project_name.strip()}\0{version.strip()}".encode()).hexdigest()
    return str(int(raw[:18],16) % 100_000_000_000).zfill(11)

def create_package(output, project_name, project_id, version, previous_version, description, update_type, source_dir, signing_key=None, channel="stable", package_type="update", parent_release_code=None):
    source=Path(source_dir); output=Path(output)
    if output.suffix.lower() not in MAIN_EXTENSIONS | {ADDON_EXTENSION}: raise PackageError("extensão deve ser .upd, .update ou .upd-add")
    if package_type not in {"update", "addon"}: raise PackageError("package_type deve ser update ou addon")
    if package_type == "addon" and output.suffix.lower() != ADDON_EXTENSION: raise PackageError("pacote addon deve usar .upd-add")
    if package_type == "update" and output.suffix.lower() == ADDON_EXTENSION: raise PackageError("pacote principal não pode usar .upd-add")
    if len(str(project_id)) != 11 or not str(project_id).isdigit(): raise PackageError("Project ID deve ter 11 dígitos")
    entries=[]; hashes={}
    for path in sorted(p for p in source.rglob("*") if p.is_file()):
        rel=path.relative_to(source).as_posix(); _safe(rel)
        data=path.read_bytes(); hashes[rel]=hashlib.sha256(data).hexdigest(); entries.append(rel)
    manifest=_manifest(project_name,str(project_id),version,previous_version,description,update_type,entries,channel=channel,package_type=package_type,parent_release_code=parent_release_code)
    payload=_canonical({"manifest":manifest,"hashes":hashes})
    signature=b""
    if signing_key:
        if Ed25519PrivateKey is None: raise PackageError("cryptography não instalada")
        signature=signing_key.sign(payload)
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,"w",zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json",json.dumps(manifest,indent=2,ensure_ascii=False))
        z.writestr("hashes.json",json.dumps(hashes,indent=2))
        z.writestr("signature.ed25519",base64.b64encode(signature))
        for rel in entries: z.write(source/rel,"files/"+rel)
    return manifest

def create_addon_package(output, project_name, project_id, version, parent_release_code, description, source_dir, signing_key=None, channel="stable"):
    return create_package(output, project_name, project_id, version, version, description, "addon", source_dir, signing_key, channel=channel, package_type="addon", parent_release_code=parent_release_code)

def inspect_package(package):
    with zipfile.ZipFile(package) as z:
        try: manifest=json.loads(z.read("manifest.json")); hashes=json.loads(z.read("hashes.json"))
        except KeyError as e: raise PackageError(f"metadado ausente: {e}")
        return manifest,hashes

def verify_package(package, public_key=None):
    manifest,hashes=inspect_package(package)
    with zipfile.ZipFile(package) as z:
        payload=_canonical({"manifest":manifest,"hashes":hashes})
        sig=base64.b64decode(z.read("signature.ed25519"))
        if public_key:
            if not sig: return False
            try: public_key.verify(sig,payload)
            except Exception: return False
        for rel,expected in hashes.items():
            _safe(rel); actual=hashlib.sha256(z.read("files/"+rel)).hexdigest()
            if actual != expected: return False
        return True
