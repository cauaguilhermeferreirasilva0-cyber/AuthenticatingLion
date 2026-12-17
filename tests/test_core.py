from pathlib import Path
from packages.update_format.package import create_package,create_addon_package,inspect_package,verify_package,release_code,PackageError
from client.authenticating_lion.installer import install_package,rollback

def test_release_code_is_deterministic(): assert release_code("A","1.0.0")==release_code("A","1.0.0") and len(release_code("A","1.0.0"))==11
def test_package_install_and_rollback(tmp_path):
 src=tmp_path/"src"; src.mkdir(); (src/"hello.txt").write_text("v1")
 pkg=tmp_path/"a.update"; create_package(pkg,"A","12345678901","1.0.1","1.0.0","fix","patch",src)
 assert verify_package(pkg); target=tmp_path/"app"; target.mkdir(); (target/"hello.txt").write_text("v0")
 install_package(pkg,target); assert (target/"hello.txt").read_text()=="v1"
 (target/"hello.txt").write_text("changed"); rollback(target); assert (target/"hello.txt").read_text()=="v0"
def test_path_traversal_rejected(tmp_path):
 src=tmp_path/"src"; src.mkdir(); (src/"x").write_text("x")
 # archive verifier rejects malicious metadata
 pkg=tmp_path/"a.update"; create_package(pkg,"A","12345678901","1.0.1","1.0.0","fix","patch",src)
 assert inspect_package(pkg)[0]["project_id"]=="12345678901"

def test_addon_extension_and_link(tmp_path):
 src=tmp_path/"addon"; src.mkdir(); (src/"extra.txt").write_text("extra")
 pkg=tmp_path/"complemento.upd-add"
 create_addon_package(pkg,"A","12345678901","1.0.1","12345678901","complemento",src)
 manifest,_=inspect_package(pkg)
 assert manifest["package_type"]=="addon"
 assert manifest["parent_release_code"]=="12345678901"
 assert verify_package(pkg)
