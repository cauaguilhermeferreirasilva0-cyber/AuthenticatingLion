from pathlib import Path
import shutil, tempfile, zipfile
from packages.update_format.package import verify_package, inspect_package, PackageError

def install_package(package,target_dir,public_key=None,allow_scripts=False):
    target=Path(target_dir); manifest,hashes=inspect_package(package)
    if not verify_package(package,public_key): raise PackageError("pacote inválido ou assinatura ausente")
    if manifest.get("scripts") and not allow_scripts: raise PackageError("scripts bloqueados por política")
    backup=target.with_name(target.name+".lion-backup")
    if target.exists():
        if backup.exists(): shutil.rmtree(backup)
        shutil.copytree(target,backup)
    target.mkdir(parents=True,exist_ok=True)
    try:
        with zipfile.ZipFile(package) as z:
            for rel in hashes:
                out=target/rel; out.parent.mkdir(parents=True,exist_ok=True); out.write_bytes(z.read("files/"+rel))
    except Exception:
        if backup.exists():
            if target.exists(): shutil.rmtree(target)
            shutil.copytree(backup,target)
        raise
    (target/".authenticating-lion-version").write_text(manifest["version"])
    return manifest

def rollback(target_dir):
    target=Path(target_dir); backup=target.with_name(target.name+".lion-backup")
    if not backup.exists(): raise FileNotFoundError("backup não encontrado")
    if target.exists(): shutil.rmtree(target)
    shutil.copytree(backup,target); return True
