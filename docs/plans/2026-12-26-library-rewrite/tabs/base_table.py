# run before trig.txt: the numbers of the two angle tables become maths (in Hebrew "√3/2" was drawn as "3/2√")
import re, json
p='Files/content/eti.html'; s=open(p,encoding='utf8').read()
def cell(m):
    x=m[1]
    if not re.search('[√π]',x): return m[0]
    a=x.split('/'); a[0]='(%s)'%a[0] if len(a)>1 and len(a[0])>1 else a[0]
    return '<td><code>%s</code></td>'%'/'.join(a)
def fix(s,cid):
    i=s.index('data-id="%s'%cid); a=s.index('<table',i); b=s.index('</table>',a)
    return s[:a]+re.sub(r'<td>([^<]*)</td>',cell,s[a:b])+s[b:]
for c in ('s2:exact-values','s3:degrees0'): s=fix(s,c)
open(p,'w',encoding='utf8').write(s)
p='Files/content/he.json'; s=open(p,encoding='utf8').read(); s=s.replace('"החתיכה ש־arcsin משתמשת בה"','"הקטע של arcsin"'); s=s.replace('  "degrees": "מעלות",','  "degrees": "מעלות",\n  "in degrees": "במעלות",',1); json.loads(s); open(p,'w',encoding='utf8').write(s)
