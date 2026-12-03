"""Offline replay. Only the corpus transport adapter and the sealed cold verifier are imported."""
import argparse
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import sys

V1 = "3bc031133bd6c56d03ca0a15dd3dbea5575ff7b0584df78f7b590670ea8ecc36"
V2 = "025db6368d7ade4e53cbe15d41226b19786a0c06da9c4b78e678150fdc6bb79a"
AUTHORITY = "abc09260c9034708c747ee268f7c884780fc61d35bc688d75b27e48a3de93279"
COLD_FILES = {
    "STAGE1_SEAL.json": "c8212d7fc8eafbe1d0df356681615d8ce281f2e4124036cbb0afcfb7fd29b2bc",
    "stage1/verifier.py": "6d1c3d20110a8e54438e289dcb529922de4fabc392e7bea1fbddea46ecde207e",
    "stage1/codec.py": "34278b5256eccba9f372019d5feb5041a41c5438aa12a8d1e028553c91ac9ae0",
    "stage1/edwards.py": "090f9fa8fc67a906e53febe2353c303cb8e9888c95723b4f1de943861fdf65a8",
    "stage1/source/draft-pinto-cbap-1-01.txt": AUTHORITY,
    "stage2/differential.py": "739bd05643f46da085fbf9605b4e93bd46e1540c227718197c8adad2c309ce28",
    "stage2/differential-initial.json": "bb1d141b432b6e340c2e4fcbfe3dbc502ec2939749b0d864429d935c8e3eacf0",
    "stage2/differential-optimized.json": "6a1176d02edfd10759769c5b096da9423ba03ce292952d89ad67360cd2ed50d8",
}
NEW_ID = "b6-p07-duplicate-matching-malformed-key"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(data):
    return sha256(data).hexdigest()

def git_oid(kind, data):
    return sha1(kind + b" " + str(len(data)).encode() + b"\0" + data).digest()

def tree_oid(folder):
    entries = []
    for path in folder.iterdir():
        require(not path.is_symlink(), "symlink in corpus")
        name = path.name.encode()
        if path.is_dir():
            entries.append((name+b"/", b"40000 "+name+b"\0"+tree_oid(path)))
        else:
            entries.append((name, b"100644 "+name+b"\0"+git_oid(b"blob", path.read_bytes())))
    return git_oid(b"tree", b"".join(row for _, row in sorted(entries)))

def inventory(base, pin, count):
    sums = (base/"SHA256SUMS").read_bytes()
    require(digest(sums) == pin, "inventory SHA-256")
    files = {path.relative_to(base).as_posix(): digest(path.read_bytes())
             for segment in ("artifacts","contexts","manifests") for path in (base/segment).iterdir()}
    records = [line.split("  ",1) for line in sums.decode().splitlines()]
    require(len(records) == count and len(files) == count, "inventory cardinality")
    require({path: h for h,path in records} == files, "inventory contents")
    return files

