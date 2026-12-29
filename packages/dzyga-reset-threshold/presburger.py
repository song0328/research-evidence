"""Minimal ownership-aware bindings for exact Presburger set operations in libisl."""
from ctypes import CDLL, c_void_p as P, c_char_p as B, c_int as I, string_at
from ctypes.util import find_library
lib = CDLL(find_library('isl') or 'libisl.so.23')
def bind(n,r,*a):
    f=getattr(lib,'isl_'+n)
    f.restype=r
    f.argtypes=list(a)
    return f
ctx=bind('ctx_alloc',P)()
read=bind('set_read_from_str',P,P,B)
readmap=bind('map_read_from_str',P,P,B)
copy=bind('set_copy',P,P)
free=bind('set_free',P,P)
show=bind('set_to_str',P,P)
release=CDLL(None).free
release.argtypes=[P]
release.restype=None
empty=bind('set_is_empty',I,P)
join=bind('set_union',P,P,P)
meet=bind('set_intersect',P,P,P)
minus=bind('set_subtract',P,P,P)
apply=bind('set_apply',P,P,P)
reduce_set=bind('set_coalesce',P,P)
project=bind('set_project_out',P,P,I,I,I)
sample=bind('set_sample',P,P)
from_basic=bind('set_from_basic_set',P,P)
version=bind('version',B)
class Set:
    def __init__(self,v):
        self.a=read(ctx,v.encode()) if isinstance(v,str) else v
        if not self.a: raise ValueError('isl failed: '+str(v))
    def __del__(self):
        if self.a: free(self.a)
    def __str__(self):
        s=show(self.a)
        try: return string_at(s).decode()
        finally: release(s)
    def __bool__(self):
        b=empty(self.a)
        if b not in (0,1): raise RuntimeError('isl test error')
        return not b
    def __or__(self,o): return Set(join(copy(self.a),copy(o.a)))
    def __and__(self,o): return Set(meet(copy(self.a),copy(o.a)))
    def __sub__(self,o): return Set(minus(copy(self.a),copy(o.a)))
    def small(self): return Set(reduce_set(copy(self.a)))
    def drop(self,start,count=1): return Set(project(copy(self.a),3,start,count))
    def map(self,m):
        r=readmap(ctx,m.encode())
        if not r: raise ValueError(m)
        return Set(apply(copy(self.a),r))
    def witness(self): return Set(from_basic(sample(copy(self.a))))
