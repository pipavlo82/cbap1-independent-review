import json,hashlib,collections
from pathlib import Path
R=Path(__file__).resolve().parents[1];A=R/'audit'
own=json.loads((R/'stage1/own-vectors.json').read_bytes());matrix=json.loads((R/'stage1/NORMATIVE_MATRIX.json').read_bytes());byname={x['name']:(i,x) for i,x in enumerate(own)}
norm=json.loads((R/'audit/AUTHOR_VECTOR_INDEX.json').read_bytes())['vectors'];probes=json.loads((A/'results/healthy.json').read_bytes());probeids={x['id'] for x in probes['rows']}
reasonlist='verification_time_invalid local_input_invalid outer_encoding_invalid bundle_schema_invalid policy_set_invalid cpo_invalid forum_acceptance_invalid authorization_invalid executor_verification_invalid execution_record_invalid cpo_binding_mismatch acceptance_binding_mismatch action_digest_mismatch profile_binding_mismatch authorization_projection_mismatch forum_terms_mismatch authorization_digest_mismatch executor_verification_mismatch execution_record_mismatch executor_ordering_invalid filing_deadline_overflow filing_horizon_invalid'.split()
mapping={}
for i,reason in enumerate(reasonlist,1):mapping[f'B{i:02}']=[x['name'] for x in own if x['expected']['reasons']==[reason]]
mapping.update({
 'P01':[], 'P02':['short-signature-before-trust'], 'P03':['deprecated-alg','cpo-protected-trailing'], 'P04':['cpo-payload-trailing'], 'P05':['effect-vocabulary'], 'P06':['wrong-protected-kid'], 'P07':['empty-trust','duplicate-malformed-key-entry','local-null-key-present'], 'P08':['bad-signature-2','S-equals-L','R-identity','R-noncanonical','bad-key-point-edffffff','bad-key-point-01000000'],
 'E01':['nonshortest'],'E02':[],'E03':['bad-time-True','bad-time-False','outer-simple-valid-schema-invalid'],'E04':[],'E05':['duplicate-keys'],'E06':['outer-simple-valid-schema-invalid'],'E07':[],'E08':[],'E09':[],'E10':['utf8-limit-4096','utf8-limit-4097'],'E11':[],'E12':['truncated-length'],'E13':[],'E14':['cpo-digest','acceptance-digest','action-bytes','forum-projection','authorization-digest','execution-binding'],
 'S01':['effect-vocabulary'],'S02':[],'S03':[],'S04':[],'S05':[],'S06':[],'S07':['unknown-member','empty-policy'],'S08':['effect-vocabulary','zero-duration'],'S09':['positive','different-nonces'],
 'U01':['uri-0','uri-7','uri-8'],'U02':['uri-9','uri-17','uri-20'],'U03':['uri-1','uri-2','uri-3','uri-10','uri-11','uri-12','uri-13','uri-14','uri-15'],'U04':['uri-6','uri-16','uri-21','uri-22'],'U05':['uri-4','uri-5','uri-18','uri-19','uri-20','IPvFuture-uppercase-V'],'U06':[],
 'T01':['abp','opaque-atp','bad-atp'],'T02':['empty-trust','unknown-local-role'],'T03':['local-null-key-present','duplicate-malformed-key-entry'],'T04':['duplicate-key-metadata-ignored'],'T05':['forum-no-authorization','forum-wildcard'],'T06':['different-executors','same-key-all-roles-placeholder'],'T07':[],
 'R01':[x['name'] for x in own],'R02':['bad-time-True','bad-atp','short-signature-before-trust'],'R03':['bad-signature-2','cpo-protected-trailing','ev-action'],'R04':['forum-projection','authorization-digest','ev-cpo-binding','execution-binding','time-order'],'R05':['forum-horizon','cpo-horizon','access-horizon'],'R06':[x['name'] for x in own],'R07':['same-key-all-roles-placeholder','different-executors','not-open'],'R08':[],
 'D01':[],'D02':[],'D03':[],'D04':[],'D05':[]})
