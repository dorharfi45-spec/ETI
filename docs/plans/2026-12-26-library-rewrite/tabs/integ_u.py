# One-off: the course book writes u for substitution; the method "Integration by substitution" wrote t. Run before integ-methods.txt.
import json, re, sys
ETI, HE = "Files/content/eti.html", "Files/content/he.json"
t = open(ETI, encoding="utf8", newline="").read(); raw = open(HE, encoding="utf8", newline="").read(); j = json.loads(raw)
def m(x): return re.sub(r"(?<![A-Za-z])(d?)t(?![A-Za-z])", r"\1u", x).replace("eᵗ", "e^(u)")
def f(x): return re.sub(r"`[^`]*`", lambda k: m(k[0]), x)
old = re.findall(r'\{ "id": "st_bi_insub\d+".*', t); n = 0
ren = {}
for l in old:
    p = json.loads(l.rstrip().rstrip(",")); new = l
    for k in ("name", "text"):
        v = m(p[k]) if k == "name" else f(p[k])
        if v != p[k]:
            a = json.dumps(p[k], ensure_ascii=False); assert l.count('"%s": %s' % (k, a)) == 1, a
            new = new.replace('"%s": %s' % (k, a), '"%s": %s' % (k, json.dumps(v, ensure_ascii=False))); ren[p[k]] = v
    t = t.replace(l, new); n += 1
for a, b in ren.items():
    hit = 0
    for sec in j.values():
        if isinstance(sec, dict) and a in sec and isinstance(sec[a], str):
            h = sec[a]; h2 = f(h)
            if "`" not in a: h2 = m(h2)
            q = lambda s: json.dumps(s, ensure_ascii=False)
            assert raw.count(q(a) + ": " + q(h)) == 1, a; raw = raw.replace(q(a) + ": " + q(h), q(b) + ": " + q(h2)); hit += 1
    print(hit, a[:40].replace("\n", "/"), "->", b[:40].replace("\n", "/"))
json.loads(raw); open(ETI, "w", encoding="utf8", newline="").write(t); open(HE, "w", encoding="utf8", newline="").write(raw)