def main():
    parser = argparse.ArgumentParser()
    for arg in ("upstream","cold","out"):
        parser.add_argument("--"+arg, type=Path, required=True)
    p = parser.parse_args()
    cold = p.cold.resolve()
    for path, want in COLD_FILES.items():
        require(digest((cold/path).read_bytes()) == want, "frozen input: "+path)
    seal = json.loads((cold/"STAGE1_SEAL.json").read_bytes())
    for path, want in COLD_FILES.items():
        if path.startswith("stage1/"):
            require(seal["files"][path[7:]] == want, "stage-1 seal")
    sys.path.insert(0,str(cold/"stage2"))
    import differential
    for module, path in {"differential":"stage2/differential.py", "verifier":"stage1/verifier.py",
                         "codec":"stage1/codec.py", "edwards":"stage1/edwards.py"}.items():
        require(Path(sys.modules[module].__file__).resolve()==cold/path, "import path: "+module)
    folder = p.upstream.resolve()/"vectors"
    v1,v2 = [folder/("cbap1-01-negative-"+v) for v in ("v1","v2")]
    reference = cold/"stage2/upstream"
    trees = {k:tree_oid(v).hex() for k,v in (("v1",v1),("v2",v2),("cold_copy",reference))}
    require(trees == dict(v1="a17071d75f9c0643dcf2e013c1f998621c277de2",v2="7091b65b613823cde755d1b1c10ced4eceecb64f",cold_copy="2fa41180d4932b221c220063519423f80380737f"), "Git tree mismatch")
    old, new = inventory(v1,V1,555), inventory(v2,V2,558)
    require(inventory(reference,V1,555)==old, "cold stage-2 inventory")
    for name in old:
        require((reference/name).read_bytes()==(v1/name).read_bytes()==(v2/name).read_bytes(), "changed v1 bytes: "+name)
    additions = sorted(set(new)-set(old))
    require(additions == sorted([f"artifacts/{NEW_ID}.cbor",f"contexts/{NEW_ID}.json",f"manifests/{NEW_ID}.json"]), "v2 delta")
    rows = []
    for path in sorted((v2/"manifests").glob("*.json")):
        meta = json.loads(path.read_bytes())
        i = meta["vector_id"]
        require(path.stem==i and meta["authority_sha256"]==AUTHORITY, "manifest identity")
        for key, suffix, part in [("artifact","cbor","artifacts"),("verification_context","json","contexts")]:
            require(meta[key]==f"../{part}/{i}.{suffix}", "manifest path")
        artifact = (v2/"artifacts"/(i+".cbor")).read_bytes()
        context = (v2/"contexts"/(i+".json")).read_bytes()
        require(digest(artifact)==meta["sha256"] and digest(context)==meta["verification_context_sha256"], "pair binding")
        c = {k:differential.represent(v) for k,v in json.loads(context).items()}
        actual = differential.verify(raw=artifact,verification_time=c.get("verification_time", differential.MISSING),
            expected_atp=c.get("authorization_trust_profile_id",differential.MISSING),trust=c.get("trust_set",differential.MISSING))
        expected = meta["expected_result"]
        match = json.dumps(expected,sort_keys=True)==json.dumps(actual,sort_keys=True) and len(expected)==17
        rows.append(dict(id=i, case_class=meta["class"], artifact=meta["sha256"], context=meta["verification_context_sha256"],
            expected=expected, actual=actual, match=match))
    added = next(row for row in rows if row["id"]==NEW_ID)
    require(added["expected"]["reasons"]==["cpo_invalid"], "unexpected published reason")
    inherited = {r["id"]: r["actual"] for r in rows if r["id"] != NEW_ID}
    for mode in ("initial", "optimized"):
        past = json.loads((cold/"stage2"/f"differential-{mode}.json").read_bytes())["rows"]
        require(len(past)==185 and all(r["match"] and r["error"] is None for r in past), "historical baseline")
        require({r["id"]:r["actual"] for r in past} == inherited, "historical result changed")
    summary = dict(ids=len(rows), matched=sum(r["match"] for r in rows), shared_v1_files=len(old),
        historical_outputs_matched=len(inherited),
        v1_ids=sum(r["id"]!=NEW_ID for r in rows), classes=dict(Counter(r["case_class"] for r in rows)),
        unique_pairs=len({(r["artifact"],r["context"]) for r in rows}),
        unique_artifacts=len({r["artifact"] for r in rows}), unique_contexts=len({r["context"] for r in rows}))
    result = dict(classification="post-disclosure validation", upstream="382d63c43cfd2e66bad54bd819f333a4189cdcd0",
        cold="0e42b2bb0eaa5c468d550906e3b43bee28de09b0", frozen_hashes=COLD_FILES,
        git_trees=trees, inventories=dict(v1=V1,v2=V2), additions=additions, summary=summary, rows=rows)
    p.out.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps(summary,sort_keys=True))
    require(summary["matched"]==summary["ids"]==186, "differential mismatch; see output")
if __name__=="__main__":
    main()
