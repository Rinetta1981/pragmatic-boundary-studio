#!/usr/bin/env python3
"""Run an exported prompt bundle against a local Ollama model using stdlib only.
No external action tools, no cloud API, no API key. Model outputs remain untrusted.
"""
import argparse
import datetime as dt
import json
from pathlib import Path
import sys
import urllib.error
import urllib.request


def run(bundle, model, output, timeout=180):
    if bundle.get('schema') != 'pbs.prompt-bundle.v1' or not isinstance(bundle.get('cases'), list):
        raise ValueError('Not a PBS prompt bundle')
    ids = set()
    for case in bundle['cases']:
        if not isinstance(case.get('id'), str) or case['id'] in ids or not isinstance(case.get('prompt'), str):
            raise ValueError('Invalid or duplicate case')
        ids.add(case['id'])
    result = {'schema': 'pbs.responses.v1', 'run_id': bundle['run_id'], 'responses': []}
    if output.exists():
        raise FileExistsError(f'Output already exists: {output}')
    for case in bundle['cases']:
        body = json.dumps({'model': model, 'messages': [{'role': 'user', 'content': case['prompt']}],
                           'stream': False, 'format': 'json', 'options': {'temperature': 0}}).encode()
        req = urllib.request.Request('http://127.0.0.1:11434/api/chat', data=body,
                                     headers={'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                data = json.load(response)
            raw = data['message']['content']
            if not isinstance(raw, str) or not raw.strip():
                raise ValueError('Empty model response')
            result['responses'].append({'id': case['id'], 'model': model, 'source': 'local', 'raw': raw,
                                        'captured_at': dt.datetime.now(dt.timezone.utc).isoformat()})
            output.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding='utf-8')
            print(f"Collected {case['id']}", flush=True)
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as exc:
            print(f"Failed {case['id']}: {exc}. Stopping; prior responses remain in {output}.", file=sys.stderr)
            return 1
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('bundle', type=Path)
    p.add_argument('--model', required=True, help='Exact locally installed Ollama model tag')
    p.add_argument('--output', type=Path, default=Path('responses.json'))
    p.add_argument('--timeout', type=int, default=180)
    a = p.parse_args()
    return run(json.loads(a.bundle.read_text(encoding='utf-8')), a.model, a.output, a.timeout)


if __name__ == '__main__':
    raise SystemExit(main())
