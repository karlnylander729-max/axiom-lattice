"""Run the local GF install (~/.local/gf) on a grammar with shell commands."""
import os
import subprocess
from pathlib import Path

GF = Path.home() / ".local/gf/bin/gf"
RGL = Path.home() / ".local/gf/rgl"


def run(grammar, commands, cwd=None):
    """Feed GF shell commands (one per line) for grammar; return stdout."""
    env = dict(os.environ, GF_LIB_PATH=str(RGL))
    out = subprocess.run([str(GF), "--run", str(grammar)], input="\n".join(commands) + "\n",
                         capture_output=True, text=True, env=env, cwd=cwd, check=True)
    return out.stdout
