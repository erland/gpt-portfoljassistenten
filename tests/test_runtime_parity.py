from __future__ import annotations

import json
import subprocess
import shutil
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_only_default_active_runtimes_are_registered_for_parity():
    cfg = yaml.safe_load((ROOT / 'gpt-project.yaml').read_text(encoding='utf-8'))
    active = {
        x['runtime_id']
        for x in cfg['analysis']['runtime']['candidates']
        if x.get('activate_by_default')
    }
    registered = set(cfg['runtime_parity']['registered_runtimes'])
    assert registered == active == {'chatgpt_chat', 'claude_project', 'claude_skills', 'claude_plugin', 'opencode', 'openai_plugin'}


def test_runtime_parity_script_passes_after_build(tmp_path):
    project = tmp_path / "source"
    shutil.copytree(ROOT, project, ignore=shutil.ignore_patterns("build","dist",".git","__pycache__",".pytest_cache"))
    subprocess.run([
        sys.executable, 'scripts/build_distributions.py', '--project-root', '.', '--version', '0.0.0-parity-test'
    ], cwd=project, check=True, capture_output=True, text=True)
    result = subprocess.run([
        sys.executable, 'scripts/runtime_parity.py', '--project-root', '.', '--json-out', str(tmp_path/'parity.json'), '--md-out', str(tmp_path/'parity.md')
    ], cwd=project, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads((tmp_path / 'parity.json').read_text(encoding='utf-8'))
    assert set(report['runtimes']) == {'chatgpt_chat', 'claude_project', 'claude_skills', 'claude_plugin', 'opencode', 'openai_plugin'}
    assert all(x['release_recommendation'] != 'do_not_publish' for x in report['runtimes'].values())
    critical = [r for r in report['requirements'] if r['criticality'] == 'critical']
    assert critical
    assert all(
        state['state'] == 'equivalent'
        for req in critical
        for state in req['runtime_states'].values()
    )


def test_runtime_parity_markdown_has_no_missing_critical_gap():
    report_path = ROOT / 'docs/runtime-parity-report.md'
    if not report_path.exists():
        subprocess.run([
            sys.executable, 'scripts/runtime_parity.py', '--project-root', '.'
        ], cwd=ROOT, check=True)
    text = report_path.read_text(encoding='utf-8')
    assert 'Inga blockerande eller saknade krav.' in text
    assert 'chatgpt_chat' in text
    assert 'claude_skills' in text
    assert 'claude_plugin' in text
    assert 'openai_plugin' in text
    assert 'opencode' in text
    assert 'claude_project' in text
