#!/usr/bin/env python3
from __future__ import annotations
import pathlib, re, sys
path = pathlib.Path(sys.argv[1])
text = path.read_text()
text = re.sub(r'(?m)^(\s*)build:\s*apps/api\s*$', r'\1image: ghcr.io/firecrawl/firecrawl:latest', text)
text = re.sub(r'(?m)^(\s*)build:\s*apps/playwright-service\s*$', r'\1image: ghcr.io/firecrawl/playwright-service:latest', text)
text = re.sub(r'(?m)^(\s*)build:\s*apps/nuq-postgres\s*$', r'\1image: ghcr.io/firecrawl/nuq-postgres:latest', text)
if 'RABBITMQ_SERVER_ADDITIONAL_ERL_ARGS' not in text:
    text = re.sub(r'(?m)^(\s*rabbitmq:\s*\n)', r'\1    environment:\n      RABBITMQ_SERVER_ADDITIONAL_ERL_ARGS: "-rabbit vm_memory_high_watermark 0.8"\n', text, count=1)
path.write_text(text)
