# Acentua in situ los textos ARM9 (slots_es.txt / packed_es.txt) de una ROM ya construida.
# Uso: python3 acc_arm9.py IN.nds OUT.nds
import sys,struct,re;sys.path.insert(0,'/home/claude/tools')
import arm9patch as P,accentize as A
W='/home/claude/work/'
def run(rom):
    st=struct.unpack_from('<I',rom,0x20)[0];sz=struct.unpack_from('<I',rom,0x2C)[0]
    d=memoryview(rom)[st:st+sz]
    n=ok=grow=skip=0
    for fn,slot in (('arm9/slots_es.txt',True),('arm9/packed_es.txt',False)):
        for l in open(W+fn,encoding='utf-8'):
            l=l.rstrip('\n')
            if not l: continue
            ad,es=l.split('|',1);old=P.fw(es)
            nl=old.count('\n')+1
            new=A.process(old,20,None,nl)
            if new==old: continue
            n+=1
            ob=old.encode('utf-16le')+b'\0\0';nb=new.encode('utf-16le')+b'\0\0'
            raw=bytes(d);pos=-1;found=False
            while True:
                pos=raw.find(ob,pos+1)
                if pos<0:break
                if pos%2:continue
                found=True
                if len(nb)<=len(ob) or (slot and len(new)<=62):
                    d[pos:pos+len(nb)]=nb
                    if len(nb)<len(ob): d[pos+len(nb):pos+len(ob)]=b'\0'*(len(ob)-len(nb))
                    ok+=1
                else: skip+=1
            if not found: print('no encontrado',ad,es)
    print('cambiados',n,'escritos',ok,'saltados',skip)
if __name__=='__main__':
    rom=bytearray(open(sys.argv[1],'rb').read());run(rom);open(sys.argv[2],'wb').write(rom)
