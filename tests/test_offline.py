#!/usr/bin/env python3
"""Offline self-check: no network, no account, no paid service."""
import importlib.util, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name, rel):
    spec=importlib.util.spec_from_file_location(name, ROOT/rel)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
def skill_text(): return (ROOT/"SKILL.md").read_text(encoding="utf-8")
def check_frontmatter():
    text=skill_text(); assert text.startswith("---\n"), "missing frontmatter"
    assert f"name: {ROOT.name}" in text.split("---",2)[1], "name mismatch"
    assert "description:" in text.split("---",2)[1], "missing description"

def main():
    check_frontmatter(); text=skill_text()
    for phrase in ("只用原话模式","A 工具安全拦截","566张","双脚清楚可见"): assert phrase in text, phrase
    refs=ROOT/"images/refs"
    if refs.exists():
        counts={d.name:len([p for p in d.iterdir() if p.is_file()]) for d in refs.iterdir() if d.is_dir()}
        assert counts=={"bj":12,"bq":12,"fg":39,"fx":51,"fz":135,"jt":8,"rw":201,"zs":108}, counts
    out=subprocess.run([sys.executable,str(ROOT/"scripts/posebuild.py"),"--list"],text=True,capture_output=True)
    assert out.returncode==0 and out.stdout.strip()
    print("pose-prompt offline ok")
if __name__=="__main__": main()
