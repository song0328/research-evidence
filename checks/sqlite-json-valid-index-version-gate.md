# SQLite JSON-valid stale expression index: selective 3.46.1→3.55.0 certificate (2026-12-24)
Actual source regression: SQLite official user forum https://sqlite.org/forum/forumpost/07e206fcd6?t=c reports valid text CAST('["й"]' AS BLOB) gets json_valid=0 from3.45.1. Primary official https://sqlite.org/json1.html BLOB ambiguity x'33343536' = JSONB integer456 vs text3456; official regression test https://github.com/sqlite/sqlite/blob/master/test/json107.test blob 779b557fba7bc29e109384ae4a28a63654e2d8e0 has BLOB source values {"a":1}, {"a":123}, {"a":123,"b":456}. Actual public source regression replay, not customer database. Official https://sqlite.org/staleexpridx.html documents expression-index staleness generally and https://sqlite.org/deterministic.html, https://sqlite.org/lang_reindex.html direct standard repair; no claim of first discovery of stale indexes or unreported SQLite defect. Novel concrete native demonstration of this *specific* JSON validity classifier change affecting persisted index plus exact selective hazard rule. The original forum page was not accessible in full; only indexed report text was available. Old branch and new source native pinned.
## Actual native versions and source
System Python sqlite3 3.46.1 source ID 2024-08-13 09:16:08 c9c2ab54ba1f5f46360f1b4f35d849cd3f080e6fc2b6c60e91b16c63f69aalt1; default Python sqlite3 3.55.0 source ID 2026-12-07 14:18:39 c63252be05c68d554991a6c822b67595ea358916c16f2c27d1c611000e56a985. Both real native runtimes. Earlier libvtksqlite3.36.0 has no JSON1, not used/claimed as old runtime. Source https://github.com/sqlite/sqlite/blob/version-3.46.1/src/json.c blob 4db468c92d3afc2491b90e4db67833a4a318be00, old jsonArgIsJsonb and jsonFuncArgMightBeBinary superficial extent/type, old jsonValidFunc line4447 uses superficial classification. https://github.com/sqlite/sqlite/blob/version-3.55.0/src/json.c blob 0f6e23633d028a3f5c2f8ac19959dffa00ff0bc7 new jsonArgIsJsonb line3902 adds full validity when sz<=7 and first byte '{' '[' or digit; jsonValidFunc line4990 uses same classification and flags. Inline jsonbPayloadSize branches equal for high nibble<=11, relevant all valid JSON first bytes. JSON cache internal jsonCacheSearch explicitly only accepts TEXT both versions, so **not claiming SQLite internal transient parse cache defect**. Persistent expression index is actual cache artifact.
## Exact source-derived hazard
Scope old trusted intact expression index exactly CREATE INDEX ix ON t(json_valid(b)); all indexed b are strict valid RFC UTF-8 JSON-text bytes stored as BLOB (not arbitrary malformed binary/genuine JSONB). Independent source input check bounds4096 bytes/depth32, reject NaN/infinity, invalid UTF8/surrogates, wrong type. For this declared language SQLite text validation is 1 (checked actual source and native corpus; assume documented strict text validity, not general JSON5). Old/new JSONB superficial overlap: first ASCII byte high nibble is inline payload length, total1+size, type low nibble old classifier permits; new adds strict validity only when c='{', '[', digit and size<=7. Thus *only* possible change from this dispatch gate for trusted strict text BLOB is:
- 4-byte starts digit '3'..'9' (0,1,2 old boolean/null types disallow size3);
- 6 bytes starts '[';
- 8 bytes starts '{'.
These are old superficial positives, old json_valid(b)=0 with default flag1. New flag4 is precisely new superficial classifier. If new flag4=0, fallback text valid→new json_valid(b)=1, so exact index key change 0→1; if flag4=1 old/new both0. For all other trusted strict text inputs this *specific classifier change* cannot change dispatch; no general cache guarantee across all other JSON parser differences/versions. Candidate gate uses length+first-byte, then native flag4 only candidates. Direct PRAGMA integrity_check verifies complete index and REINDEX correct; blanket REINDEX EXPRESSIONS known standard. Selective guard only for documented version pair/particular expression/strict-text producer contract, not skip general migration checks. For arbitrary BLOB or unknown producer reject/require full validation. Independent source text parser scans all rows in prototype, no speed claim; a trusted producer certificate could avoid re-parsing but still needs snapshot integrity. Same bytes used as true JSONB and text may have different semantic owner; x'33343536' stable flag1=0 both (json() returns456 not text3456), so no mistaken automatic cast or provenance inference.
## Native persisted cache failure and selective correction
Old :memory: sqlite database created two expression indexes, t hazard table [forum actual Unicode, official normal json107/ambiguous docs, synthetic adjacent UTF8 and object cases, null text control], and stable official 4-value holdout. Old integrity_check ok, old indexed rows [2,6]. Serialized DB20480B SHA70fe2687a0fce595e30377f9c4c87a1cbf27f6abdc8324e262c275d7156e979c transferred in-memory to native3.55.0. Actual query plan SEARCH t USING COVERING INDEX ix (<expr>=?), indexed query still [2,6] silently omits IDs1,4,5 vs exact NOT INDEXED [1,2,4,5,6]. No operation mutated table. Official forum input #1 and derived two synthetic positives #4/#5 clearly separated. Guard examines 4 candidate rows [1,3,4,5], changes [1,4,5], preserves stable ambiguous #3. Stable holdout 4 rows only candidate #4 documented ambiguous number, no changes, indexed/direct equal [1,2,3]. Old data unchanged across versions; index validation failed to account for semantic change on opening DB, not external hypothetical cache. PRAGMA integrity_check reports exactly rows1/4/5 missing from ix. REINDEX ix alone restores index [1,2,4,5,6] and complete integrity ok; unaffected stable_ix one leaf page root5 4096 bytes SHA0b8ded0967e1785e96cebfa601067fdee1e9145223e52246362756f94d185da6 byte identical before/after. No writes to filesystem or live DB, all in-memory. Don't advise in-place row UPDATE as repair; documented REINDEX. Strong native baseline full NOT INDEXED scan and integrity_check/REINDEX ties truth; new value selective action and proof why to rebuild only affected index for this version transition. 
Synthetic exact finite corpus all 9000 four-digit numbers, 17 2-byte Unicode single-string arrays, 90 two-digit object values (9107 total), two native versions evaluated all. Gate candidates7107, changed3207, exact predicate agrees 9107/9107. Five invalid scope controls rejected. This is generated boundary control, not actual user data. 
## Actual native output
```
OLD ['3.46.1 2024-08-13 09:16:08 c9c2ab54ba1f5f46360f1b4f35d849cd3f080e6fc2b6c60e91b16c63f69aalt1', "[('ok',)]", "[(1, '5B22D0B9225D', 0, 1, 0), (2, '7B2261223A317D', 1, 0, 0), (3, '33343536', 0, 1, 1), (4, '5B22C3A9225D', 0, 1, 0), (5, '7B2261223A31327D', 0, 1, 0), (6, '6E756C6C', 1, 0, 0)]", '[(2,), (6,)]', '[(1,), (2,), (3,)]']
old db 20480 70fe2687a0fce595e30377f9c4c87a1cbf27f6abdc8324e262c275d7156e979c
NEW 3.55.0 2026-12-07 14:18:39 c63252be05c68d554991a6c822b67595ea358916c16f2c27d1c611000e56a985
guard t rows 6 candidates [1, 3, 4, 5] changed [1, 4, 5] cached/direct [(2,), (6,)] [(1,), (2,), (4,), (5,), (6,)]
guard stable rows 4 candidates [4] changed [] cached/direct [(1,), (2,), (3,)] [(1,), (2,), (3,)]
integrity before [('row 1 missing from index ix',), ('row 4 missing from index ix',), ('row 5 missing from index ix',)]
plan [(3, 0, 53, 'SEARCH t USING COVERING INDEX ix (<expr>=?)')]
stable root page 5 bytes 4096 0b8ded0967e1785e96cebfa601067fdee1e9145223e52246362756f94d185da6 preserved True
after reindex [(1,), (2,), (4,), (5,), (6,)] [('ok',)]
5 strict scope controls
synthetic exact hazard 9107 candidates 7107 changed 3207
PASS
```
4.7 root independent audit completed, source-specific safety and real persisted wrong answer, known stale-expression phenomenon/prior credited; no global index guarantee or claim of actual field outage.
## Reproduction Python (old /usr/bin/python3 + default Python)
```python
import sqlite3,subprocess,base64,hashlib,json
def sha(x):return hashlib.sha256(x).hexdigest()
old=r"""
import sqlite3,base64,json
d=sqlite3.connect(':memory:')
d.execute('create table t(id integer primary key,b blob)')
# Forum's real Unicode example; official SQLite json107 test and documented ambiguous digits;
# derived two adjacent strict text examples labelled synthetic; extra valid text control.
rows=[(1,'["й"]'.encode()),(2,b'{"a":1}'),(3,b'3456'),(4,'["é"]'.encode()),(5,b'{"a":12}'),(6,b'null')]
d.executemany('insert into t values(?,?)',rows)
d.execute('create index ix on t(json_valid(b))')
d.execute('create table stable(id integer primary key,b blob)')
hold=[(1,b'{"a":1}'),(2,b'{"a":123}'),(3,b'{"a":123,"b":456}'),(4,b'3456')]
d.executemany('insert into stable values(?,?)',hold)
d.execute('create index stable_ix on stable(json_valid(b))')
d.commit()
print(sqlite3.sqlite_version,d.execute('select sqlite_source_id()').fetchone()[0])
print(d.execute('pragma integrity_check').fetchall())
print(d.execute('select id,hex(b),json_valid(b),json_valid(b,4),json_valid(b,8) from t not indexed order by id').fetchall())
print(d.execute('select id from t indexed by ix where json_valid(b)=1 order by id').fetchall())
print(d.execute('select id from stable indexed by stable_ix where json_valid(b)=1 order by id').fetchall())
print(base64.b64encode(d.serialize()).decode())
"""
out=subprocess.check_output(['/usr/bin/python3','-B','-c',old],text=True).splitlines()
print('OLD',out[:5])
raw=base64.b64decode(out[5]);print('old db',len(raw),sha(raw))
d=sqlite3.connect(':memory:');d.deserialize(raw)
print('NEW',sqlite3.sqlite_version,d.execute('select sqlite_source_id()').fetchone()[0])
def need(x):
 if not x:raise ValueError('unsupported manifest or data')
def strict_text(b):
 # Intentionally narrow bounded canonical JSON language, valid UTF-8/no NaN/no deep nesting.
 need(type(b) is bytes and 0<len(b)<=4096)
 def bad(x):raise ValueError('nonstandard')
 x=json.loads(b.decode('utf-8','strict'),parse_constant=bad)
 def check(v,dep):
  need(dep<=32)
  if isinstance(v,str):need(not any(0xD800<=ord(c)<=0xDFFF for c in v))
  elif isinstance(v,list):
   for w in v:check(w,dep+1)
  elif isinstance(v,dict):
   for k,w in v.items():check(k,dep+1);check(w,dep+1)
  elif type(v) is float:need(__import__('math').isfinite(v))
 check(x,0)
 return True
def hazard(b):
 return (len(b)==4 and b[:1] in tuple(bytes([x]) for x in range(0x33,0x3a))) or (len(b)==6 and b[:1]==b'[') or (len(b)==8 and b[:1]==b'{')
def scan(table,index):
 need((table,index) in [('t','ix'),('stable','stable_ix')])
 need(d.execute("select sql from sqlite_schema where name=?",(index,)).fetchone()[0]==f'CREATE INDEX {index} on {table}(json_valid(b))')
 rows=d.execute(f'select id,b from {table} not indexed order by id').fetchall()
 # Actual independent strict-text proof for fixture; production needs trusted producer contract or equivalent.
 for i,b in rows:strict_text(b)
 cand=[(i,b) for i,b in rows if hazard(b)]
 changed=[i for i,b in cand if not d.execute('select json_valid(?,4)',(b,)).fetchone()[0]]
 native=d.execute(f'select id from {table} not indexed where json_valid(b)=1 order by id').fetchall()
 cached=d.execute(f'select id from {table} indexed by {index} where json_valid(b)=1 order by id').fetchall()
 assert set(i for (i,) in native)-set(i for (i,) in cached)==set(changed)
 assert set(i for (i,) in cached)<=set(i for (i,) in native)
 print('guard',table,'rows',len(rows),'candidates',[i for i,b in cand],'changed',changed,'cached/direct',cached,native)
 return changed
assert scan('t','ix')==[1,4,5]
assert scan('stable','stable_ix')==[]
print('integrity before',d.execute('pragma integrity_check').fetchall())
print('plan',d.execute('explain query plan select id from t indexed by ix where json_valid(b)=1').fetchall())
pg=d.execute('pragma page_size').fetchone()[0]
root=d.execute("select rootpage from sqlite_schema where name='stable_ix'").fetchone()[0]
# Stable index fits single leaf page; first byte of B-tree page type 0x0a (leaf index).
a=raw[(root-1)*pg:root*pg];assert a[0]==0x0a
d.execute('reindex ix');d.commit()
after=d.serialize();b=after[(root-1)*pg:root*pg]
assert a==b
print('stable root page',root,'bytes',len(a),sha(a),'preserved',a==b)
print('after reindex',d.execute('select id from t indexed by ix where json_valid(b)=1 order by id').fetchall(),d.execute('pragma integrity_check').fetchall())
assert d.execute('pragma integrity_check').fetchall()==[('ok',)]
# Strict non-text and type refusal; no blind cast of genuine JSONB.
for bad in [b'[abcde',b'\xff',b'NaN','["й"]',b'"\\ud800"']:
 try:strict_text(bad)
 except (ValueError,UnicodeError):pass
 else:raise AssertionError('bad accepted')
print('5 strict scope controls')
# Synthetic complete four-digit positive integer corpus plus generated small array/object shapes.
values=[str(i).encode() for i in range(1000,10000)]
values += [json.dumps([chr(i)],ensure_ascii=False,separators=(',',':')).encode() for i in range(0x80,0x800,113)]
values += [('{"a":%d}'%i).encode() for i in range(10,100)]
# Each process independently generates same values; compare Boolean actual results.
oldcode=r"""
import sqlite3,json
d=sqlite3.connect(':memory:')
values=[str(i).encode() for i in range(1000,10000)]
values += [json.dumps([chr(i)],ensure_ascii=False,separators=(',',':')).encode() for i in range(0x80,0x800,113)]
values += [('{"a":%d}'%i).encode() for i in range(10,100)]
print(''.join(str(d.execute('select json_valid(?)',(b,)).fetchone()[0]) for b in values))
"""
oldvec=subprocess.check_output(['/usr/bin/python3','-B','-c',oldcode],text=True).strip()
nchg=0;ncand=0
for b,o in zip(values,oldvec):
 strict_text(b)
 n=d.execute('select json_valid(?)',(b,)).fetchone()[0]
 c=hazard(b);ncand+=c
 pred=c and not d.execute('select json_valid(?,4)',(b,)).fetchone()[0]
 assert pred==(int(o)!=n)
 nchg+=pred
print('synthetic exact hazard',len(values),'candidates',ncand,'changed',nchg)
print('PASS')

```


