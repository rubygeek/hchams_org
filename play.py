import collections, pty, os, time, select, fcntl, termios, struct, pyte
exec(open('solve.py').read().split("dq=collections.deque")[0])
pushes='aDaLaLbRdUdRaLaUdRaUaLcDcRcRcUaLaUdRcUcRbRbDbRbRbUbUbUcRdUcRdRcU'
D={'R':(1,0),'L':(-1,0),'D':(0,1),'U':(0,-1)}
p=player; cs=list(start[1]); keys=''
def path(p,goal,cs):
    occ=set(cs); prev={p:None}; q=collections.deque([p])
    while q:
        u=q.popleft()
        if u==goal: break
        for k,(dx,dy) in D.items():
            v=(u[0]+dx,u[1]+dy)
            if v in walls or v in occ or v in prev or not(0<=v[0]<W and 0<=v[1]<H): continue
            prev[v]=(u,k); q.append(v)
    s=''
    while prev[goal]: goal,k=prev[goal][0],prev[goal][1]; s=k+s
    return s
for i in range(0,len(pushes),2):
    n,dr=pushes[i],pushes[i+1]; idx='abcd'.index(n); c=cs[idx]; dx,dy=D[dr]
    pp=(c[0]-dx,c[1]-dy); keys+=path(p,pp,cs)+dr; p=c; cs[idx]=(c[0]+dx,c[1]+dy)
kmap={'R':'d','L':'a','U':'w','D':'s'}
keys=''.join(kmap[k] for k in keys); print(len(keys))
pid,fd=pty.fork()
if pid==0: os.execv('./elf.bin',['./elf.bin'])
fcntl.ioctl(fd,termios.TIOCSWINSZ,struct.pack('HHHH',40,120,0,0))
scr=pyte.Screen(120,40); st=pyte.ByteStream(scr)
def drain(t):
    e=time.time()+t
    while time.time()<e:
        r,_,_=select.select([fd],[],[],0.1)
        if r:
            try: st.feed(os.read(fd,1<<20))
            except OSError: return
drain(1.5)
for k in keys:
    os.write(fd,k.encode()); drain(0.05)
drain(2)
print('\n'.join(l.rstrip() for l in scr.display if l.strip()))
os.kill(pid,9)
