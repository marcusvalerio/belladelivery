import json
Z=json.load(open('z.json'))
def word(T,ov,dotgap=0,dot=True):
    xs=[];x=0;parts=[]
    def put(ch,x,cls=''):
        parts.append(f'<path{cls} transform="translate({x:.1f},0)" d="{Z[ch]["d"]}"/>')
    put('B',x);x+=Z['B']['adv']+T
    put('e',x);x+=Z['e']['adv']+T
    xl1=x;put('l',x)
    x=xl1+Z['l']['b'][2]-Z['l']['b'][0]-ov;put('l',x);x+=Z['l']['adv']+T
    put('a',x);x+=Z['a']['adv']+T+dotgap
    if dot: put('.',x,' class="dot"');x+=Z['.']['adv']
    return ''.join(parts),x
if __name__=='__main__':
    import sys
    rows=[]
    for T,ov in [(-30,0),(-30,20),(-30,40),(-10,30)]:
        g,w=word(T,ov)
        rows.append(f'<div style="margin:10px"><svg height="140" viewBox="0 -760 {w+40:.0f} 800"><g transform="scale(1,-1)" fill="#2C2224">{g.replace("class=\"dot\"","fill=\"#6E2430\"")}</g></svg> T={T} ov={ov}</div>')
    open('test.html','w').write('<body style="background:#FBF7F2">'+''.join(rows))
