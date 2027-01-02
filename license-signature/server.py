#!/usr/bin/env python3
"""Sovereignty License 2.2.3 clickwrap signer: NIST FIPS 205 SLH-DSA + Merkle log."""
from __future__ import annotations
import argparse, base64, hashlib, json, os, re, sys, threading, time, uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
ROOT=Path(__file__).resolve().parent.parent
BASE_PATH=ROOT/"LICENSES"/"SOVEREIGNTY-LICENSE-2.2.2.md"
AMENDMENT_PATH=ROOT/"LICENSES"/"SOVEREIGNTY-LICENSE-2.2.3-AMENDMENT.md"
APP_PATH=Path(__file__).resolve().parent/"index.html"
DATA_DIR=Path(os.environ.get("LICENSE_SIGNER_DATA_DIR",ROOT/"data"/"license-signature"))
KEY_DIR=Path(os.environ.get("LICENSE_SIGNER_KEY_DIR",DATA_DIR/"keys"))
PRIVATE_KEY_PATH=KEY_DIR/"slh-dsa-256f.private"
PUBLIC_KEY_PATH=KEY_DIR/"slh-dsa-256f.public"
KEY_META_PATH=KEY_DIR/"key-metadata.json"
RECEIPTS_PATH=DATA_DIR/"acceptance-receipts.jsonl"
CHECKPOINTS_PATH=DATA_DIR/"merkle-checkpoints.jsonl"
ALGORITHM="SLH_DSA_PURE_SHA2_256F"; STANDARD="NIST FIPS 205"
ASSENT_TEXT=("I have reviewed Sovereignty License 2.2.2 and its version 2.2.3 amendment, "
             "and I agree to be bound by the terms applicable to me.")
MAX_BODY=1024*1024
_write_lock=threading.Lock(); _rate_lock=threading.Lock(); _rate_events:dict[str,list[float]]={}

def canonical(value:Any)->bytes:
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def sha3(data:bytes)->bytes: return hashlib.sha3_512(data).digest()
def hex_sha3(data:bytes)->str: return sha3(data).hex()
def utc_now()->str: return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00","Z")

def license_bundle()->dict[str,Any]:
    if not BASE_PATH.is_file() or not AMENDMENT_PATH.is_file():
        raise RuntimeError("Exact base license and version 2.2.3 amendment must both be present.")
    base,amendment=BASE_PATH.read_bytes(),AMENDMENT_PATH.read_bytes()
    bundle=(b"SOVEREIGNTY-LICENSE-BUNDLE/1\x00"+len(base).to_bytes(8,"big")+base+
            len(amendment).to_bytes(8,"big")+amendment)
    return {"version":"2.2.3","digest_algorithm":"SHA3-512","bundle_digest":hex_sha3(bundle),
      "bundle_byte_length":len(bundle),"documents":[
       {"path":"LICENSES/SOVEREIGNTY-LICENSE-2.2.2.md","version":"2.2.2","digest_sha3_512":hex_sha3(base),"byte_length":len(base),"text":base.decode("utf-8")},
       {"path":"LICENSES/SOVEREIGNTY-LICENSE-2.2.3-AMENDMENT.md","version":"2.2.3","digest_sha3_512":hex_sha3(amendment),"byte_length":len(amendment),"text":amendment.decode("utf-8")}]}

def oqs_module():
    try: import oqs
    except Exception as exc:
        raise RuntimeError("liboqs-python/liboqs unavailable. Run license-signature/install.sh; no classical or digest-only fallback.") from exc
    if ALGORITHM not in oqs.get_enabled_sig_mechanisms():
        raise RuntimeError(f"{ALGORITHM} is not enabled. Rebuild liboqs with OQS_ALGS_ENABLED=STD.")
    return oqs

def ensure_private_dir()->None:
    KEY_DIR.mkdir(parents=True,exist_ok=True,mode=0o700); DATA_DIR.mkdir(parents=True,exist_ok=True,mode=0o700)
    for d in (KEY_DIR,DATA_DIR):
        try:d.chmod(0o700)
        except OSError:pass

def atomic_write(path:Path,data:bytes,mode:int=0o600)->None:
    ensure_private_dir(); temp=path.with_name(path.name+".tmp-"+uuid.uuid4().hex)
    fd=os.open(str(temp),os.O_WRONLY|os.O_CREAT|os.O_EXCL,mode)
    try:
        with os.fdopen(fd,"wb") as stream: stream.write(data); stream.flush(); os.fsync(stream.fileno())
        os.replace(temp,path)
        try:path.chmod(mode)
        except OSError:pass
    finally:
        try:temp.unlink()
        except FileNotFoundError:pass