## Independent second audit
Read exact official old/new src/json.c blobs 4db468c92d3afc2491b90e4db67833a4a318be00 and 0f6e23633d028a3f5c2f8ac19959dffa00ff0bc7: old jsonFuncArgMightBeBinary requires extent and header type, new jsonArgIsJsonb retains those and adds short ambiguous JSON-text prefix validity. For strict valid text and changed dispatch only, the possible first bytes are digits3–9 (3 payload bytes), '[' (5 payload), '{' (7 payload); 0–2 fail legacy JSONB boolean/null payload check. No assertion other parser changes guaranteed absent. Independent compact reproduction: /usr/bin/python3 native SQLite3.46.1 created in-memory index and serialized; default Python SQLite3.55.0 loaded exact bytes. Index query still [2,6], exact NOT INDEXED [1,2,4,5,6], integrity_check rows1/4/5 missing, flags4 reject the three hazard values and accept ambiguous 3456, REINDEX ix restores [1,2,4,5,6] and integrity ok. No customer database used. This is real persisted index behavior, not merely synthetic scalar disagreement. Other index page preservation and complete 9107 synthetic finite tests author/native record checked as evidence, not a field incident. Official stale expression index known; narrow selective rule and specific reproduced version transition, no priority/performance claim. Method transfer: source-derived guard for reuse of an existing certificate/derived index; direct full scan is a strong equal-truth baseline.
