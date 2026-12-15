#!/usr/bin/env python3
"""Copy the source tree to a new build directory."""
import json, os, shutil, subprocess
from pathlib import Path
project = Path(os.environ['PROJECT_ROOT']).resolve()
root = Path(os.environ['BUILD_ROOT']).resolve()
assert not subprocess.run(['git', '-C', str(project), 'status', '--porcelain', '--', 'sources'],
                          check=True, capture_output=True, text=True).stdout, 'sources/ has uncommitted changes'
tree = subprocess.run(['git', '-C', str(project), 'rev-parse', 'HEAD:sources'],
                      check=True, capture_output=True, text=True).stdout.strip()
marker = root/'.sheng618-ready.json'
if marker.exists():
    assert json.loads(marker.read_text())['sources_tree'] == tree, 'Different source tree; use a new BUILD_ROOT'
    print('Prepared source already present: '+str(root))
    raise SystemExit(0)
assert not root.exists() or not any(root.iterdir()), 'BUILD_ROOT must be empty'
root.mkdir(parents=True, exist_ok=True)
shutil.copytree(project/'sources/k618', root/'k618', symlinks=True)
marker.write_text(json.dumps({'sources_tree': tree}, indent=2)+'\n')
print('Prepared sources tree '+tree)