def key_record()->dict[str,Any]:
    if not PRIVATE_KEY_PATH.is_file() or not PUBLIC_KEY_PATH.is_file() or not KEY_META_PATH.is_file():
        raise RuntimeError("Signing key not provisioned. Run: npm run license:keygen")
    public_key=PUBLIC_KEY_PATH.read_bytes(); meta=json.loads(KEY_META_PATH.read_text("utf-8")); fp=hex_sha3(public_key)
    if meta.get("algorithm")!=ALGORITHM or meta.get("public_key_sha3_512")!=fp:
        raise RuntimeError("Pinned public-key metadata mismatch.")
    return {"algorithm":ALGORITHM,"standard":STANDARD,"key_id":fp,
            "public_key_b64":base64.b64encode(public_key).decode("ascii"),"public_key_sha3_512":fp}

def generate_keypair()->dict[str,Any]:
    ensure_private_dir()
    if PRIVATE_KEY_PATH.exists() or PUBLIC_KEY_PATH.exists() or KEY_META_PATH.exists():
        raise RuntimeError("Signing key already exists. Refusing to overwrite or rotate.")
    oqs=oqs_module()
    with oqs.Signature(ALGORITHM) as signer:
        public_key=signer.generate_keypair(); private_key=signer.export_secret_key()
    fp=hex_sha3(public_key)
    meta={"schema":"sovereignty-pqc-key-metadata/v1","algorithm":ALGORITHM,"standard":STANDARD,
      "construction":"FORS + WOTS+ + XMSS Merkle hypertree (SLH-DSA)","public_key_sha3_512":fp,
      "generated_at":utc_now(),"private_key_permissions":"0600"}
    atomic_write(PRIVATE_KEY_PATH,private_key,0o600); atomic_write(PUBLIC_KEY_PATH,public_key,0o644)
    atomic_write(KEY_META_PATH,canonical(meta)+b"\n",0o600)
    return {"algorithm":ALGORITHM,"key_id":fp,"public_key_path":str(PUBLIC_KEY_PATH),
            "private_key_path":str(PRIVATE_KEY_PATH),"private_key_exported":False}

def sign_bytes(message:bytes)->bytes:
    if not PRIVATE_KEY_PATH.is_file(): raise RuntimeError("Private signing key absent; run npm run license:keygen.")
    if os.name=="posix" and (PRIVATE_KEY_PATH.stat().st_mode&0o077):
        raise RuntimeError("Private signing key permissions exceed 0600; refusing to sign.")
    oqs=oqs_module()
    with oqs.Signature(ALGORITHM,secret_key=PRIVATE_KEY_PATH.read_bytes()) as signer:return signer.sign(message)
def verify_bytes(message:bytes,signature:bytes,public_key:bytes)->bool:
    oqs=oqs_module()
    with oqs.Signature(ALGORITHM) as verifier:return bool(verifier.verify(message,signature,public_key))

