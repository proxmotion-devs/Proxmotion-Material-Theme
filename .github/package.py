"""Sign a portable Material build with Proxmotion and verify it through the installer."""

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

panel = Path(sys.argv[1]).resolve()
theme = json.loads(Path("theme.json").read_text(encoding="utf-8"))
version = theme["version"]
if not re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version, re.ASCII):
    sys.exit("Expected a numeric major.minor.patch version")
if (theme["id"], theme["extends"], theme["api"]) != ("material", "default", "^1.2"):
    sys.exit("Unexpected theme identity, parent or API")

secret = os.environ.pop("MATERIAL_SIGNING_KEY", "").strip()
public = os.environ.get("MATERIAL_PUBLIC_KEY", "").strip()
if len(sys.argv) == 3:
    if sys.argv[2] != f"v{version}":
        sys.exit(f"Expected tag v{version}")
    if not secret or not public:
        sys.exit("Release requires MATERIAL_SIGNING_KEY and MATERIAL_PUBLIC_KEY")
elif len(sys.argv) == 2:
    # Never use release credentials or publish artifacts from a test build.
    secret, public = subprocess.check_output([
        "php", "-r", "$k=sodium_crypto_sign_keypair();"
        "echo base64_encode(sodium_crypto_sign_secretkey($k)),' ',"
        "base64_encode(sodium_crypto_sign_publickey($k));"
    ], text=True).split()
else:
    sys.exit("Usage: package.py PANEL_DIRECTORY [vX.Y.Z]")

out = Path("dist").resolve()
out.mkdir(exist_ok=True)
archive = out / f"material-{version}.proxtheme"
subprocess.run(["php", "tools/pack-theme.php", "material", "material", str(archive)],
               input=secret.encode("ascii"), cwd=panel, check=True)
with ZipFile(archive) as package:
    manifest = json.loads(package.read("package.json"))
    if manifest["id"] != theme["id"] or manifest["version"] != version:
        sys.exit("Stale Material build")

subprocess.run(["php", "-r", r"""
require 'vendor/autoload.php';
$app = require 'bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();
# Simulate an installation without a locally deployed Material build.
$app->usePublicPath(dirname($argv[1]));
$keys = config('proxmotion.theme_official_keys', []);
if (!isset($keys['material'])) {
    # Older supported panels require operator configuration.
    config(['proxmotion.theme_keys' => ['material' => $argv[2]]]);
} elseif ($argv[3] === 'test') {
    # PR builds verify with a throwaway key in this PHP process only.
    config(['proxmotion.theme_official_keys' => ['material' => $argv[2]]]);
} elseif ($keys['material'] !== $argv[2]) {
    throw new RuntimeException('The release key does not match the official key in the target panel.');
}
app(App\Domain\Settings\ThemePackages::class)->upload($argv[1], null);
""", "--", str(archive), public, "release" if len(sys.argv) == 3 else "test"], cwd=panel, check=True)

digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(out / "SHA256SUMS").write_text(f"{digest}  {archive.name}\n", encoding="ascii", newline="\n")
print(f"Verified Material {version} for Proxmotion {manifest['panel']} (public key {public})")
