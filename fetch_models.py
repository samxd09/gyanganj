#!/usr/bin/env python3
"""
GyanGanj — Model Acquisition Script
=====================================
Downloads all models defined in FROZEN_STACK.json into the local models/
directory. Verifies SHA-256 after each download. Updates FROZEN_STACK.json
with computed hashes.

Usage:
    # Download everything (all tiers)
    python scripts/models/fetch_models.py

    # Download only Tier A models (Tier A hardware, CPU-only)
    python scripts/models/fetch_models.py --tier A

    # Download a specific model
    python scripts/models/fetch_models.py --only qwen3-7b-q4_k_m

    # Verify existing downloads without re-downloading
    python scripts/models/fetch_models.py --verify-only

    # Dry run — show what would be downloaded
    python scripts/models/fetch_models.py --dry-run

Requirements (all bundled via pip in the portable Python runtime):
    requests, tqdm, huggingface_hub

TES reference: AMD-001 Model Acquisition; Part 3 §3.3 Model floor matrix.
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Optional

# ── Paths ────────────────────────────────────────────────────────────────────

REPO_ROOT    = Path(__file__).resolve().parents[2]
MODELS_DIR   = REPO_ROOT / "models"
STACK_FILE   = REPO_ROOT / "FROZEN_STACK.json"

# ── Colours ───────────────────────────────────────────────────────────────────

RED    = "\033[31m"
GREEN  = "\033[32m"
YELLOW = "\033[33m"
BLUE   = "\033[34m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

def ok(msg):    print(f"{GREEN}  ✅ {msg}{RESET}")
def warn(msg):  print(f"{YELLOW}  ⚠️  {msg}{RESET}")
def err(msg):   print(f"{RED}  ❌ {msg}{RESET}")
def info(msg):  print(f"{BLUE}  ℹ  {msg}{RESET}")
def head(msg):  print(f"\n{BOLD}{msg}{RESET}")

# ── SHA-256 ───────────────────────────────────────────────────────────────────

def sha256_file(path: Path, chunk_size: int = 1 << 20) -> str:
    """Compute SHA-256 of a file, streaming in chunks to handle large models."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            h.update(chunk)
    return h.hexdigest()

def verify_sha256(path: Path, expected: str) -> bool:
    """Return True if file matches expected SHA-256 (or expected is PENDING/empty)."""
    if not expected or expected.startswith("PENDING"):
        warn(f"No expected SHA-256 for {path.name} — skipping verification")
        return True
    info(f"Verifying SHA-256 for {path.name}...")
    actual = sha256_file(path)
    if actual == expected:
        ok(f"SHA-256 verified: {actual[:16]}...")
        return True
    err(f"SHA-256 MISMATCH for {path.name}")
    err(f"  Expected: {expected}")
    err(f"  Got:      {actual}")
    return False

# ── Ollama download ───────────────────────────────────────────────────────────

def ollama_is_running() -> bool:
    """Check if Ollama daemon is running on localhost:11434."""
    try:
        import urllib.request
        urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=3)
        return True
    except Exception:
        return False

def ollama_model_exists(tag: str) -> bool:
    """Return True if Ollama model is already pulled."""
    try:
        import urllib.request, json
        r = urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=5)
        data = json.loads(r.read())
        names = [m["name"] for m in data.get("models", [])]
        return any(tag in n for n in names)
    except Exception:
        return False

def ollama_pull(tag: str, dry_run: bool = False) -> bool:
    """Pull a model via `ollama pull`. Returns True on success."""
    if dry_run:
        info(f"[DRY RUN] would run: ollama pull {tag}")
        return True

    if not shutil.which("ollama"):
        err("ollama not found in PATH. Install from https://ollama.com/download")
        err("After install, re-run this script.")
        return False

    if not ollama_is_running():
        info("Starting Ollama daemon...")
        subprocess.Popen(["ollama", "serve"],
                         stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL)
        time.sleep(3)

    if ollama_model_exists(tag):
        ok(f"Model already present: {tag}")
        return True

    info(f"Pulling via Ollama: {tag}")
    result = subprocess.run(["ollama", "pull", tag], check=False)
    if result.returncode == 0:
        ok(f"Pulled: {tag}")
        return True
    else:
        err(f"Failed to pull: {tag} (exit code {result.returncode})")
        return False

