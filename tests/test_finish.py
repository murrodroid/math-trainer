"""Simulate local integration without touching the actual branch or contacting a remote."""
import os
from pathlib import Path
import subprocess

SCRIPT = Path("scripts/finish-task").resolve()


def test_finish_task(tmp_path):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=tmp_path, text=True).strip()

    git("init", "--quiet", "-b", "main")
    git("config", "user.name", "Integration test")
    git("config", "user.email", "test@example.invalid")
    git("config", "commit.gpgsign", "false")
    git("commit", "--allow-empty", "-m", "initial")
    base = git("rev-parse", "HEAD")
    git("switch", "-c", "feat/example")
    git("commit", "--allow-empty", "-m", "candidate")
    candidate = git("rev-parse", "HEAD")
    tools = tmp_path / ".git" / "test-bin"
    tools.mkdir()
    uv = tools / "uv"
    uv.write_text("""#!/bin/sh
echo "$@" >> .git/calls
if [ "$3" = pytest ] && [ "$TEST_RESULT" = edit ]; then echo "late edit" > draft; fi
if [ "$TEST_RESULT" = fail ]; then exit 2; fi
exit 0
""")
    uv.chmod(0o755)

    def finish(result):
        env = dict(os.environ, PATH=f"{tools}:{os.environ['PATH']}", TEST_RESULT=str(result))
        return subprocess.run(["sh", SCRIPT], cwd=tmp_path, env=env).returncode

    assert finish("fail") != 0
    assert git("rev-parse", "main") == base
    work = tmp_path / "draft"
    work.write_text("work in progress")
    assert finish(0) != 0
    assert git("rev-parse", "main") == base and work.read_text() == "work in progress"
    work.rename(tmp_path / ".git" / "draft")
    assert finish("edit") != 0
    assert git("rev-parse", "main") == base and work.read_text().strip() == "late edit"
    work.rename(tmp_path / ".git" / "late-edit")
    assert finish(0) == 0
    assert git("branch", "--show-current") == "main"
    assert git("rev-parse", "main") == candidate
    calls = (tmp_path / ".git" / "calls").read_text()
    assert "pytest -q" in calls and "validate content --release" in calls
