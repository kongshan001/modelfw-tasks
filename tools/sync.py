#!/usr/bin/env python3
"""Sync dispatcher task records into this read-only ledger repo.

Source: ~/.cc-connect/tasks/{done,failed,running}
Plans:  ~/Documents/modelfw_demo/docs

Sanitizes local paths and chat IDs; drops cc_session/cc_project and PIDs.
Run from anywhere: python3 tools/sync.py
"""

import argparse
import json
import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path

HOME = Path.home()
ROOT = Path(__file__).resolve().parent.parent
DEMO_REPO = "https://github.com/kongshan001/modelfw_demo"

RULES = [
    (re.compile(r"feishu:oc_[0-9a-f]+:ou_[0-9a-f]+"), "feishu:[redacted]"),
    (re.compile(r"\boc_[0-9a-f]{20,}\b"), "[feishu-chat-redacted]"),
    (re.compile(r"\bou_[0-9a-f]{20,}\b"), "[feishu-user-redacted]"),
    (re.compile(r"ghp_[A-Za-z0-9]{30,}"), "[github-token-redacted]"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{30,}"), "[github-token-redacted]"),
    (re.compile(r"sk-[A-Za-z0-9]{24,}"), "[api-key-redacted]"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "[aws-key-redacted]"),
    (re.compile(r"(TRIPO_API_KEY\s*=\s*)(?!\$|set\b|unset\b)[^\s\"'`]+"), r"\1[redacted]"),
]


def sanitize(text: str) -> str:
    text = text.replace(str(HOME), "~")
    for pattern, repl in RULES:
        text = pattern.sub(repl, text)
    return text


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(sanitize(text), encoding="utf-8")


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def demo_commits(demo_repo: Path) -> dict:
    """Map task ID -> first commit hash found in the demo repo history."""
    try:
        log = subprocess.run(
            ["git", "-C", str(demo_repo), "log", "--all", "--format=%H %s"],
            capture_output=True, text=True, check=True,
        ).stdout
    except Exception:
        return {}
    commits = {}
    for line in log.splitlines():
        m = re.search(r"(T-\d{8}-\d{3})", line)
        if m:
            commits.setdefault(m.group(1), line.split()[0])
    return commits


def copy_task(src: Path, state: str, out_root: Path, commits: dict) -> dict:
    tid = src.name
    task = load_json(src / "task.json")
    for key in ("cc_session", "cc_project"):
        task.pop(key, None)
    title = task.get("title") or ""
    agent = task.get("agent") or ""
    plan_file = task.get("plan_file") or ""
    git = load_json(src / "git.json")
    status = load_json(src / "status.json")
    status.pop("pid", None)

    dst = out_root / "tasks" / tid
    write_text(dst / "task.json", json.dumps(task, ensure_ascii=False, indent=2) + "\n")
    if status:
        write_text(dst / "status.json", json.dumps(status, ensure_ascii=False, indent=2) + "\n")
    if git:
        write_text(dst / "git.json", json.dumps(git, ensure_ascii=False, indent=2) + "\n")
    if (src / "result.md").exists():
        write_text(dst / "result.md", (src / "result.md").read_text(errors="replace"))

    return {
        "id": tid,
        "state": state,
        "title": title,
        "agent": agent,
        "plan_file": plan_file,
        "git_status": git.get("status", ""),
        "commit": git.get("commit", ""),
        "repo_commit": commits.get(tid, ""),
        "has_result": (src / "result.md").exists(),
    }


def git_badge(row: dict) -> str:
    st = row["git_status"]
    if st == "published" and row["commit"]:
        return f"[`{row['commit']}`]({DEMO_REPO}/commit/{row['commit']})"
    if row["repo_commit"]:
        return f"[`{row['repo_commit'][:7]}`]({DEMO_REPO}/commit/{row['repo_commit']})（publisher 未记录）"
    if row["state"] == "running":
        return "派发中"
    if st == "skipped":
        return "skipped（旧任务无 commit_paths）"
    if row["state"] == "failed":
        return "未发布（failed）"
    return "未记录"


def render_index(rows: list) -> str:
    lines = [
        "# 任务索引",
        "",
        "> 由 `tools/sync.py` 自动生成，请勿手改。代码交付在主仓库 "
        f"[modelfw_demo]({DEMO_REPO})。",
        "",
        f"共 {len(rows)} 个任务；按任务 ID 倒序。",
        "",
        "| 任务 | 状态 | 标题 | 角色 | Git 提交 | 记录 |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for r in sorted(rows, key=lambda x: x["id"], reverse=True):
        title = (r["title"] or "").replace("|", "\\|")
        record = f"[result](tasks/{r['id']}/result.md)" if r["has_result"] else f"[task](tasks/{r['id']}/task.json)"
        lines.append(
            f"| `{r['id']}` | {r['state']} | {title} | {r['agent'] or '-'} | "
            f"{git_badge(r)} | {record} |"
        )
    lines.append("")
    return "\n".join(lines)


def render_coverage(rows: list) -> str:
    state_counts = Counter(r["state"] for r in rows)
    git_counts = Counter(r["git_status"] or "missing" for r in rows)
    with_commit = [r for r in rows if r["git_status"] == "published" or r["repo_commit"]]
    failed_no_git = [r for r in rows if r["state"] == "failed" and not r["repo_commit"]]
    running_no_git = [r for r in rows if r["state"] == "running" and not r["repo_commit"]]
    unpublished = [
        r for r in rows
        if not r["repo_commit"] and r["git_status"] != "published"
    ]
    lines = [
        "# Git 覆盖报告",
        "",
        "> 由 `tools/sync.py` 自动生成。统计对象是派发台账，不代表代码产物的完整度。",
        "",
        "## 汇总",
        "",
        "| 项目 | 数量 |",
        "| --- | --- |",
        f"| 任务总数 | {len(rows)} |",
        f"| done | {state_counts.get('done', 0)} |",
        f"| failed | {state_counts.get('failed', 0)} |",
        f"| running | {state_counts.get('running', 0)} |",
        f"| 有任务 ID commit | {len(with_commit)} |",
        f"| 其中 publisher=published | {git_counts.get('published', 0)} |",
        f"| 其中 publisher=no_changes（已有 commit） | {git_counts.get('no_changes', 0)} |",
        f"| 未发布（failed） | {len(failed_no_git)} |",
        f"| 未提交（旧任务 skipped） | {git_counts.get('skipped', 0)} |",
        f"| 派发中（running） | {len(running_no_git)} |",
        "",
        "## 未按任务 ID 发布的记录",
        "",
        "| 任务 | 状态 | 标题 | Git 状态 | 说明 |",
        "| --- | --- | --- | --- | --- |",
    ]
    notes = {
        "T-20261119-004": "调研类；结论在 result.md，无独立代码目录",
        "T-20261119-005": "产物 `threejs-water-clouds/` 已入库（无任务 ID commit）",
        "T-20261119-007": "产物更新在 `godot-slot-defense/` 已入库（无任务 ID commit）",
        "T-20261119-008": "产物 `godot-wukong-ultimate/` 已入库（无任务 ID commit）",
        "T-20261123-002": "明确不入库（第三方模型/IP）",
    }
    for r in sorted(unpublished, key=lambda x: x["id"], reverse=True):
        title = (r["title"] or "").replace("|", "\\|")
        if r["state"] == "failed":
            note = "失败任务，无产物发布；仅保留记录"
        elif r["state"] == "running":
            note = "派发中，完成后由 git_publisher 发布"
        else:
            note = notes.get(r["id"], "旧任务无 commit_paths")
        lines.append(
            f"| `{r['id']}` | {r['state']} | {title} | "
            f"{r['git_status'] or 'missing'} | {note} |"
        )
    lines += [
        "",
        "## 说明",
        "",
        "- `published`：git_publisher 已按 `commit_paths` 提交并推送。",
        "- `skipped`：2026-11-19/23 的早期任务没有 `commit_paths`；其中 3 个的可玩产物已由后续提交入库。",
        "- 9 个 failed 任务没有 git.json，只在调度器目录保留 `result.md`；本台账已全部收录。",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", default=str(HOME / ".cc-connect" / "tasks"))
    ap.add_argument("--plans", default=str(HOME / "Documents" / "modelfw_demo" / "docs"))
    ap.add_argument("--demo-repo", default=str(HOME / "Documents" / "modelfw_demo"))
    ap.add_argument("--out", default=str(ROOT))
    args = ap.parse_args()

    source = Path(args.source)
    plans = Path(args.plans)
    out = Path(args.out)
    tasks_out = out / "tasks"
    plans_out = out / "plans"

    if tasks_out.exists():
        shutil.rmtree(tasks_out)
    if plans_out.exists():
        shutil.rmtree(plans_out)

    commits = demo_commits(Path(args.demo_repo))
    rows = []
    for state in ("done", "failed", "running"):
        state_dir = source / state
        if not state_dir.exists():
            continue
        for d in sorted(p for p in state_dir.iterdir() if p.is_dir()):
            rows.append(copy_task(d, state, out, commits))

    plan_src = plans / "task-plans"
    if plan_src.exists():
        for p in sorted(plan_src.glob("*.md")):
            write_text(plans_out / p.name, p.read_text(errors="replace"))
    routing = plans / "task-routing.md"
    if routing.exists():
        write_text(plans_out / "task-routing.md", routing.read_text(errors="replace"))

    write_text(out / "INDEX.md", render_index(rows))
    write_text(out / "COVERAGE.md", render_coverage(rows))
    print(f"synced {len(rows)} tasks -> {out}")


if __name__ == "__main__":
    main()
