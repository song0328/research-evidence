"""Families of reverse images, in integer coordinates. These are untrusted
proposals. verify.py checks the proof obligations using one-letter transitions.
"""
from presburger import Set

def rows(guard):
    return Set('{ [p,j,t,i] : p>=8 and 0<=j<p and 0<=i<3p and ('+guard+') }')

def index(guard):
    return Set('{ [p,j,t] : p>=8 and 0<=j<p and ('+guard+') }')

def pre(s,letter,compact=True):
    # i is the argument, y is its image, including endpoint loops.
    a="""(i=0 and y=0) or (i=2p+1 and y=3) or
      (1<=i<2p and ((i%2=1 and y=i+1) or (i%2=0 and y=i-1))) or
      (2p<=i and ((i%2=0 and y=min(i+1,3p-1)) or (i>2p+1 and i%2=1 and y=i-1)))"""
    b="""(i=2p and y=2) or
      (i<2p and ((i%2=0 and y=i+1) or (i%2=1 and y=i-1))) or
      (i>2p and ((i%2=1 and y=min(i+1,3p-1)) or (i%2=0 and y=i-1)))"""
    result=s.map('{ [p,j,t,y] -> [p,j,t,i] : 0<=i<3p and ('+{'a':a,'b':b}[letter]+') }')
    return result.small() if compact else result

def at(s,h):
    return s.map('{[p,j,t,i]->[p,j,0,i]:t='+h+'}').small()

def power(s,dt):
    # Target at t=0. Pull back through (ba)^k, writing 2k+dt as t.
    # The cycle has positions 0..p+1. Two tails have distance d to state 1.
    tail="""((3<=i<2p and i=2d+1) or
           (2p<i<3p and (i=2p+2d-2 or i=4p+1-2d)))"""
    stay="""((i<2p and y=i-2k) or
      (i>2p and ((d=k+1 and y=3) or
      (d>=k+2 and 2p<y<3p and (y=2p+2*(d-k)-2 or y=4p+1-2*(d-k))))))"""
    start="""((i%2=0 and i<=2p and 2x=i and d=0) or
        (i=1 and d=0 and x=p+1) or (x=p+1 and """+tail+"""))"""
    mod=' or '.join('z=x+k-d-'+str(r)+'p-'+str(2*r) for r in range(4))
    hit="""(k>=d and """+start+""" and ("""+mod+""") and
         ((0<=z<=p and y=2z) or (z=p+1 and y=1)))"""
    return s.map('''{[p,j,0,y]->[p,j,t,i]: 0<=i<3p and
        (exists k,d,x,z : 0<=k<=2p and t=2k+'''+str(dt)+''' and d>=0 and
        (('''+tail+' and k<d and '+stay+') or '+hit+'))}').small()

def alt(s,c):
    # Read the listed alternating letters in reverse-search order.
    if c=='a':
        return (power(s,0) | pre(power(s,1),'a')).small()
    h=pre(s,'b')
    return (s | power(h,1) | pre(power(h,2),'a')).small()

class Atlas:
    def __init__(self):
        self.S={}
        self.D={}
        self.offset={}
    def add(self,name,s,c,offset,limit,condition='1=1'):
        self.offset[name]=offset
        domain='('+condition+') and t>=0 and ('+limit+')'
        self.D[name]=index(domain)
        self.S[name]=(alt(s,c) & rows(domain)).small()
        return self.S[name]
    def build(self):
        add=self.add
        add('I',rows('t=0 and j=0 and i=2'),'b','2-2p','t<=2p-2','j=0')
        add('J',rows('t=0 and j=0 and i=3'),'a','2-2p','t<=2p-4','j=0')
        anchor=rows('''t=0 and (
          (j=0 and (i=3 or i=2p+2)) or
          (j>=1 and (
           (i<2p and ((3<=i<=2j+3 and i%2=1) or (2p-2j<=i and i%2=0))) or
           (i>2p and ((2p+4<=i<=2p+2+2j and i%2=0) or (4p-3-2j<=i and i%2=1)))
          )))''')
        u=add('U',anchor,'b','0','t<=2j+2')
        v=add('V',at(u,'2j+2'),'a','2j+2','t<=2p-3')
        for r in range(4):
            end0='p-1' if r<2 else '-1'
            end1='p-2' if r<2 else 'p'
            last='2p-1' if r==0 else '2'
            bound=f'''(j=0 and t<={end0}) or (j=1 and t<={end1}) or
                (2<=j<=p-2 and t<=p+1-j) or (j=p-1 and t<={last})'''
            add('K'+str(r),at(u,str(r)),'abab'[r],str(r),bound)
        def tail(name,s,c,off,end):
            return add(name,s & rows('j=p-1'),c,off,'t<='+end,'j=p-1')
        e=at(v,'2p-3')
        h=tail('H',e,'a','4p-3','1')
        l=tail('L',at(h,'1'),'a','4p-2','1')
        m=tail('M',at(l,'1'),'a','4p-1','2p-1')
        n=tail('N',at(m,'2p-1'),'a','6p-2','2p')
        w=tail('W',at(self.S['K0'],'2p-1'),'a','2p-1','2p-3')
        d=at(w,'2p-3')
        tail('D',d,'b','4p-4','3')
        f=tail('F',d,'a','4p-4','p')
        g=tail('G',at(f,'1'),'a','4p-3','1')
        tail('R',at(g,'1'),'a','4p-2','p-1')
        x=tail('X',e,'b','4p-3','2p')
        tail('Y',at(h,'1'),'b','4p-2','2p-5')
        tail('Z',at(x,'2'),'a','4p-1','1')
        tail('B',at(x,'3'),'b','4p','1')
        tail('P',at(n,'2p-3'),'a','8p-5','2')
        tail('Q',at(n,'2p-2'),'b','8p-4','1')
        return self
