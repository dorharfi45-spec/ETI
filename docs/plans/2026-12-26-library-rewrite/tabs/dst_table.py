# one-off, before dst.txt: the cells of the "what each change does" table become maths (they were scrambled in Hebrew)
p='Files/content/eti.html'; s=open(p,encoding='utf8',newline='').read()
i=s.index('<div data-id="dst11:summary-what'); a=s.index("data-table='",i)+12; e=s.index("'",a); t=s[a:e]
if '"`+a`"' not in t:
    for x in ['+a','×b','×|b|','×|b| / ×b²','s / s²','x̄','Mo','Md']:
        t=t.replace('"%s"'%x,'"`%s`"'%{'×b':'× b','×|b|':'× |b|','s / s²':'s','×|b| / ×b²':'× |b|'}.get(x,x))
    open(p,'w',encoding='utf8',newline='').write(s[:a]+t+s[e:])
# the colours of the counting tree, in Hebrew
p='Files/content/he.json'; s=open(p,encoding='utf8',newline='').read(); a='  "defective": "פגום",'
if '"green": ' not in s:
    nl='\r\n' if '\r\n' in s else '\n'; assert s.count(a)==1
    s=s.replace(a,a+nl+nl.join('  "%s": "%s",'%x for x in (('red','אדום'),('green','ירוק'),('blue','כחול')) if '"%s": '%x[0] not in s)); open(p,'w',encoding='utf8',newline='').write(s)
