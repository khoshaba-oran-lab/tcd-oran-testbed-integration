#!/usr/bin/env python3
"""Read-only audit of the original November 26–27 campaign archives; no extraction or device access."""
import argparse,csv,hashlib,io,json,math,statistics,tarfile,zipfile,struct,ipaddress
from pathlib import Path

def sha(b): return hashlib.sha256(b).hexdigest()
def file_sha(p):
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def quantile(x,q):
    x=sorted(x); i=(len(x)-1)*q; a=int(i); return x[a]+(x[min(a+1,len(x)-1)]-x[a])*(i-a)
def tsv(b): return list(csv.DictReader(io.StringIO(b.decode()),delimiter='\t'))
def jsonb(b): return json.loads(b)
def writecsv(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def udp_ipv4(b):
    assert len(b)>=28 and b[0]>>4==4 and b[9]==17
    h=(b[0]&15)*4; total=int.from_bytes(b[2:4],'big'); assert h>=20 and total==len(b) and int.from_bytes(b[6:8],'big')&0x3fff==0
    sp,dp,l,_=struct.unpack('!HHHH',b[h:h+8]); assert l==len(b)-h
    return str(ipaddress.IPv4Address(b[12:16])),str(ipaddress.IPv4Address(b[16:20])),sp,dp,b[h+8:]
def verify_udp(tx,rx):
    assert tx['nonce']==rx['nonce'] and tx['seq']==list(range(100)) and tx['bytes']==25600
    def expected(i): return (f"CQ33|{tx['nonce']}|{i:04d}|").encode().ljust(256,b'\0')
    recv={}; n3={}; teids=set()
    assert len(rx['rx'])==len(rx['rx_payloads_hex'])==len(rx['n3'])==len(rx['n3_packets_hex'])==100
    for (i,t),h in zip(rx['rx'],rx['rx_payloads_hex']):
        b=bytes.fromhex(h); assert i not in recv and b==expected(i);recv[i]=b
    for (i,t),h in zip(rx['n3'],rx['n3_packets_hex']):
        src,dst,sp,dp,g=udp_ipv4(bytes.fromhex(h));assert (src,dst,dp)==('10.254.48.3','10.254.48.2',2152)
        assert g[0]&0xf0==0x30 and g[1]==255 and len(g)==8+int.from_bytes(g[2:4],'big')
        teids.add(int.from_bytes(g[4:8],'big')); off=8
        if g[0]&7:
            off=12; nxt=g[11]
            if g[0]&4:
                while nxt:
                    n=g[off]*4;assert n>=4 and off+n<=len(g);nxt=g[off+n-1];off+=n
            else: assert not nxt
        a,b,s,d,p=udp_ipv4(g[off:]);assert (a,b,s,d)==(tx['ue'],'10.254.49.1',45001,45000) and i not in n3 and p==expected(i);n3[i]=p
    assert set(recv)==set(n3)==set(range(100)) and recv==n3 and teids=={1810}
    return {'tx':100,'rx':100,'gtpu':100,'deficit':0,'duplicates':0,'payload_bytes':25600,'teids':sorted(teids),'tx_first_to_last_s':(tx['relative_send_ns'][-1]-tx['relative_send_ns'][0])/1e9,'rx_first_to_last_s':(max(t for i,t in rx['rx'])-min(t for i,t in rx['rx']))/1e9,'receiver_window_s':rx['duration_ns']/1e9}
def audit(root,out):
    out.mkdir(parents=True,exist_ok=True); inventory=[]; results=[]; detail={}; udp={}; retros={};
    for p in sorted(root.glob('TB4_*_EVIDENCE.tar.gz')):
        hashes={}; data={};
        with tarfile.open(p,'r|gz') as t:
            for m in t:
                if not m.isfile(): continue
                b=t.extractfile(m).read(); name=m.name; hashes[name]=sha(b)
                if len(b)<3_000_000 and name.endswith(('.json','.tsv','.sha256','SHA256SUMS.txt')): data[name]=b
        manifests=[n for n in hashes if n.endswith('/MANIFEST.sha256')]
        if not manifests: manifests=[n for n in hashes if n.endswith('/SHA256SUMS.txt')]
        assert len(manifests)==1,(p,manifests)
        mn=manifests[0]; parent=mn.rsplit('/',1)[0]; checked=0
        for line in data[mn].decode().splitlines():
            if not line.strip(): continue
            h,n=line.split(maxsplit=1); n=n.strip().lstrip('*'); n=n[2:] if n.startswith('./') else n
            assert hashes.get(parent+'/'+n)==h,(p,n); checked+=1
        report=jsonb(data[parent+'/REPORT.json']); status=next((report[k] for k in ('status','M2S2H','M2S2A','M2S2B_PREFLIGHT','M2S1','M2A_EVIDENCE_REVIEW','TB4_MVP_DIGITAL') if k in report),'UNKNOWN')
        inventory.append(dict(archive=p.name,sha256=file_sha(p),bytes=p.stat().st_size,manifest_members=checked,reported_status=status,reported_reason=';'.join(report.get('issues',[]) or []) or str(report.get('reason') or ''),scope='original historical archive; disclosure review required'))
        label=None; prefix=parent
        if 'M2S2H_' in p.name: label='M2-S2-H'; prefix+='/hardware/bridge'
        elif 'FINAL_LIVE_V1_20261126T191' in p.name: label='FINAL LIVE'
        elif 'FINAL_CORRECTIVE_V1_20261126T195' in p.name: label='FINAL CORRECTIVE'
        if label:
            rows=tsv(data[prefix+'/ledger.tsv']); cyc=tsv(data[prefix+'/hardware_cycles.tsv']); chunks=tsv(data[prefix+'/chunks.tsv']); assert len(chunks)==len(cyc)
            assert sum(int(r['chunks']) for r in rows)==len(cyc)
            assert sum(int(r['samples'])*4 for r in rows)==sum(int(r['useful_bytes']) for r in chunks)
            cum=[0,0]; skew=0
            for r in sorted(rows,key=lambda r:int(r['release_ns'])):
                cum[int(r['port'])]+=int(r['samples']); skew=max(skew,abs(cum[0]-cum[1]))
            detail[label]={'reply_span_s':(max(int(r['release_ns']) for r in rows)-min(int(r['release_ns']) for r in rows))/1e9,'replies':len(rows),'cycles':len(cyc),'samples':sum(cum),'padded_sc16_bytes':sum(int(r['record_bytes']) for r in cyc),'max_skew_samples':skew,'final_skew_samples':cum[0]-cum[1]}
            for port in (0,1):
                rr=[r for r in rows if int(r['port'])==port]; cc=[r for r in cyc if int(r['port'])==port]; n=sum(int(r['samples']) for r in rr); elapsed=(max(int(r['release_ns']) for r in rr)-min(int(r['request_ns']) for r in rr))/1e9; rate=n/elapsed; rt=[(int(r['release_ns'])-int(r['request_ns']))/1e6 for r in rr]; clips=sum(int(r['clips']) for r in rr)
                results.append(dict(run=label,direction=['DL','UL'][port],messages=len(rr),cycles=len(cc),samples=n,elapsed_s=elapsed,samples_per_s=rate,target_fraction=rate/1152000,effective_factor=11520000/rate,rtt_mean_ms=statistics.mean(rt),rtt_median_ms=statistics.median(rt),rtt_p95_ms=quantile(rt,.95),rtt_p99_ms=quantile(rt,.99),rtt_max_ms=max(rt),max_frame_samples=max(int(r['samples']) for r in rr),clipped_components=clips,clipping_fraction=clips/(2*n),messages_with_clipping=sum(int(r['clips'])>0 for r in rr)))
            if label=='FINAL CORRECTIVE':
                tx=jsonb(data[parent+'/UDP_TX.json']);rx=jsonb(data[parent+'/UDP_RX.json']);udp=verify_udp(tx,rx)
        if 'SHUTDOWN_RETROSPECTIVE' in p.name:
            expected={sha(b"Couldn't stop after 5s. Forcing exit."): 'watchdog',sha(b'Stopping ..'):'stopping'}
            for run in report['runs']:
                matches=[expected[e['line_sha256']] for l in run['logs'] for e in l.get('last_matching_events',[]) if e['line_sha256'] in expected]; assert set(matches)=={'watchdog','stopping'}
            retros={'runs':len(report['runs']),'hash_matches_per_run':2,'source_causality_original':report['source_causality']}
        print(p.name,checked,status,flush=True)
    writecsv(out/'evidence_inventory.csv',inventory);writecsv(out/'direction_statistics.csv',results)
    (out/'run_statistics.json').write_text(json.dumps(detail,indent=2)+'\n'); (out/'shutdown_hash_verification.json').write_text(json.dumps(retros,indent=2)+'\n'); (out/'udp_verification.json').write_text(json.dumps(udp,indent=2)+'\n')
    releases=[]
    for p in sorted(root.glob('SCI_ORAN_TB4*.zip')):
        with zipfile.ZipFile(p) as z: members=len([n for n in z.namelist() if not n.endswith('/')]); assert z.testzip() is None
        releases.append(dict(archive=p.name,sha256=file_sha(p),bytes=p.stat().st_size,files=members,scope='historical release; licence and sensitive configuration review required'))
    writecsv(out/'software_inventory.csv',releases)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('archive_directory',type=Path);ap.add_argument('output_directory',type=Path);a=ap.parse_args();audit(a.archive_directory,a.output_directory)