def ollama_model_path(tag: str) -> Optional[Path]:
    """
    Return the local path of an Ollama model blob if it exists.
    Ollama stores models in ~/.ollama/models/blobs/.
    Returns None if not found or path is non-trivial to locate.
    """
    ollama_dir = Path.home() / ".ollama" / "models"
    if not ollama_dir.exists():
        return None
    # Ollama manifests live at ~/.ollama/models/manifests/registry.ollama.ai/library/<name>/<tag>
    name_part = tag.split(":")[0] if ":" in tag else tag
    tag_part  = tag.split(":")[1] if ":" in tag else "latest"
    manifest_path = ollama_dir / "manifests" / "registry.ollama.ai" / "library" / name_part / tag_part
    if manifest_path.exists():
        return manifest_path
    return None

# ── HuggingFace download ──────────────────────────────────────────────────────

def hf_download(
    model_id: str,
    filename: str,
    dest_dir: Path,
    dry_run: bool = False,
    expected_sha256: str = "",
) -> Optional[Path]:
    """
    Download a single file from HuggingFace Hub to dest_dir.
    Uses huggingface_hub if available, otherwise falls back to direct HTTPS download.
    """
    dest_path = dest_dir / filename
    dest_dir.mkdir(parents=True, exist_ok=True)

    if dest_path.exists():
        info(f"File exists: {dest_path.name} — checking SHA-256...")
        if verify_sha256(dest_path, expected_sha256):
            ok(f"Already downloaded and verified: {filename}")
            return dest_path
        else:
            warn(f"Re-downloading due to SHA-256 mismatch: {filename}")
            dest_path.unlink()

    if dry_run:
        info(f"[DRY RUN] would download: {model_id}/{filename} → {dest_path}")
        return dest_path

    # Try huggingface_hub first
    try:
        from huggingface_hub import hf_hub_download
        info(f"Downloading via huggingface_hub: {model_id}/{filename}")
        cached = hf_hub_download(
            repo_id=model_id,
            filename=filename,
            local_dir=str(dest_dir),
            local_dir_use_symlinks=False,
        )
        path = Path(cached)
        if verify_sha256(path, expected_sha256):
            return path
        return None
    except ImportError:
        warn("huggingface_hub not installed — falling back to direct HTTPS download")
    except Exception as exc:
        warn(f"huggingface_hub failed ({exc}) — falling back to direct download")

    # Direct HTTPS fallback
    url = f"https://huggingface.co/{model_id}/resolve/main/{filename}"
    return _download_with_progress(url, dest_path, expected_sha256)

