import sys,os
from collections import deque
def solve(data):
    it=iter(data.splitlines());t=int(next(it));res=[]
    for _ in range(t):
        r,c=map(int,next(it).split());g=[next(it).rstrip('\n') for _ in range(r)]
        s=e=None
        for i,row in enumerate(g):
            if 'S' in row:s=(i,row.index('S'))
            if 'E' in row:e=(i,row.index('E'))
        d=[[-1]*c for _ in range(r)];q=deque([s]);d[s[0]][s[1]]=0
        while q:
            x,y=q.popleft()
            if (x,y)==e:break
            for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                nx,ny=x+dx,y+dy
                if 0<=nx<r and 0<=ny<c and d[nx][ny]<0 and g[nx][ny]!='#':
                    d[nx][ny]=d[x][y]+1;q.append((nx,ny))
        res.append(str(d[e[0]][e[1]]))  # BFS shortest distance, -1 when unreachable
    return '\n'.join(res)  # one answer per maze
if os.path.isdir('/input') and os.listdir('/input'):
    os.makedirs('/output',exist_ok=True)
    for f in os.listdir('/input'):
        if f.endswith('.in'):
            open('/output/'+f[:-3]+'.out','w').write(solve(open('/input/'+f).read()))
else:
    print(solve(sys.stdin.read()))
