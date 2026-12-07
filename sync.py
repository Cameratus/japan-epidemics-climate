"""Mirror /mnt/project-files into this git working tree. Excludes secrets and raw data. Python only (no rsync)."""
import os, shutil, fnmatch
SRC, DST = "/mnt/project-files", "/home/user/japan-epidemics-climate"
EXCL_DIRS = {"uploads", ".incoming", ".git", "__pycache__"}
EXCL_PATHS = {"pilot/raw"}
EXCL_FILES = ["*.bundle", ".env", "*.env", "*.env.*", "*.rtf", "*.zip", "*.jp2", "*.jpg", "*.png", "*.pdf", "*.tif", "*openrouter*"]
keep = set()
for root, dirs, files in os.walk(SRC):
    rel = os.path.relpath(root, SRC)
    dirs[:] = [d for d in dirs if d not in EXCL_DIRS and os.path.normpath(os.path.join(rel, d)) not in EXCL_PATHS]
    for f in files:
        if any(fnmatch.fnmatch(f, p) for p in EXCL_FILES): continue
        r = os.path.normpath(os.path.join(rel, f)); keep.add(r)
        d = os.path.join(DST, r); os.makedirs(os.path.dirname(d), exist_ok=True)
        s = os.path.join(root, f)
        if not os.path.exists(d) or os.path.getmtime(s) > os.path.getmtime(d) or os.path.getsize(s) != os.path.getsize(d):
            shutil.copy2(s, d)
for root, dirs, files in os.walk(DST):
    if ".git" in root.split(os.sep): continue
    for f in files:
        r = os.path.normpath(os.path.relpath(os.path.join(root, f), DST))
        if r not in keep and r not in ("sync.py", ".gitignore"): os.remove(os.path.join(root, f))
