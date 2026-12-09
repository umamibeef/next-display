# minimal read-only 4.3BSD UFS (NeXTSTEP, big-endian) extractor
import struct, sys, os
img, partoff = sys.argv[1], int(sys.argv[2])
cmd = sys.argv[3]
f = open(img,'rb')
def rd(off,n): f.seek(partoff+off); return f.read(n)
sb = rd(8192, 2048)
I = lambda o: struct.unpack('>i', sb[o:o+4])[0]
assert struct.unpack('>I',sb[1372:1376])[0]==0x011954
sblkno,cblkno,iblkno,dblkno,cgoffset,cgmask=[I(o) for o in (8,12,16,20,24,28)]
ncg,bsize,fsize,frag=I(44),I(48),I(52),I(56)
nindir,inopb,ipg,fpg=I(116),I(120),I(184),I(188)
def cgstart(c): return fpg*c + cgoffset*(c & ~cgmask)
def inode(i):
    c=i//ipg; fr=cgstart(c)+iblkno + ((i%ipg)//inopb)*frag
    raw=rd(fr*fsize + (i%inopb)*128,128)
    mode,nlink=struct.unpack('>HH',raw[:4]); size=struct.unpack('>q',raw[8:16])[0]
    db=struct.unpack('>12i',raw[40:88]); ib=struct.unpack('>3i',raw[88:100])
    return dict(mode=mode,size=size,db=db,ib=ib,raw=raw)
def blocks(ino):
    for b in ino['db']: yield b
    def ind(b,lvl):
        ptrs=struct.unpack('>%di'%nindir, rd(b*fsize,bsize))
        for p in ptrs:
            if lvl==0: yield p
            else: yield from ind(p,lvl-1) if p else iter(())
    for lvl,b in enumerate(ino['ib']):
        if b: yield from ind(b,lvl)
        else: break
def data(ino):
    out=bytearray(); left=ino['size']
    for b in blocks(ino):
        if left<=0: break
        n=min(bsize,left)
        out+= rd(b*fsize,n) if b else bytes(n); left-=n
    return bytes(out)
def readdir(ino):
    d=data(ino); o=0; res=[]
    while o<len(d):
        di,rl,nl=struct.unpack('>IHH',d[o:o+8])
        if rl==0: o=(o//512+1)*512; continue
        if di: res.append((d[o+8:o+8+nl].decode('latin1'),di))
        o+=rl
    return res
def lookup(path):
    i=2
    for p in [x for x in path.split('/') if x]:
        i=dict(readdir(inode(i)))[p]
    return i
def ftype(m): return {0o040000:'d',0o100000:'f',0o120000:'l'}.get(m&0o170000,'?')
def linktarget(ino):
    if ino['size']<60: return ino['raw'][40:40+ino['size']].decode('latin1')
    return data(ino).decode('latin1')
def walk(i,path,dest=None):
    for n,ci in readdir(inode(i)):
        if n in('.','..'): continue
        c=inode(ci); t=ftype(c['mode']); p=path+'/'+n
        if dest is None:
            print(t, oct(c['mode']&0o7777), c['size'], p, ('-> '+linktarget(c)) if t=='l' else '')
        else:
            dp=dest+p
            if t=='d': os.makedirs(dp,exist_ok=True)
            elif t=='f': open(dp,'wb').write(data(c))
            elif t=='l':
                try: os.symlink(linktarget(c),dp)
                except FileExistsError: pass
        if t=='d': walk(ci,p,dest)
if cmd=='ls': walk(lookup(sys.argv[4]), sys.argv[4].rstrip('/'))
elif cmd=='x':
    src=sys.argv[4].rstrip('/'); dest=sys.argv[5]; os.makedirs(dest+src,exist_ok=True); walk(lookup(src),src,dest)
