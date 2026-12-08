"""Shareable export of the LLM-tagged chronicle passages (for external readers). v0.1, 2026-12-08.
Source text = NDL OCR of public-domain printed editions; no Shiryohensanjo diary hits included."""
import csv,json,collections
P='/mnt/project-files/terms/'
H={json.loads(l)['eid']:json.loads(l) for l in open(P+'step7/term_hits.jsonl')}
M=sorted([json.loads(l) for l in open(P+'step10/tags_merged_v0.1.jsonl')],key=lambda m:(m['year'],m['eid']))
issues={'991095-02343':'Type should be outbreak (飢渴疫病), not personal illness',
'991095-02331':'Type should be outbreak (水旱疾疫之災不絕), not forecast',
'991096-01157':'Year should be 961 (応和1.4.23), not 960',
'991096-01692':'Year should be 1044 (長久五年); OCR 孩歿殊蹙 = 疾疫殊盛',
'991104-00406':'Year should be 1044 (era change 依疾疫旱魃)',
'991104-01143':'Year should be 1132, not 1131',
'991104-01136':'Year should be 1132 (天承二→長承 依疾疫), not 1130',
'991111-03834':'Year should be 1225 (嘉禄1.5.22), not 1224'}
out=[]
for m in M:
  h=H[m['eid']]; t=h['text']; note=issues.get(m['eid'],'')
  if m['source']=='類聚国史' and m['year']==740 and '豌豆瘡' in t: note='Entry merges two items; the 豌豆瘡 passage is the 735 (天平七年) entry'
  if m['source']=='類聚国史' and m['year']==785 and '豌豆瘡' in t: note='Entry merges two items; the 豌豆瘡 passage is the 790 (延暦九年) entry'
  out.append({'record_id':m['eid'],'year_ce':m['year'],'source':m['source'],'ndl_pid':h['pid'],'ndl_frame':h['frame'],
   'passage_ocr_verbatim':t,'illness_words':' '.join(m['disease_words'] or []),
   'record_type_draft':m['kind'] or 'runs_disagree','type_evidence_verbatim':m['kind_evidence'],
   'refers_to_other_year_offset':m['refers_to_year_offset'],'extent_draft':m['extent'],'deaths_mentioned_draft':m['deaths'],
   'severity_draft_0to3':m['severity'],'cited_source':m['cited_source'],'english_gloss_machine':m['gloss_A'],'known_issue_checked':note})
f=P+'deliver/honjo/japan_epidemic_passages_698-1467_v0.1.csv'
with open(f,'w',newline='',encoding='utf-8-sig') as fh:
  w=csv.DictWriter(fh,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print('rows',len(out),'unique ids',len({o['record_id'] for o in out}),'issues',sum(1 for o in out if o['known_issue_checked']))
print(collections.Counter(o['record_type_draft'] for o in out))
print(sorted(collections.Counter(o['year_ce']//100*100 for o in out).items()))
print(collections.Counter(o['source'] for o in out))
