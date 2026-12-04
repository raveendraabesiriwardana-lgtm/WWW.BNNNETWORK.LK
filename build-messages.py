#!/usr/bin/env python3
"""Rebuilds message/index.json from every .txt file inside the message/ folder.
Run it yourself (python3 build-messages.py) or let the GitHub Action do it automatically."""
import json, os
folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'message')
os.makedirs(folder, exist_ok=True)
files = sorted(f for f in os.listdir(folder) if f.lower().endswith('.txt'))
with open(os.path.join(folder, 'index.json'), 'w', encoding='utf-8') as fh:
    json.dump(files, fh, ensure_ascii=False, indent=2)
print('message/index.json ->', len(files), 'file(s)')
