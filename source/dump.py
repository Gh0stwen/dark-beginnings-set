import re,ast
A={}
for f in ['mk18','mk10','mk20','mk30','mk40','mk50']:
    t=open(f+'.py').read(); i=[m.start() for m in re.finditer(r"C=\[\n",t)][0]; j=t.find('\n]\n',i)
    raw=t[i+2:j+2]
    if "C='''" in t[:i]: raw=ast.literal_eval("'''"+raw.replace("'''","")+"'''") if False else raw.replace('\\\\','\\').replace("\\\\","\\")
    try: L=eval(raw)
    except Exception as e:
        L=eval(eval("'''"+t[i+2:j+2]+"'''"))
    for c in L:
        if c[1] in A: continue
        A[c[1]]=c
if __name__=='__main__':
    import sys
    print(len(A))
    for n,c in sorted(A.items(),key=lambda x:('WUBRGMAL'.index(x[1][0]),x[0])): print(f"[{c[0]}] {n} | {c[2]} | {c[3]} | {c[4]} | {c[6]}\n    "+c[5].replace('\n',' // '))