def append_jsonl(path:Path,value:dict[str,Any])->None:
    ensure_private_dir(); fd=os.open(str(path),os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
    try:
        with os.fdopen(fd,"ab",closefd=False) as stream:
            stream.write(canonical(value)+b"\n");stream.flush();os.fsync(stream.fileno())
    finally:os.close(fd)
def read_jsonl(path:Path)->list[dict[str,Any]]:
    if not path.exists():return []
    rows=[]
    with path.open("rb") as stream:
        for n,line in enumerate(stream,1):
            if not line.strip():continue
            try:value=json.loads(line)
            except Exception as exc:raise RuntimeError(f"Append-only ledger malformed at line {n}.") from exc
            if not isinstance(value,dict):raise RuntimeError(f"Ledger row {n} is not an object.")
            rows.append(value)
    return rows

def merkle_leaf(receipt:dict[str,Any])->bytes:
    return sha3(b"\x00SOVEREIGNTY-LICENSE-RECEIPT/1\x00"+canonical(receipt))
def merkle_levels(leaves:list[bytes])->list[list[bytes]]:
    if not leaves:return []
    levels=[leaves[:]]
    while len(levels[-1])>1:
        current=levels[-1]; nxt=[]
        for i in range(0,len(current),2):
            left=current[i];right=current[i+1] if i+1<len(current) else left
            nxt.append(sha3(b"\x01"+left+right))
        levels.append(nxt)
    return levels
def merkle_proof(levels:list[list[bytes]],index:int)->list[dict[str,str]]:
    proof=[];pos=index
    for level in levels[:-1]:
        sibling_index=pos^1;sibling=level[sibling_index] if sibling_index<len(level) else level[pos]
        proof.append({"side":"left" if sibling_index<pos else "right","hash_sha3_512":sibling.hex()});pos//=2
    return proof
def verify_merkle_proof(leaf:bytes,index:int,proof:list[dict[str,str]],expected_root:str)->bool:
    current=leaf;pos=index
    for item in proof:
        sibling=bytes.fromhex(item["hash_sha3_512"])
        if item["side"]=="left":current=sha3(b"\x01"+sibling+current)
        elif item["side"]=="right":current=sha3(b"\x01"+current+sibling)
        else:return False
        pos//=2
    return current.hex()==expected_root

def accept_license(body:dict[str,Any])->dict[str,Any]:
    if body.get("accepted") is not True:raise ValueError("Affirmative acceptance is required.")
    name=str(body.get("acceptor_name","")).strip();email=str(body.get("acceptor_email","")).strip()
    if not name or len(name)>200:raise ValueError("Enter accepting party name (1–200 characters).")
    if len(email)>254 or (email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+",email)):
        raise ValueError("Email address is invalid.")
    event_id=str(body.get("event_id",""))
    try:uuid.UUID(event_id)
    except Exception as exc:raise ValueError("Valid unique event ID required.") from exc
    with _write_lock:
        bundle=license_bundle()
        if body.get("license_bundle_digest")!=bundle["bundle_digest"]:
            raise ValueError("Displayed license changed. Reload and review the current version.")
        existing=read_jsonl(RECEIPTS_PATH)
        if any(row.get("payload",{}).get("event_id")==event_id for row in existing):raise ValueError("Duplicate acceptance event ID.")
        key=key_record()
        payload={"schema":"sovereignty-license-acceptance/v1","event_id":event_id,
          "event_type":"LICENSE_ACCEPTED","created_at_utc":utc_now(),
          "license":{"name":"SOVEREIGNTY LICENSE","version":"2.2.3","bundle_digest_algorithm":"SHA3-512",
            "bundle_digest":bundle["bundle_digest"],
            "documents":[{k:doc[k] for k in ("path","version","digest_sha3_512","byte_length")} for doc in bundle["documents"]]},
          "acceptor":{"display_name":name,"email":email or None,"identity_assurance":"SELF_ASSERTED_UNVERIFIED"},
          "assent":{"action":"CLICKWRAP_ACCEPT","affirmative":True,"statement":ASSENT_TEXT},
          "signature_profile":{"algorithm":ALGORITHM,"standard":STANDARD,
            "construction":"Stateless hash-based signature using FORS and an XMSS/WOTS+ Merkle hypertree.","key_id":key["key_id"]}}
        signature=sign_bytes(canonical(payload))
        if not verify_bytes(canonical(payload),signature,PUBLIC_KEY_PATH.read_bytes()):
            raise RuntimeError("SLH-DSA self-verification failed; receipt was not committed.")
        receipt={"payload":payload,"signature":{"algorithm":ALGORITHM,"encoding":"base64",
          "value":base64.b64encode(signature).decode("ascii")}}
        prospective_receipts=existing+[receipt]
        leaves=[merkle_leaf(row) for row in prospective_receipts];levels=merkle_levels(leaves)
        root=levels[-1][0].hex();index=len(leaves)-1;prior=read_jsonl(CHECKPOINTS_PATH)
        cp_payload={"schema":"sovereignty-license-merkle-checkpoint/v1","tree_size":len(leaves),
          "root_algorithm":"SHA3-512","root_hash":root,"last_event_id":event_id,"created_at_utc":utc_now(),
          "previous_checkpoint_root":prior[-1]["payload"]["root_hash"] if prior else None}
        cp_sig=sign_bytes(canonical(cp_payload))
        if not verify_bytes(canonical(cp_payload),cp_sig,PUBLIC_KEY_PATH.read_bytes()):
            raise RuntimeError("SLH-DSA checkpoint self-verification failed; receipt was not committed.")
        checkpoint={"payload":cp_payload,"signature":{"algorithm":ALGORITHM,"value":base64.b64encode(cp_sig).decode("ascii")}}
        # Both signatures are verified before either append is attempted.
        append_jsonl(RECEIPTS_PATH,receipt)
        append_jsonl(CHECKPOINTS_PATH,checkpoint)
        return {"receipt":receipt,"merkle":{"leaf_hash_sha3_512":leaves[index].hex(),"leaf_index":index,
          "tree_size":len(leaves),"root_hash_sha3_512":root,"proof":merkle_proof(levels,index),"checkpoint":checkpoint},
          "verification_key":key}

def verify_bundle(bundle:dict[str,Any],trusted_key:bytes|None=None)->dict[str,Any]:
    receipt,merkle=bundle.get("receipt"),bundle.get("merkle")
    if not isinstance(receipt,dict) or not isinstance(merkle,dict):raise ValueError("Receipt or Merkle proof missing.")
    key=trusted_key if trusted_key is not None else PUBLIC_KEY_PATH.read_bytes();pinned=key_record()
    if hex_sha3(key)!=pinned["key_id"]:raise ValueError("Verification key is not the pinned key.")
    payload=receipt["payload"]
    if payload.get("signature_profile",{}).get("key_id")!=pinned["key_id"]:raise ValueError("Receipt key ID mismatch.")
    sig=base64.b64decode(receipt["signature"]["value"],validate=True);receipt_ok=verify_bytes(canonical(payload),sig,key)
    if not receipt_ok:return {"valid":False,"receipt_signature":False,"merkle_inclusion":False,"checkpoint_signature":False}
    leaf=merkle_leaf(receipt)
    if leaf.hex()!=merkle.get("leaf_hash_sha3_512"):raise ValueError("Receipt leaf digest mismatch.")
    inclusion=verify_merkle_proof(leaf,int(merkle["leaf_index"]),merkle.get("proof",[]),merkle["root_hash_sha3_512"])
    checkpoint=merkle.get("checkpoint",{});cp_payload=checkpoint.get("payload",{})
    cp_sig=base64.b64decode(checkpoint.get("signature",{}).get("value",""),validate=True)
    cp_ok=verify_bytes(canonical(cp_payload),cp_sig,key)
    cp_ok=cp_ok and cp_payload.get("root_hash")==merkle.get("root_hash_sha3_512") and cp_payload.get("tree_size")==merkle.get("tree_size")
    inclusion=inclusion and int(merkle["leaf_index"])<int(merkle["tree_size"])
    return {"valid":bool(receipt_ok and inclusion and cp_ok),"receipt_signature":receipt_ok,
      "merkle_inclusion":inclusion,"checkpoint_signature":cp_ok,"algorithm":ALGORITHM,"standard":STANDARD,"key_id":pinned["key_id"]}

class Handler(BaseHTTPRequestHandler):
    server_version="SovereigntyLicenseSigner/1.0";sys_version=""
    def log_message(self,fmt:str,*args:Any)->None:sys.stderr.write("[license-signer] "+(fmt%args)+"\n")
    def _headers(self,status:int,content_type:str="application/json; charset=utf-8")->None:
        self.send_response(status);self.send_header("Content-Type",content_type)
        self.send_header("Cache-Control","no-store, max-age=0");self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Referrer-Policy","no-referrer");self.send_header("X-Frame-Options","DENY")
        self.send_header("Content-Security-Policy","default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; img-src 'self' data:; base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
        self.end_headers()
    def _json(self,status:int,value:dict[str,Any])->None:
        self._headers(status);self.wfile.write(json.dumps(value,ensure_ascii=False).encode("utf-8"))
    def _body(self)->dict[str,Any]:
        length=int(self.headers.get("Content-Length","0"))
        if length<1 or length>MAX_BODY:raise ValueError("JSON body empty or exceeds one-megabyte limit.")
        value=json.loads(self.rfile.read(length).decode("utf-8"))
        if not isinstance(value,dict):raise ValueError("JSON body must be an object.")
        return value
    def do_GET(self)->None:
        try:
            if self.path in ("/","/index.html"):
                self._headers(200,"text/html; charset=utf-8");self.wfile.write(APP_PATH.read_bytes());return
            if self.path=="/api/license":self._json(200,license_bundle());return
            if self.path=="/api/public-key":
                try:self._json(200,{"available":True,**key_record()})
                except RuntimeError as exc:self._json(503,{"available":False,"error":str(exc)})
                return
            if self.path=="/api/ledger/head":
                rows=read_jsonl(CHECKPOINTS_PATH);self._json(200,rows[-1] if rows else {"tree_size":0,"root_hash":None});return
            self._json(404,{"error":"Not found"})
        except Exception as exc:self._json(500,{"error":str(exc)})
    def do_POST(self)->None:
        try:
            body=self._body()
            if self.path=="/api/accept":
                now=time.time();address=self.client_address[0]
                with _rate_lock:
                    events=[t for t in _rate_events.get(address,[]) if now-t<3600]
                    if len(events)>=10:self._json(429,{"error":"Acceptance rate limit reached. Try later."});return
                    events.append(now);_rate_events[address]=events
                self._json(201,accept_license(body));return
            if self.path=="/api/verify":
                result=verify_bundle(body);self._json(200 if result["valid"] else 422,result);return
            self._json(404,{"error":"Not found"})
        except ValueError as exc:self._json(400,{"error":str(exc)})
        except RuntimeError as exc:self._json(503,{"error":str(exc)})
        except Exception as exc:self._json(500,{"error":str(exc)})

def serve(host:str,port:int)->None:
    ensure_private_dir();httpd=ThreadingHTTPServer((host,port),Handler);httpd.daemon_threads=True
    print(f"Sovereignty License Signer listening at http://{host}:{port}")
    print("FIPS 205 SLH-DSA; loopback by default. Put a TLS reverse proxy in front before public exposure.")
    httpd.serve_forever()

def verify_file(receipt_path:Path,public_key_path:Path)->dict[str,Any]:
    bundle=json.loads(receipt_path.read_text("utf-8"));public_key=public_key_path.read_bytes()
    receipt,merkle=bundle["receipt"],bundle["merkle"];payload=receipt["payload"]
    signature=base64.b64decode(receipt["signature"]["value"],validate=True);oqs=oqs_module()
    with oqs.Signature(ALGORITHM) as verifier:
        receipt_ok=verifier.verify(canonical(payload),signature,public_key);leaf=merkle_leaf(receipt)
        inclusion=(leaf.hex()==merkle["leaf_hash_sha3_512"] and
          verify_merkle_proof(leaf,int(merkle["leaf_index"]),merkle["proof"],merkle["root_hash_sha3_512"]) and
          int(merkle["leaf_index"])<int(merkle["tree_size"]))
        checkpoint=merkle["checkpoint"]
        cp_ok=verifier.verify(canonical(checkpoint["payload"]),base64.b64decode(checkpoint["signature"]["value"],validate=True),public_key)
        cp_ok=cp_ok and checkpoint["payload"]["root_hash"]==merkle["root_hash_sha3_512"] and checkpoint["payload"]["tree_size"]==merkle["tree_size"]
    return {"valid":bool(receipt_ok and inclusion and cp_ok),"receipt_signature":bool(receipt_ok),
      "merkle_inclusion":bool(inclusion),"checkpoint_signature":bool(cp_ok),"algorithm":ALGORITHM,
      "standard":STANDARD,"public_key_sha3_512":hex_sha3(public_key)}

def main()->int:
    parser=argparse.ArgumentParser(description="Sovereignty FIPS 205 license clickwrap signer")
    sub=parser.add_subparsers(dest="command",required=True);sub.add_parser("keygen")
    sp=sub.add_parser("serve");sp.add_argument("--host",default=os.environ.get("LICENSE_SIGNER_BIND","127.0.0.1"))
    sp.add_argument("--port",type=int,default=int(os.environ.get("LICENSE_SIGNER_PORT","9900")))
    vp=sub.add_parser("verify");vp.add_argument("--receipt",required=True,type=Path);vp.add_argument("--public-key",required=True,type=Path)
    args=parser.parse_args()
    try:
        if args.command=="keygen":print(json.dumps(generate_keypair(),indent=2))
        elif args.command=="serve":serve(args.host,args.port)
        elif args.command=="verify":
            result=verify_file(args.receipt,args.public_key);print(json.dumps(result,indent=2));return 0 if result["valid"] else 2
    except Exception as exc:print("ERROR: "+str(exc),file=sys.stderr);return 1
    return 0
if __name__=="__main__":raise SystemExit(main())
