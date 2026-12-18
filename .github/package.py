"""Build reproducible Material theme archives from tracked theme sources."""

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

manifest = json.loads(Path("theme.json").read_text(encoding="utf-8"))
version = manifest["version"]
if not re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version, re.ASCII):
    sys.exit("Expected a numeric major.minor.patch version")
if (manifest["id"], manifest["extends"], manifest["api"]) != ("material", "default", "^1.0"):
    sys.exit("Unexpected theme identity, parent or API")
if len(sys.argv) > 1 and sys.argv[1] != f"v{version}":
    sys.exit(f"Expected tag v{version}")

files = {"theme.json", "theme.css", "LICENSE", "README.md"}
tracked = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
files.update(name for name in tracked if name.startswith(
    ("pages/", "layouts/", "components/", "assets/")
))
if not {"pages/admin/Dashboard.vue", "layouts/AuthLayout.vue"} <= files:
    sys.exit("Missing Material views")

out = Path("dist")
out.mkdir(exist_ok=True)
archive = out / f"material-{version}.proxtheme"
with ZipFile(archive, "w") as package:
    for name in sorted(files):
        path = Path(name)
        if path.is_symlink() or not path.is_file() or not path.stat().st_size:
            sys.exit(f"Invalid theme file: {name}")
        entry = ZipInfo(f"material/{name}")
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        package.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)

with ZipFile(archive) as package:
    if package.testzip() or json.loads(package.read("material/theme.json")) != manifest:
        sys.exit("Archive validation failed")

digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(out / "SHA256SUMS").write_text(f"{digest}  {archive.name}\n", encoding="ascii", newline="\n")
