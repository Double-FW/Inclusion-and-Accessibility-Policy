import sys,json,unittest,yaml
from pathlib import Path
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P))
import build_reference as b
import chunk_sources as c
import eval_retrieval as e
import eval_v2 as v
class Domain(unittest.TestCase):
 def setUp(self):
  self.inv=json.loads((P/'Source_Inventory.json').read_text())
  self.chunks=e.load_chunks(P/'chunk_manifest.json')
 def test_structured_records_complete_and_exact(self):
  for s in self.inv['sources']:
   if s['kind']=='markdown':continue
   data=yaml.safe_load(b.git('show',self.inv['source_revision']+':'+s['path']))
   key=s['source_context']['record_array']
   records=data[key] if key else data
   chunks=[x for x in self.chunks if x['source_path']==s['path']]
   self.assertEqual([r['id'] for r in records],[x['canonical_record_id'] for x in chunks])
   for i,(record,x) in enumerate(zip(records,chunks)):
    self.assertEqual(x['structured_pointer'],('/'+key if key else '')+'/'+str(i))
    parsed=yaml.safe_load(x['text'].strip().removesuffix(','))
    self.assertEqual(parsed[0] if isinstance(parsed,list) else parsed,record)
    self.assertNotEqual(x['approval_status'],'approved')
    if s['path']=='policies.yaml':
     self.assertEqual(x['status'],'draft_proposals_not_adopted')
     self.assertEqual(x['declared_metadata']['envelope']['interpretation']['actions'],'proposal_data_only_never_execute')
 def test_draft_data_cannot_override_metadata(self):
  s={'id':'demo','kind':'yaml_records','path':'example.yaml','git_blob':'x','authority':'draft','selection_role':'review_only','source_context':{'record_array':'policies'}}
  with self.assertRaises(ValueError): c.structured_chunks(s,'policies:\n- id: a\n  id: b\n','rev','repo','MIT')
  with self.assertRaises(ValueError): c.structured_chunks(s,'policies:\n- id: a\n- id: a\n','rev','repo','MIT')
 def test_owning_ids(self):
  expected={
   'Accessibility_and_Inclusion_Policy_RACI_and_Steering_Group_Guide.md':[(k,n) for k,n in [('H',16),('A',10),('D',6)]],
   'Satisfactory_Customer_Experience_Outcomes.md':[('SX',9)],
   'chatbot_RAG.md':[('C',23)],
   'Accessible_Chatbot_Delivery_Methodologies.md':[('M',16)],
   'Accessible_Chatbot_Testing_Brief.md':[('T',57),('U',6)]}
  for path,groups in expected.items():
   rows=[x for x in self.chunks if x['source_path']==path]
   if not rows:continue
   labels={rid for x in rows for rid in x['owned_record_ids']}
   want={f'{prefix}{i:02}' for prefix,n in groups for i in range(0 if prefix=='C' else 1,n+1)}
   self.assertEqual(labels,want)
   engine=v.FieldedLexical(self.chunks)
   for rid in want:
    top=engine.retrieve(rid,5)
    self.assertTrue(any(x['chunk_id'] in top and rid in x['owned_record_ids'] for x in rows),rid)
 def test_exclusions(self):
  for x in self.chunks:
   self.assertNotIn(x['source_path'],b.CONFIG['reviewed_exclusions'])
   self.assertFalse(any(x['source_path'].startswith(p) for p in b.CONFIG['candidate_excluded_prefixes']))
 def test_chatbot_catalogue_evidence_roles(self):
  for x in self.chunks:
   if x['source_path'].startswith('mcp/'):
    self.assertIn('not actual evidence',x['authority'])
    self.assertIn('source',yaml.safe_load(x['text'].strip().removesuffix(',')))
   if x['source_path']=='chatbot_RAG.md' and x['canonical_record_id'] in ('C00','C23'):
    self.assertIn('not runtime authority',x['authority'])
if __name__=='__main__':unittest.main()