new={
 'B01':['B1-before-parse'],'B02':['B2-before-parse','trust-over64-positive','trust-over64-last-duplicate'],'B03':['bundle-max-before-parse','outer-tag'],
 'P01':['tag18','tag18-long','missing-tag','nested-tag','wrong-tag','signed-depth-31','signed-depth-32'],'P08':['A-identity','A-order2','R-identity-equation-valid'],
 'E01':['integer-short','integer-long','bstr-long-length','tstr-long-length','tag18-long'],'E02':['array64','array65','indefinite-array','indefinite-map'],'E03':['bool-distinct-key'],'E04':['core-map-order']+['key-permutation-'+str(i) for i in range(24)],'E05':['duplicate-map'],'E06':['false','null','float','undefined'],'E07':['bad-UTF8','unicode-not-normalized'],'E08':['outer-tag','tag18','missing-tag','nested-tag','wrong-tag'],'E09':['array-depth-32','array-depth-33','signed-depth-31','signed-depth-32'],'E10':['max-bstr','over-bstr','max-utf8-bytes','over-utf8-bytes'],'E11':['bundle-max-before-parse'],'E12':['huge-array-count','huge-string-length'],'E13':['trailing'],'U06':['forum-default-port-distinct','forum-case-distinct'],'T07':['trust-over64-positive','trust-over64-last-duplicate'],'T05':['forum-default-port-distinct','forum-case-distinct'],'R02':['B1-before-parse','B2-before-parse']}
assert len(matrix)==79 and set(mapping)=={r['id'] for r in matrix}
out=[]
for row in matrix:
 id=row['id'];names=mapping[id]
 for n in names:assert n in byname,n
 for n in new.get(id,[]):assert n in probeids,n
 refs=[dict(name=n,json_index=byname[n][0],case_sha256=hashlib.sha256(json.dumps(byname[n][1],sort_keys=True,separators=(',',':')).encode()).hexdigest()) for n in names]
 status='PARTIAL_COLD_CASES' if names else 'NO_DIRECT_COLD_VECTOR'
 scope='Grouped row: listed witnesses exercise selected predicates, not complete clause coverage.'
 if id.startswith('D'):status='DEPLOYMENT_NOT_EXECUTED';scope='Application/deployment obligation; offline verifier tests cannot establish operational compliance.'
 if id in ['R07','R08']:status='SCOPE_REVIEW_ONLY';scope='Output tests constrain fields, not human/operator independence or application integration behavior.'
 if id in ['E04','E13']:
  scope+=' Original normal/-O controls include core_lex_order; re-encoding first-failure is unreachable when earlier gates pass. Internal ordering is not established by output agreement.'
 if id=='T07':scope+=' New >64 tests demonstrate no generic-64 trust ceiling; operational exhaustion handling remains untested.'
 if id in ['S02','S03','S04','S05','S06']:scope+=' Positive fixtures instantiate this schema, but no dedicated cold malformed-schema case covers this grouped row.'
 author=[]
 if id.startswith('B'):
  author=[v['id'] for v in norm if v.get('target') and str(v['target']).startswith('B'+str(int(id[1:]))+'.')]
 out.append(dict(**row,cold_status=status,cold_vector_refs=refs,post_exposure_audit_tests=new.get(id,[]),author_vector_refs=author,scope_limit=scope))
counts=dict(collections.Counter(x['cold_status'] for x in out));summary=dict(rows=len(out),counts=counts,all_rows_accounted_for=True,all79_independently_tested=False,coverage_claim='TRACEABILITY_AUDITED_WITH_GAPS',timing='New audit probes are post-exposure, not additions to the frozen95 cold set')
(A/'TRACEABILITY.json').write_text(json.dumps(dict(summary=summary,rows=out),indent=2)+'\n',encoding='utf-8',newline='\n')
md=['# Audit of all 79 grouped requirement rows','',str(summary),'','The original matrix is not an atomic/exhaustive specification inventory. A row reference is not proof that every clause was tested. No final independence classification is assigned.','', '|ID|Cold evidence|Post-exposure audit evidence|Status|','|---|---|---|---|']
for r in out:
 names=[x['name'] for x in r['cold_vector_refs']];cold=', '.join(names) if len(names)<12 else f"{len(names)} exact IDs/hashes listed in TRACEABILITY.json"
 md.append('|'+ '|'.join([r['id'],cold or 'none',', '.join(r['post_exposure_audit_tests']) or 'none',r['cold_status']])+'|')
(A/'TRACEABILITY.md').write_text('\n'.join(md)+'\n',encoding='utf-8',newline='\n');print(summary)
