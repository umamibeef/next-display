import sys, struct, capstone
sys.path.insert(0,'/home/user/tools'); import macho
path=sys.argv[1]; fa=int(sys.argv[2]) if sys.argv[2]!='-' else None; names=sys.argv[3:]
m=macho.parse(path,fa); d=m['data']
cpu=m['cpu']
md=capstone.Cs(capstone.CS_ARCH_M68K, capstone.CS_MODE_M68K_040|capstone.CS_MODE_BIG_ENDIAN) if cpu==6 else capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
text=[s for s in m['secs'] if s['sect']=='__text'][0]
syms=[s for s in m['syms'] if not s['type']&0xe0]
defined=sorted([(s['value'],s['name']) for s in syms if s['sect']]); absd={s['value']:s['name'] for s in syms if (s['type']&0xe)==2}
byaddr={}
for v,n in defined: byaddr.setdefault(v,n)
# data addresses: map strings
cstr=[s for s in m['secs'] if s['sect']=='__cstring']
def strat(a):
    for s in cstr:
        if s['addr']<=a<s['addr']+s['size']:
            o=s['off']+a-s['addr']; return d[o:d.index(b'\0',o)].decode('latin1')
# relocations for object files
rel={}
if m['ftype']==1:
    for r in macho.relocs(m,text):
        if not r['scattered']:
            rel[r['addr']]= syms[r['symnum']]['name'] if r['ext'] else 'sect%d'%r['symnum']
def off(a): return text['off']+a-text['addr']
for nm in names:
    if nm.startswith('0x'): start=int(nm,16); end=start+int(names[names.index(nm)+1] if False else 0x200)
    else:
        start=[v for v,n in defined if n==nm][0]
    nxt=[v for v,n in defined if v>start]
    end=min(nxt) if nxt else text['addr']+text['size']
    print('==== %s @%#x len %d'%(nm,start,end-start))
    code=d[off(start):off(end)]
    for i in md.disasm(code,start):
        ann=[]
        for k in range(i.address,i.address+i.size):
            if k in rel: ann.append('<%s>'%rel[k])
        import re
        for h in re.findall(r'\$([0-9a-f]+)|0x([0-9a-f]+)',i.op_str):
            h=int(h[0] or h[1],16)
            if h in byaddr: ann.append('='+byaddr[h])
            elif h in absd: ann.append('='+absd[h])
            s=strat(h)
            if s and len(s)>2: ann.append(repr(s))
        print('%6x: %-8s %-40s %s'%(i.address,i.mnemonic,i.op_str,' '.join(ann)))
