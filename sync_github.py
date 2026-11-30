# -*- coding: utf-8 -*-
"""
Cong cu dong bo 1 cham Obsidian + MkDocs len GitHub (trikien-arch/BatTu-MP).
Mac dinh lam viec va day tren nhanh hien tai (nhanh 'docs', tach rieng khoi 'main').
"""
import datetime
import getpass
import os
import subprocess
import sys
from pathlib import Path
from dulwich import porcelain
from dulwich.repo import Repo

ROOT = Path(__file__).resolve().parent
REMOTE_URL = "https://github.com/trikien-arch/BatTu-MP.git"
DEFAULT_BRANCH = "docs"
AUTHOR = b"trikien-arch <trikien-arch@users.noreply.github.com>"

IGNORED_DIRS = {".git", "site", "__pycache__", ".venv"}
IGNORED_FILES = {
    "docs/.obsidian/workspace.json",
    "docs/.obsidian/workspace-mobile.json",
    "docs/.obsidian/cache",
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
}


def list_project_files(root: Path) -> list[str]:
    paths: list[str] = []
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root)
        if any(part in IGNORED_DIRS for part in rel.parts):
            continue
        rel_posix = rel.as_posix()
        if rel_posix in IGNORED_FILES or p.name in IGNORED_FILES or p.suffix in {".pyc", ".pyo"}:
            continue
        paths.append(rel_posix)
    return paths


def get_active_branch(repo: Repo) -> str:
    head_ref = repo.refs.read_ref(b"HEAD") or b""
    prefix = b"ref: refs/heads/"
    if head_ref.startswith(prefix):
        return head_ref[len(prefix):].decode("utf-8")
    return DEFAULT_BRANCH


def ensure_repo(root: Path) -> tuple[Repo, str]:
    git_dir = root / ".git"
    if not git_dir.exists():
        repo = Repo.init(str(root), default_branch=DEFAULT_BRANCH.encode("utf-8"))
    else:
        repo = Repo(str(root))
    branch = get_active_branch(repo)
    cfg = repo.get_config()
    cfg.set((b"user",), b"name", b"trikien-arch")
    cfg.set((b"user",), b"email", b"trikien-arch@users.noreply.github.com")
    cfg.set((b"core",), b"quotepath", b"false")
    cfg.set((b"remote", b"origin"), b"url", REMOTE_URL.encode("utf-8"))
    cfg.set((b"remote", b"origin"), b"fetch", b"+refs/heads/*:refs/remotes/origin/*")
    cfg.set((b"branch", branch.encode("utf-8")), b"remote", b"origin")
    cfg.set((b"branch", branch.encode("utf-8")), b"merge", f"refs/heads/{branch}".encode("utf-8"))
    cfg.write_to_path()
    return repo, branch


def stage_and_commit(root: Path, message: str | None = None) -> tuple[bool, int, str]:
    repo, branch = ensure_repo(root)
    files = list_project_files(root)
    porcelain.add(repo, [str(root / f) for f in files])
    st = porcelain.status(repo)
    has_changes = bool(
        st.staged["add"] or st.staged["modify"] or st.staged["delete"]
    )
    if not has_changes:
        return False, len(files), branch
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    msg = (message or f"Cap nhat kho nghien cuu Manh Phai Bat Tu ({ts})").encode("utf-8")
    commit_id = porcelain.commit(repo, message=msg, author=AUTHOR, committer=AUTHOR)
    print(f"[OK] Da tao commit {commit_id.decode()[:8]} ({len(files)} file tren nhanh '{branch}').")
    return True, len(files), branch


def main():
    commit_only = "--commit-only" in sys.argv
    custom_msg = None
    for i, a in enumerate(sys.argv):
        if a == "-m" and i + 1 < len(sys.argv):
            custom_msg = sys.argv[i + 1]

    print("[1/3] Kiem tra build MkDocs (--strict)...")
    env = os.environ.copy()
    env["NO_MKDOCS_2_WARNING"] = "1"
    res = subprocess.run([sys.executable, "-m", "mkdocs", "build", "--strict"], cwd=ROOT, env=env)
    if res.returncode != 0:
        print("[LOI] MkDocs build gap loi/canh bao. Huy dong bo!")
        sys.exit(1)

    print("\n[2/3] Kiem tra & commit thay doi...")
    committed, total, branch = stage_and_commit(ROOT, custom_msg)
    if not committed:
        print(f"[INFO] Khong co thay doi moi can commit ({total} file tren nhanh '{branch}').")

    if commit_only:
        return

    print(f"\n[3/3] Day nhanh '{branch}' len GitHub: {REMOTE_URL}")
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        print("Nhap GitHub Personal Access Token (PAT, quyen 'repo' + 'workflow' — ky tu an khi go):")
        token = getpass.getpass("GitHub Token: ").strip()
    if not token:
        print("[HUY] Chua nhap GitHub Token.")
        sys.exit(1)

    repo = Repo(str(ROOT))
    refspec = f"refs/heads/{branch}:refs/heads/{branch}".encode("utf-8")
    porcelain.push(
        repo,
        remote_location=REMOTE_URL,
        refspecs=[refspec],
        username="trikien-arch",
        password=token,
    )
    print(f"\n[THANH CONG] Da dong bo nhanh '{branch}' len https://github.com/trikien-arch/BatTu-MP")
    print("Trang web GitHub Pages se tu dong cap nhat sau ~1 phut tai:")
    print("  https://trikien-arch.github.io/BatTu-MP/")


if __name__ == "__main__":
    main()
