#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../ansible"
python3 - <<'PY'
from pathlib import Path
import yaml
for p in Path('.').rglob('*.yml'):
    if 'secrets.yml' in str(p):
        continue
    with p.open() as f:
        yaml.safe_load(f)
    print(f'YAML OK: {p}')
PY
ansible-playbook --syntax-check -i inventory.example.ini playbook.yml