def _download_with_progress(url: str, dest: Path, expected_sha256: str) -> Optional[Path]:
    """Download URL to dest with a progress bar. Resumable via Range header."""
    import urllib.request

    dest.parent.mkdir(parents=True, exist_ok=True)
    existing_size = dest.stat().st_size if dest.exists() else 0

    req = urllib.request.Request(url, headers={"User-Agent": "GyanGanj/1.0"})
    if existing_size > 0:
        req.add_header("Range", f"bytes={existing_size}-")
        info(f"Resuming download at {existing_size / 1e6:.1f} MB: {dest.name}")
    else:
        info(f"Downloading: {url}")

    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            total = int(response.headers.get("Content-Length", 0))
            total += existing_size
            mode = "ab" if existing_size else "wb"
            downloaded = existing_size

            with open(dest, mode) as f:
                chunk_size = 1 << 20  # 1 MB
                while True:
                    chunk = response.read(chunk_size)
                    if not chunk:
                        break
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total:
                        pct = downloaded / total * 100
                        bar = "█" * int(pct // 5) + "░" * (20 - int(pct // 5))
                        print(f"\r  [{bar}] {pct:5.1f}%  {downloaded/1e9:.2f}/{total/1e9:.2f} GB",
                              end="", flush=True)
        print()  # newline after progress bar
    except Exception as exc:
        err(f"Download failed: {exc}")
        return None

    if not verify_sha256(dest, expected_sha256):
        dest.unlink(missing_ok=True)
        return None

    return dest

# ── FROZEN_STACK.json update ──────────────────────────────────────────────────

def update_sha256_in_stack(model_key: str, sha256: str) -> None:
    """Patch FROZEN_STACK.json with the computed SHA-256 for a model."""
    with open(STACK_FILE) as f:
        raw = f.read()

    import re
    # Find the model block by key and replace its sha256 PENDING value
    pattern = re.compile(
        r'("' + re.escape(model_key) + r'".*?"sha256"\s*:\s*)"PENDING[^"]*"',
        re.DOTALL
    )
    new_raw, n = pattern.subn(r'\g<1>"' + sha256 + '"', raw, count=1)
    if n == 0:
        warn(f"Could not auto-patch SHA-256 for {model_key} in FROZEN_STACK.json")
        info(f"  Add manually: \"sha256\": \"{sha256}\"")
        return

    with open(STACK_FILE, "w") as f:
        f.write(new_raw)
    ok(f"FROZEN_STACK.json updated: {model_key} SHA-256 = {sha256[:16]}...")

# ── Model definitions (read from FROZEN_STACK.json) ───────────────────────────

def load_models(tier_filter: Optional[str] = None, only: Optional[str] = None):
    """
    Load model entries from FROZEN_STACK.json.
    Returns list of (key, entry_dict) tuples.
    """
    with open(STACK_FILE) as f:
        stack = json.load(f)

    models = []
    for key, entry in stack.get("models", {}).items():
        if key.startswith("_"):
            continue  # skip comment keys
        if only and key != only:
            continue
        tier = entry.get("tier_floor", "C")
        if tier_filter and tier > tier_filter:
            continue  # skip models that require better than requested tier
        models.append((key, entry))

    return models

# ── Main fetch logic ───────────────────────────────────────────────────────────

def fetch_model(key: str, entry: dict, dry_run: bool, verify_only: bool) -> bool:
    """Fetch one model. Returns True on success."""
    head(f"── {entry.get('display_name', key)} ──")
    info(f"Runtime: {entry.get('runtime')}  |  Size: {entry.get('size_gb', '?')} GB  |  License: {entry.get('license')}")

    runtime = entry.get("runtime", "")
    expected_sha = entry.get("sha256", "PENDING")

    # ── Ollama models ──────────────────────────────────────────────────────────
    if runtime == "ollama":
        tag = entry.get("ollama_tag", key)

        if verify_only:
            if ollama_model_exists(tag):
                ok(f"Present in Ollama: {tag}")
                return True
            else:
                err(f"NOT present in Ollama: {tag}")
                return False

        success = ollama_pull(tag, dry_run=dry_run)

        # Try to locate the blob and copy a reference file for SHA verification
        if success and not dry_run and not expected_sha.startswith("PENDING"):
            model_path = ollama_model_path(tag)
            if model_path:
                actual = sha256_file(model_path)
                if actual == expected_sha:
                    ok(f"Ollama blob SHA-256 verified")
                else:
                    warn(f"Ollama blob SHA-256 differs from FROZEN_STACK — this may be normal if Ollama repackages weights")
                    info(f"  FROZEN_STACK: {expected_sha}")
                    info(f"  Local blob:   {actual}")

        return success

    # ── HuggingFace / Python sidecar models ───────────────────────────────────
    elif runtime in ("python-sidecar", "huggingface"):
        model_id = entry.get("model_id", "")
        filename  = entry.get("filename", "")

        if not model_id or not filename:
            err(f"Missing model_id or filename for {key}")
            return False

        dest_dir = MODELS_DIR / key
        dest_path = dest_dir / filename

        if verify_only:
            if dest_path.exists():
                return verify_sha256(dest_path, expected_sha)
            else:
                err(f"NOT downloaded: {dest_path}")
                return False

        result = hf_download(
            model_id=model_id,
            filename=filename,
            dest_dir=dest_dir,
            dry_run=dry_run,
            expected_sha256=expected_sha,
        )

        if result and result.exists() and not dry_run:
            actual = sha256_file(result)
            if expected_sha.startswith("PENDING"):
                # Write the computed hash back to FROZEN_STACK.json
                update_sha256_in_stack(key, actual)
                info(f"SHA-256 written to FROZEN_STACK.json: {actual[:16]}...")

        return result is not None

    else:
        warn(f"Unknown runtime '{runtime}' for model {key} — skipping")
        return False

# ── Noto fonts ────────────────────────────────────────────────────────────────

NOTO_BASE_URL = "https://github.com/notofonts/noto-fonts/raw/main/hinted/ttf/"

NOTO_WOFF2_URLS = {
    "NotoSerifDevanagari-Regular.woff2": "https://fonts.gstatic.com/s/notoserifdevanagari/v30/kjRmqX5quZQPBmRmHYAXlAhXB0ciqYMxjQ.woff2",
    "NotoSerifDevanagari-Bold.woff2":    "https://fonts.gstatic.com/s/notoserifdevanagari/v30/kjRlqX5quZQPBmRmHYAXlAhXB0ciqYMxjQIicRk.woff2",
    "NotoSansDevanagari-Regular.woff2":  "https://fonts.gstatic.com/s/notosansdevanagari/v25/TuGoUUFzXI5FBtUq5a8bjKYTZjtBIuD7.woff2",
    "NotoSerifTamil-Regular.woff2":      "https://fonts.gstatic.com/s/notoseriftamil/v19/LYjMdG4kx9M2YkotGPuFKH8rZiMxoQ.woff2",
    "NotoSerifBengali-Regular.woff2":    "https://fonts.gstatic.com/s/notoserifbengali/v19/hYkPPt5kxS_FMpOB8iUNFqB_RFNFsVvMhQ.woff2",
    "NotoSerifTelugu-Regular.woff2":     "https://fonts.gstatic.com/s/notoseriftelugu/v22/tDbl2pCbnkEa2fPHPHoKpJ_oGnqqdaJN.woff2",
    "NotoSerifKannada-Regular.woff2":    "https://fonts.gstatic.com/s/notoserifkannada/v22/v6-QGZHLJFKIhClqUYqXDiWqpxQxWSvOQ.woff2",
    "NotoSerifGujarati-Regular.woff2":   "https://fonts.gstatic.com/s/notoserifgujarati/v24/hESz6XlnGn4UXnaQJkjFDM1QBUkFRMUiKS0x.woff2",
    "NotoSansGurmukhi-Regular.woff2":    "https://fonts.gstatic.com/s/notosansgurmukhi/v26/w8g9H3EvTKklNBZDPHKKrP5QBQF_YCCc-A.woff2",
    "NotoSerifOdia-Regular.woff2":       "https://fonts.gstatic.com/s/notoserifodia/v19/F2FgfzBx7iGH3FpVs1kGQsmk3LKaTQ.woff2",
    "NotoSerifMalayalam-Regular.woff2":  "https://fonts.gstatic.com/s/notoserifmalayalam/v28/biEJoe2I6ariiHx6GqFkFyJx3_LPbPsUhqs.woff2",
    "NotoSerifSinhala-Regular.woff2":    "https://fonts.gstatic.com/s/notoserifsinhala/v22/DtV4JwqzqL3FKhMbK0KQkHMkXBSBF7C5.woff2",
    "NotoSerif-Regular.woff2":           "https://fonts.gstatic.com/s/notoserif/v23/ga6Iaw1J5X9T9RW6j9bNV5Q.woff2",
    "NotoSerif-Bold.woff2":              "https://fonts.gstatic.com/s/notoserif/v23/ga6Law1J5X9T9RW6j9bNdOwzTQ.woff2",
    "NotoSansMono-Regular.woff2":        "https://fonts.gstatic.com/s/notosansmono/v29/BngrUXNETWXI6LwhGYvaxZiKFjBCeo_ETg.woff2",
}

def fetch_fonts(dry_run: bool, verify_only: bool) -> dict:
    """Download all Noto woff2 font files. Returns {filename: sha256}."""
    fonts_dir = REPO_ROOT / "extraResources" / "fonts"
    fonts_dir.mkdir(parents=True, exist_ok=True)
    hashes = {}

    head("── Noto Indic Font Bundle ──")

    with open(STACK_FILE) as f:
        stack = json.load(f)
    font_entries = stack.get("noto_fonts", {}).get("files", {})

    for filename, url in NOTO_WOFF2_URLS.items():
        dest = fonts_dir / filename
        expected = font_entries.get(filename, {}).get("sha256", "PENDING") if isinstance(font_entries.get(filename), dict) else "PENDING"

        if verify_only:
            if dest.exists():
                verify_sha256(dest, expected)
            else:
                err(f"Missing font: {filename}")
            continue

        if dest.exists() and not expected.startswith("PENDING"):
            if verify_sha256(dest, expected):
                hashes[filename] = expected
                continue

        if dry_run:
            info(f"[DRY RUN] would download font: {filename}")
            continue

        result = _download_with_progress(url, dest, expected)
        if result:
            actual = sha256_file(dest)
            hashes[filename] = actual
            if expected.startswith("PENDING"):
                info(f"Font SHA-256: {filename} = {actual[:16]}...")

    return hashes

# ── Python standalone runtime ─────────────────────────────────────────────────

PYTHON_STANDALONE_BASE = "https://github.com/indygreg/python-build-standalone/releases/download/20240814"

PYTHON_ARTIFACTS = {
    "macos-arm64":  "cpython-3.11.10-aarch64-apple-darwin-install_only.tar.zst",
    "macos-x86_64": "cpython-3.11.10-x86_64-apple-darwin-install_only.tar.zst",
    "windows-x64":  "cpython-3.11.10-x86_64-pc-windows-msvc-install_only.tar.zst",
    "linux-x64":    "cpython-3.11.10-x86_64-unknown-linux-musl-install_only.tar.zst",
    "linux-arm64":  "cpython-3.11.10-aarch64-unknown-linux-musl-install_only.tar.zst",
}

def fetch_python_runtime(platform_key: str = "current", dry_run: bool = False, verify_only: bool = False):
    """Download python-build-standalone for the specified platform (or current by default)."""
    import platform as _platform
    if platform_key == "current":
        sys_platform = sys.platform
        machine = _platform.machine().lower()
        if sys_platform == "darwin":
            platform_key = "macos-arm64" if "arm" in machine else "macos-x86_64"
        elif sys_platform == "win32":
            platform_key = "windows-x64"
        else:
            platform_key = "linux-arm64" if "arm" in machine else "linux-x64"

    filename = PYTHON_ARTIFACTS.get(platform_key)
    if not filename:
        err(f"Unknown platform key: {platform_key}. Options: {list(PYTHON_ARTIFACTS)}")
        return

    head(f"── Python Standalone Runtime ({platform_key}) ──")
    dest_dir = REPO_ROOT / "build" / "python-standalone"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / filename
    url = f"{PYTHON_STANDALONE_BASE}/{filename}"

    with open(STACK_FILE) as f:
        stack = json.load(f)
    expected = stack.get("python_runtime", {}).get("artifacts", {}).get(platform_key, {}).get("sha256", "PENDING")

    if verify_only:
        if dest.exists():
            verify_sha256(dest, expected)
        else:
            err(f"Python runtime not found: {dest}")
        return

    if dry_run:
        info(f"[DRY RUN] would download: {url}")
        return

    if dest.exists() and not expected.startswith("PENDING"):
        if verify_sha256(dest, expected):
            ok(f"Python runtime already present and verified: {platform_key}")
            return

    _download_with_progress(url, dest, expected)

# ── Entry point ───────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="GyanGanj model acquisition script",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python fetch_models.py                     # Download all models
  python fetch_models.py --tier A            # Tier A models only (CPU-safe)
  python fetch_models.py --only bge-m3       # One specific model
  python fetch_models.py --verify-only       # Check existing downloads
  python fetch_models.py --dry-run           # Show what would run
  python fetch_models.py --skip-fonts        # Skip Noto font download
  python fetch_models.py --skip-python       # Skip Python runtime download
  python fetch_models.py --all-platforms     # Download Python runtime for all OS
        """,
    )
    parser.add_argument("--tier", choices=["A", "B", "C"], default=None,
                        help="Download only models suitable for this tier (A=weakest)")
    parser.add_argument("--only", default=None,
                        help="Download only this model key (from FROZEN_STACK.json)")
    parser.add_argument("--verify-only", action="store_true",
                        help="Verify existing downloads; do not download anything new")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show what would be downloaded without downloading")
    parser.add_argument("--skip-fonts", action="store_true",
                        help="Skip Noto font download")
    parser.add_argument("--skip-python", action="store_true",
                        help="Skip Python standalone runtime download")
    parser.add_argument("--all-platforms", action="store_true",
                        help="Download Python standalone for all 5 platforms (CI use)")
    args = parser.parse_args()

    print(f"\n{BOLD}GyanGanj Model Acquisition{RESET}")
    print(f"Repo root:   {REPO_ROOT}")
    print(f"Models dir:  {MODELS_DIR}")
    print(f"Stack file:  {STACK_FILE}")
    if args.tier:  print(f"Tier filter: {args.tier} (models requiring tier ≤ {args.tier})")
    if args.only:  print(f"Single model: {args.only}")
    if args.dry_run: print(f"{YELLOW}DRY RUN — nothing will be downloaded{RESET}")

    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    # ── Load and fetch models ──────────────────────────────────────────────────
    models = load_models(tier_filter=args.tier, only=args.only)
    if not models:
        warn("No models matched your filters.")
        sys.exit(0)

    results = {}
    for key, entry in models:
        try:
            results[key] = fetch_model(key, entry, dry_run=args.dry_run, verify_only=args.verify_only)
        except KeyboardInterrupt:
            print(f"\n{YELLOW}Interrupted — partial downloads are resumable{RESET}")
            sys.exit(130)
        except Exception as exc:
            err(f"Unexpected error for {key}: {exc}")
            results[key] = False

    # ── Fonts ──────────────────────────────────────────────────────────────────
    if not args.skip_fonts and not args.only:
        fetch_fonts(dry_run=args.dry_run, verify_only=args.verify_only)

    # ── Python standalone ──────────────────────────────────────────────────────
    if not args.skip_python and not args.only:
        if args.all_platforms:
            for plat in PYTHON_ARTIFACTS:
                fetch_python_runtime(plat, dry_run=args.dry_run, verify_only=args.verify_only)
        else:
            fetch_python_runtime("current", dry_run=args.dry_run, verify_only=args.verify_only)

    # ── Summary ────────────────────────────────────────────────────────────────
    head("── Summary ──")
    passed = [k for k, v in results.items() if v]
    failed = [k for k, v in results.items() if not v]

    for k in passed: ok(f"{k}")
    for k in failed: err(f"{k} — FAILED")

    print()
    if failed:
        err(f"{len(failed)} model(s) failed. Re-run to retry (downloads are resumable).")
        sys.exit(1)
    else:
        ok(f"All {len(passed)} model(s) fetched successfully.")
        if not args.dry_run and not args.verify_only:
            info("Next: git add FROZEN_STACK.json && git commit -S -m 'chore(s0): fill model SHA-256s'")

if __name__ == "__main__":
    main()
