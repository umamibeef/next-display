# minimal old-style (NeXTSTEP) Mach-O parser: sections, symbols, relocs
import struct, sys
def parse(path, fatarch=None):
    d=open(path,'rb').read(); base=0
    if d[:4]==b'\xca\xfe\xba\xbe':
        n=struct.unpack('>I',d[4:8])[0]
        for i in range(n):
            ct,cs,off,sz,al=struct.unpack('>5I',d[8+20*i:28+20*i])
            if ct==fatarch: base=off; d=d[off:off+sz]; break
    magic=d[:4]
    E='>' if magic==b'\xfe\xed\xfa\xce' else '<'
    mg,cpu,sub,ftype,ncmds,sizecmds,flags=struct.unpack(E+'7I',d[:28])
    o=28; segs=[]; secs=[]; syms=[]; cmds=[]
    for _ in range(ncmds):
        cmd,sz=struct.unpack(E+'II',d[o:o+8]); cmds.append((cmd,sz,o))
        if cmd==1:
            name=d[o+8:o+24].rstrip(b'\0').decode(); va,vs,fo,fs,mp,ip,ns,fl=struct.unpack(E+'4I2i2I',d[o+24:o+56])
            segs.append((name,va,vs,fo,fs))
            for j in range(ns):
                s=o+56+68*j
                sn=d[s:s+16].rstrip(b'\0').decode(); sg=d[s+16:s+32].rstrip(b'\0').decode()
                addr,size,off,al,reloff,nreloc,fl2,r1,r2=struct.unpack(E+'9I',d[s+32:s+68])
                secs.append(dict(seg=sg,sect=sn,addr=addr,size=size,off=off,reloff=reloff,nreloc=nreloc))
        elif cmd==2:
            symoff,nsyms,stroff,strsize=struct.unpack(E+'4I',d[o+8:o+24])
            for k in range(nsyms):
                sx,ty,sc,de,va=struct.unpack(E+'IBBhI',d[symoff+12*k:symoff+12*k+12])
                nm=d[stroff+sx:d.index(b'\0',stroff+sx)].decode('latin1') if sx else ''
                syms.append(dict(name=nm,type=ty,sect=sc,desc=de,value=va))
        o+=sz
    return dict(data=d,E=E,cpu=cpu,ftype=ftype,flags=flags,segs=segs,secs=secs,syms=syms,cmds=cmds,base=base)
def relocs(m,sec):
    d,E=m['data'],m['E']; out=[]
    for i in range(sec['nreloc']):
        a,b=struct.unpack(E+'iI',d[sec['reloff']+8*i:sec['reloff']+8*i+8])
        if a<0 and E=='>' or (a & 0x80000000 if False else False):
            pass
        if (a & 0x80000000):  # scattered
            out.append(dict(scattered=True,addr=a&0xffffff,value=b)); continue
        if E=='>':
            symnum=b>>8; pcrel=(b>>7)&1; length=(b>>5)&3; ext=(b>>4)&1; typ=b&15
        else:
            symnum=b&0xffffff; pcrel=(b>>24)&1; length=(b>>25)&3; ext=(b>>27)&1; typ=b>>28
        out.append(dict(scattered=False,addr=a,symnum=symnum,pcrel=pcrel,length=length,ext=ext,type=typ))
    return out
TYPES={0:'U',2:'A',0xe:'S',0x1e:'S'}
def symtype(s):
    t=s['type']
    if t&0xe0: return 'stab'
    tt=t&0xe; ext=t&1
    c={0:'u',2:'a',0xe:'s',0xc:'p',0xa:'i'}.get(tt,'?')
    return c.upper() if ext else c
if __name__=='__main__':
    path=sys.argv[1]; fa=int(sys.argv[2]) if len(sys.argv)>2 else None
    m=parse(path,fa)
    print('cpu',m['cpu'],'filetype',m['ftype'],'flags',hex(m['flags']))
    for s in m['segs']: print('SEG',s)
    for s in m['secs']: print('SECT',s['seg'],s['sect'],hex(s['addr']),hex(s['size']),'nreloc',s['nreloc'])
    for s in m['syms']:
        st=symtype(s)
        if st=='stab': continue
        sec=m['secs'][s['sect']-1]['sect'] if s['sect'] else ''
        print('%08x %s %-10s %s'%(s['value'],st,sec,s['name']))
