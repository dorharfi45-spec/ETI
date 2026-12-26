# run before geometry.txt: Hebrew of the sketches that detabase.html draws
p='Files/content/he.json'; s=open(p,encoding='utf8').read(); import json
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('  "<b>Area = (√3/4)·s²</b>": "<b>שטח = (√3/4)·s²</b>",','  "Area <code>S = (√3)/4 · s²</code>, where <code>s</code> is the side": "שטח <code>S = (√3)/4 · s²</code>, כאשר <code>s</code> היא הצלע",')
r('  "degrees": "מעלות",','  "degrees": "מעלות",\n  "hyp": "יתר",\n  "opp": "מול",\n  "adj": "ליד",')
json.loads(s); open(p,'w',encoding='utf8').write(s)
