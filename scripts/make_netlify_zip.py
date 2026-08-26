import zipfile
from pathlib import Path

staging = Path(r"c:\Users\USER\Desktop\Work\nexus-cfd-netlify-upload")
zip_path = Path(r"c:\Users\USER\Desktop\Work\nexus-cfd-netlify-upload.zip")

if zip_path.exists():
    zip_path.unlink()

with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for path in sorted(staging.rglob("*")):
        if path.is_file():
            arcname = path.relative_to(staging).as_posix()
            zf.write(path, arcname)
            print(f"{arcname}\t{path.stat().st_size}")

print(f"ZIP\t{zip_path}\t{zip_path.stat().st_size}")
print("--- verify ---")
with zipfile.ZipFile(zip_path) as zf:
    for n in zf.namelist():
        print(repr(n))
