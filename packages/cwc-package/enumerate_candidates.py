"""Complete Gosper enumeration, bounded in small batches; optional NumPy/Numba."""
import math
import sys
import time

def enumerate_all(core,n,weight,distance,max_seconds=300):
    import numpy as np
    from numba import njit,types
    from numba.extending import intrinsic
    @intrinsic
    def popcount32(context,x):
        signature=types.uint32(types.uint32)
        def emit(context,builder,sig,args):
            function=builder.module.declare_intrinsic('llvm.ctpop',[args[0].type])
            return builder.call(function,args)
        return signature,emit
    @njit
    def batch(core,start,limit,end,intersection_limit):
        x=np.uint64(start);visited=0;found=[]
        while x<end and visited<limit:
            good=True
            for word in core:
                if popcount32(np.uint32(x)&word)>intersection_limit:
                    good=False;break
            if good:found.append(np.uint32(x))
            visited+=1
            low=x&(np.uint64(0)-x);nxt=x+low
            x=(((nxt^x)>>np.uint64(2))//low)|nxt
        return x,visited,found
    if not 0<weight<n<=32 or distance%2:raise ValueError('Unsupported enumeration parameters')
    words=np.array(core,dtype=np.uint32);start=np.uint64((1<<weight)-1);end=np.uint64(1<<n)
    threshold=(2*weight-distance)//2
    compile_start=time.perf_counter();batch(words,start,1,end,threshold)
    compile_seconds=time.perf_counter()-compile_start
    x=start;visited=0;candidates=[];began=time.perf_counter();checkpoint=0
    while x<end and time.perf_counter()-began<max_seconds:
        x,count,found=batch(words,x,2_000_000,end,threshold)
        visited+=count;candidates.extend(map(int,found))
        if visited//50_000_000>checkpoint:
            checkpoint=visited//50_000_000
            print(f'Enumerated {visited:,} / {math.comb(n,weight):,}',file=sys.stderr,flush=True)
    return {'complete':bool(x>=end and visited==math.comb(n,weight)),'visited':visited,
            'space_size':math.comb(n,weight),'candidates':candidates,
            'elapsed_seconds':round(time.perf_counter()-began,6),'jit_seconds':round(compile_seconds,6)}
