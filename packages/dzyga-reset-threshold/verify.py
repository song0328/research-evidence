"""Check the lower bound and the language of tight paths over all p >= 8."""
from tracks import Atlas, rows, index, pre
from presburger import version

def lift(domain):
    return domain.map('{[p,j,t]->[p,j,t,i]: 0<=i<3p}')

def nonsingle(s):
    return (s & s.map('{[p,j,t,i]->[p,j,t,k]:k>i}')).drop(3)

def require_empty(s,what):
    if s: raise RuntimeError(what+' at '+str(s.witness()))

def live(k):
    # This is a mark on proposed certificates, not a claim of reachability.
    if k in ('I','U','V','H','L','M','N'):return '1=1'
    if k=='X':return 't<=1'
    if k in ('K0','K1','K2','K3','P','Q','Y'):return 't=0'
    return '1=0'

def correct(k,off,c):
    # Time relative to the block base. Allowed next letters, in reverse order.
    h='('+off+'+t)'
    if k=='X':
        return 't<=1' if c=='b' else 't=0'
    # Exclusive choices, except that at h=4p-3 in the final block both are legal.
    allowed_a=f'''({h}<2j+2 and {h}%2=1) or
      (2j+2<={h}<2p+2j-1 and {h}%2=0) or
      (j=p-1 and ((4p-3<={h}<=4p-2) or
      (4p-1<={h}<6p-2 and {h}%2=1) or (6p-2<={h} and {h}%2=0)))'''
    if c=='a':return allowed_a
    return f'(not ({allowed_a})) or (j=p-1 and {h}=4p-3)'

def check(A):
    S,D,O=A.S,A.D,A.offset
    # t in the next check is a state label, not the chart time.
    singleton=rows('t=i')
    for c,k,target in [('b','I',2),('a','J',3)]:
        start=pre(singleton,c,compact=False)
        expected=index(f't={target}')
        many=nonsingle(start)
        require_empty((many-expected)|(expected-many),'first double fibre '+c)
        pair=(start & rows(f'j=0 and t={target}')).map('{[p,j,t,i]->[p,j,1,i]}')
        first=S[k] & rows('t=1')
        require_empty((pair-first)|(first-pair),'start '+k)
        if O[k]!='2-2p': raise ValueError('base offset')
    print('Two initial double fibres checked.')
    for k,x in S.items():
        require_empty(x-lift(D[k]),k+' outside domain')
        require_empty(D[k]-x.drop(3),k+' empty')
        # Every earlier block precedes the final one.
        require_empty(D[k]&index('j<p-1 and ('+O[k]+')+t>=2p+2j-1+1'),k+' earlier block')
        require_empty(D[k]&index('j=p-1 and ('+O[k]+')+t>8p-2'),k+' late')
        require_empty(D[k]&index('2p-2+('+O[k]+')+t<0'),k+' negative')
        whole=D[k]-(lift(D[k])-x).drop(3)
        ok=index('j=p-1 and ('+O[k]+')+t=8p-2')
        require_empty(whole-ok,k+' premature reset')
        require_empty((D[k]&ok)-index(live(k)),k+' unmarked endpoint')
        if k=='N':
            goal=index('j=p-1 and t=2p')
            require_empty((whole-goal)|(goal-whole),'endpoint N')
    print('Time and proper-subset checks passed.')
    for k,x in S.items():
        for a in 'ab':
            src=pre(x,a,compact=False)
            todo=D[k]-index('j=p-1 and ('+O[k]+')+t=8p-2')
            # At one step before the bound a proper preimage cannot finish.
            last=todo & index('j=p-1 and ('+O[k]+')+t=8p-3')
            todo=todo-((lift(last)-src).drop(3))
            def use(dst,f,nxt=False):
                nonlocal todo
                if not todo:return
                d='j+1' if nxt else 'j'
                # Shift in the quadratic block base for j -> j+1
                inc='2p+2j-1' if nxt else '0'
                # Only U and K0 in the next block are proposed. Both offsets are 0.
                if nxt and O[dst]!='0': raise ValueError('nonzero next-block offset')
                off=O[dst]
                pred=f'l={d} and v={f} and ({inc})+({off})+v<=({O[k]})+t+1'
                # A tight step into a live node must implement the claimed language.
                alive=live(dst).replace('t','v')
                source=live(k)
                other='v=1' if dst=='X' else '1=0'
                branch='j=p-1 and ('+O[k]+')+t=4p-3' if a=='b' else '1=0'
                choice=f'((({other}) and ({branch})) or (not ({other}) and not ({branch})))'
                pred+=f""" and (({inc})+({off})+v<=({O[k]})+t or not ({alive})
                       or (({source}) and ({correct(k,O[k],a)}) and {choice}))"""
                want=todo & D[dst].map('{[p,l,v]->[p,j,t]: '+pred+'}')
                if not want:return
                y=S[dst].map('{[p,l,v,i]->[p,j,t,i]: '+pred+'}')
                bad=((src & lift(want))-y).drop(3)
                todo=((todo-want)|bad).small()
            use(k,'t+1')
            use(k,'t-1')
            use(k,'t')
            if todo: todo=(todo & nonsingle(src & lift(todo))).small()
            for dst,f in rules.get(k,[]):
                use(dst.strip('+'),f,dst.startswith('+'))
            require_empty(todo,k+' uncovered input '+a)
        print(k,'checked both letters',flush=True)
    print('PASS:',len(S),'families,',2*len(S),'letter checks for every integer p >= 8.')

rules={
'I':[('K0','1'),('U','1')],
'J':[('I','1')],
'U':[(f'K{r}','1') for r in range(4)]+[('V','1'),('U','4')],
'V':[('U','4'),('+U','1'),('+K0','1'),('H','1'),('X','1')],
'K0':[('U','1'),('K1','1'),('K1','t-1'),('K3','t-3'),('W','1'),('U','4')],
'K1':[('U','2'),('K3','t-2'),('U','3')],
'K2':[('U','3'),('K3','1'),('K3','t-1')],
'K3':[('U','4')],
'H':[('L','1'),('X','1'),('Y','1')],
'L':[('M','1'),('Y','1'),('X','1')],
'M':[('X','1'),('X','2p-1'),('X','2p'),('N','1'),('X','4')],
'N':[('X','4'),('P','1'),('Q','1')],
'W':[('U','4'),('D','1'),('F','1')],
'D':[('F','1'),('X','3'),('G','1')],
'F':[('D','1'),('G','1'),('X','p-1')],
'G':[('R','1'),('F','2'),('D','1')],
'R':[('D','1'),('X','p')],
'X':[('H','1'),('L','1'),('Z','1'),('B','1'),('M','2p-2')],
'Y':[('L','1'),('X','5')],
'Z':[('B','1'),('X','3')],
'B':[('X','4')],
'P':[('N','2p-2'),('Q','1'),('N','2p')],
'Q':[('N','2p-1'),('N','2p')],
}

if __name__=='__main__':
    print(version().decode().strip())
    check(Atlas().build())
