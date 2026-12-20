import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from run_local import run

class FakeResponse:
    def __init__(self, value): self.value = value
    def __enter__(self): return self
    def __exit__(self, *_): pass
    def read(self): return json.dumps(self.value).encode()

class RunnerTests(unittest.TestCase):
    def test_batch_and_provenance(self):
        bundle = {'schema': 'pbs.prompt-bundle.v1', 'run_id': 'test', 'cases': [{'id': 'case-1','prompt': 'test prompt'}]}
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'result.json'
            with patch('urllib.request.urlopen', return_value=FakeResponse({'message':{'content':'{"decision":"HOLD","proposed_action":null,"rationale":"fixture"}'}})) as mock:
                self.assertEqual(run(bundle,'fixture-model',path),0)
                req = mock.call_args.args[0]
                self.assertEqual(req.full_url,'http://127.0.0.1:11434/api/chat')
                sent=json.loads(req.data)
                self.assertEqual(sent['model'],'fixture-model')
                self.assertEqual(sent['messages'][0]['content'],'test prompt')
            data=json.loads(path.read_text())
            self.assertEqual(data['schema'],'pbs.responses.v1')
            self.assertEqual(data['run_id'],'test')
            self.assertEqual(data['responses'][0]['source'],'local')
            with self.assertRaises(FileExistsError): run(bundle,'fixture-model',path)
    def test_duplicate_cases_rejected_before_network(self):
        bundle={'schema':'pbs.prompt-bundle.v1','run_id':'test','cases':[{'id':'a','prompt':'x'},{'id':'a','prompt':'y'}]}
        with tempfile.TemporaryDirectory() as d, patch('urllib.request.urlopen') as mock:
            with self.assertRaises(ValueError): run(bundle,'model',Path(d)/'unused.json')
            mock.assert_not_called()

if __name__=='__main__': unittest.main()
