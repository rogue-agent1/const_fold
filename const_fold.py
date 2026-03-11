#!/usr/bin/env python3
"""Constant folding optimization pass."""
import sys, re
def const_fold(code):
    lines=code.strip().split('\n'); consts={}; optimized=[]
    for line in lines:
        line=line.strip()
        if '=' in line and not line.startswith(('if','print','return')):
            lhs,rhs=line.split('=',1); lhs,rhs=lhs.strip(),rhs.strip()
            # Substitute known constants
            for var,val in consts.items():
                rhs=re.sub(rf'\b{var}\b',str(val),rhs)
            # Try to evaluate
            try:
                result=eval(rhs,{"__builtins__":{}},{}); consts[lhs]=result
                optimized.append(f"{lhs} = {result}  # folded from: {line.split('=',1)[1].strip()}")
                continue
            except: pass
        else:
            for var,val in consts.items():
                line=re.sub(rf'\b{var}\b',str(val),line)
        optimized.append(line)
    return '\n'.join(optimized)
code="""x = 3
y = 4
z = x + y
w = z * 2
a = w + 1
print(a)"""
print("Before:"); print(code); print("\nAfter constant folding:")
print(const_fold(code))
