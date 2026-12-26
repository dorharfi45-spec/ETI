"""Writes library cards and methods in both languages from one source (see docs/CONTENT-RULES.md).

A block is (kind, english, hebrew); `math` in backticks, **bold**. Kinds:
  eq    a line of the formula list        sym   a line of the "What each letter means" list
  p     an explanation paragraph          li    a line of a list inside the explanation
  desc  a plain paragraph                 raw   HTML kept as is (a picture, a table); hebrew is unused
Hebrew text must use exactly the same `math` pieces as the English, in any order.
"""
import json, re, html
from html.parser import HTMLParser
ETI, HE = "Files/content/eti.html", "Files/content/he.json"
LETTERS = "What each letter means"

def _en(s):
    s = re.sub(r"`([^`]+)`", lambda m: "\0" + html.escape(m[1], quote=False) + "\1", s)
    s = re.sub(r"&(?!\w+;)", "&amp;", s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s).replace("\0", "<code>").replace("\1", "</code>")

def _he(en, he):
    codes = re.findall(r"`([^`]+)`", en)
    def at(m):
        if m[1] not in codes: raise SystemExit("Hebrew uses math that is not in the English: %r in %r" % (m[1], he))
        return "⟦%d⟧" % codes.index(m[1])
    out = re.sub(r"`([^`]+)`", at, he)
    lost = set(range(len(codes))) - {int(n) for n in re.findall(r"⟦(\d+)⟧", out)} - {i for i, c in enumerate(codes) if codes.index(c) != i}
    if lost: raise SystemExit("Hebrew leaves out %r: %r" % ([codes[i] for i in lost], he))
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)

def card(cid, title, tags, blocks, kw=None):
    """-> (html, hebrew blocks)"""
    wrap = {"eq": '<ul class="idlist">', "sym": '<ul class="letters" data-cpart="desc" data-label="%s">' % LETTERS, "li": '<ul data-cpart="expl">'}
    h = ['<div data-id="%s" class="card" data-tags="%s"%s>' % (cid, tags, ' data-kw="%s"' % kw if kw else ""), "  <h4>%s</h4>" % title]
    syms = [x for x in blocks if x[0] == "sym"]                 # one letter list per card, where its first letter stands
    if syms: i = blocks.index(syms[0]); blocks = blocks[:i] + syms + [x for x in blocks[i:] if x[0] != "sym"]
    b, open_ = [None], None
    for kind, en, he, *kept in blocks:                          # kept: a line taken over from the old card, already HTML
        E, H = (en, he) if kept else (_en(en), None if kind == "raw" else _he(en, he))
        if open_ and open_ != kind: h.append("  </ul>"); open_ = None
        if kind == "raw": h.append("  " + en); b.extend(he or []); continue   # he: the cells of a plain <table>, which count as lines
        if kind in wrap:
            if not open_: h.append("  " + wrap[kind]); open_ = kind
            h.append("    <li>%s</li>" % E)
        else: h.append(('  <p class="muted">%s</p>' if kind == "p" else "  <p>%s</p>") % E)
        b.append(H)
    if open_: h.append("  </ul>")
    return "\n".join(h + ["</div>"]), b

def replace_pane(pane, heading_num, heading, cards):
    """cards: [(id, title, hebrew title, tags, blocks, keywords or None)] in reading order"""
    t = open(ETI, encoding="utf8").read(); j = json.load(open(HE, encoding="utf8"))
    out = []
    for cid, title, htitle, tags, blocks, kw in cards:
        h, b = card(cid, title, tags, blocks, kw)
        out.append(h); j["cards"][cid] = dict({"b": b}); j["names"][title] = htitle
    new = '<section class="pane" id="pane-%s">\n<h2><span class="num">%s</span>%s</h2>\n%s\n</section>' % (pane, heading_num, heading, "\n".join(out))
    t2, n = re.subn(r'<section class="pane" id="pane-%s">.*?</section>' % pane, lambda m: new, t, flags=re.S)
    assert n == 1, pane
    save(t2, j)

def edit_method(mid, texts):
    """texts: {part id: (old english, new english, new hebrew)}; raises the method's version by one"""
    t = open(ETI, encoding="utf8").read(); j = json.load(open(HE, encoding="utf8"))
    i = t.index('{ "id": "%s"' % mid); e = t.find('\n{ "id": "pp_', i + 5); e = e if e > 0 else t.index("</script>", i)
    m = t[i:e]
    m = re.sub(r'"v": (\d+)', lambda x: '"v": %d' % (int(x[1]) + 1), m, count=1)
    for pid, (old, new, he) in texts.items():
        a = m.index('"id": "%s"' % pid); q = '"text": ' + json.dumps(old, ensure_ascii=False)
        k = m.index(q, a); assert k - a < 250, pid
        m = m[:k] + '"text": ' + json.dumps(new, ensure_ascii=False) + m[k + len(q):]
        j["text"][new] = he
        if '"text": ' + json.dumps(old, ensure_ascii=False) not in t[:i] + m + t[e:]: j["text"].pop(old, None)
    save(t[:i] + m + t[e:], j)

def save(t, j):
    open(ETI, "w", encoding="utf8").write(t)
    open(HE, "w", encoding="utf8").write(json.dumps(j, ensure_ascii=False, indent=1) + "\n")

# ---- tabs written as text files (a shorter way to write replace_pane) ----
# @<card id>                      a card, in reading order; its title, tags and keywords stay as they are
# title English || Hebrew         a new title (the old one is kept as a keyword)      tags A, B      kw a, b
# = / * / p / - / d  English || Hebrew        eq, sym, p, li, desc (see the top of this file)
# * $key                          a letter from the dictionary: `$key English || Hebrew` lines at the top or in letters.txt
# k 4                             the card's old line 4 (its paragraphs and list lines, those of a tool not counted), both languages
# k= 4 / kd 4 / kp 4 / k- 4       the same, made a formula line, a plain line, an explanation or a list line
# tools                           the card's sliders, solvers and their buttons, as they are (the app finds them by id)
# whole                           a tool that is a card by itself (class="tool"): kept as it is; only * lines may follow
# svg 0 / table 0 / tree 0        the card's old picture, table or tree number 0, as it is; `svg 0 of <card id>` from another card
# !<method id> <part id>          then * lines: the letters go at the end of that part's text
# +<part id> English || Hebrew    under a ! line: that part's text is replaced (\n for a new line)
class _Tree(HTMLParser):
    """every element of a piece of HTML with its place: [tag, attrs, start, inner start, inner end, end, parent]"""
    def __init__(self, src):
        super().__init__(convert_charrefs=False); self.els, self.open_ = [], []; self.at0 = [0]
        for l in src.split("\n"): self.at0.append(self.at0[-1] + len(l) + 1)
        self.src = src; self.feed(src); self.close()
    def _pos(self): l, c = self.getpos(); return self.at0[l - 1] + c
    def handle_starttag(self, tag, attrs):
        p = self._pos(); e = p + len(self.get_starttag_text()); self.els.append([tag, dict(attrs), p, e, e, e, self.open_[-1] if self.open_ else None])
        if tag not in ("input", "br", "img", "hr"): self.open_.append(self.els[-1])
    def handle_startendtag(self, tag, attrs):
        p = self._pos(); e = p + len(self.get_starttag_text()); self.els.append([tag, dict(attrs), p, e, e, e, self.open_[-1] if self.open_ else None])
    def handle_endtag(self, tag):
        while self.open_:
            x = self.open_.pop(); x[4] = self._pos(); x[5] = self.src.index(">", x[4]) + 1
            if x[0] == tag: break

def _heb(e):                                                    # HE_BLOCKS in detabase.html: what he.json's "b" counts
    c = (e[1].get("class") or "").split(); return e[0] in ("h4", "h3", "h5", "p", "li", "td", "th", "dt", "dd", "figcaption", "summary", "caption", "label") or "tool-title" in c or "note" in c

def _old(t, cid):
    m = re.search(r'<div data-id="%s".*?(?=\n\s*<div data-id=|\n</section>)' % re.escape(cid), t, re.S)
    if not m: return None
    els = _Tree(m[0]).els; card = els[0]; src = m[0][:card[5]]; blocks = []
    for e in els[1:]:
        up = e[6]
        while up is not card and up is not None and not _heb(up): up = up[6]
        if _heb(e) and up is card: blocks.append(e)
    def cells(e): return [n for n, x in enumerate(blocks) if e[2] <= x[2] < e[5]]
    raw = {"svg": [], "table": [], "tree": [], "tool": []}; lines, at_, plain = [], [], []
    def line(e, kind): lines.append((kind, src[e[3]:e[4]].strip())); at_.append(blocks.index(e))
    for e in els[1:]:
        if e[6] is not card: continue
        c = (e[1].get("class") or "").split(); h = src[e[2]:e[5]]
        if e[0] == "h4": continue
        if e[0] == "p": line(e, "p" if "muted" in c else "desc")
        elif e[0] in ("ul", "ol"):
            for x in els:
                if x[6] is e and x[0] == "li": line(x, "eq" if "idlist" in c else "sym" if "letters" in c else "li")
        elif e[0] == "svg": raw["svg"].append(h)
        elif "bi-table" in c: raw["table"].append(h)
        elif "bi-tree" in c: raw["tree"].append(h)
        elif e[0] == "table": plain.append((h, cells(e)))
        else: raw["tool"].append((h, cells(e)))                   # a slider, a solver, its buttons
    title = re.search(r'<h4>(.*?)</h4>|<p class="tool-title">(.*?)</p>', src, re.S)
    return dict(raw, src=src, at=at_, plain=plain, lines=lines, n=len(blocks), whole="card" not in (card[1].get("class") or "").split(), svgs=re.findall(r"<svg.*?</svg>", src, re.S),
                title=title[1] or title[2], tags=card[1].get("data-tags") or "", kw=card[1].get("data-kw") or "")

def _was(t, pane, ids):
    """notes a tab's order before it changes: devices that saved it as the default then follow the new one (followCardOrder)"""
    i = t.index('id="biLinks">') + 13; e = t.index("</script>", i); d = json.loads(t[i:e]); w = d.setdefault("was", {}).setdefault(pane, [])
    if ids not in w: w.append(ids)
    return t[:i] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + t[e:]

KIND = {"=": "eq", "*": "sym", "p": "p", "-": "li", "d": "desc"}
def _same(t):
    """A method step that is only a formula has no Hebrew entry: it is the same in both languages."""
    if re.search(r"[A-Za-z]{2,}", re.sub(r"`[^`]*`", "", t)): raise SystemExit("no Hebrew for: " + t)
    return t


def build(path, letters=None):
    """writes the tabs and methods of a text file; each tab must list all its cards"""
    t = open(ETI, encoding="utf8").read(); j = json.load(open(HE, encoding="utf8"))
    t = re.sub(r'<div ((?:(?!data-id=)[\w-]+="[^"]*" )+)(data-id="[^"]+")>', lambda m: "<div %s %s>" % (m[2], m[1].strip()), t)   # the id first, as every other card
    home = {c: m[1] for m in re.finditer(r'<section class="pane[^"]*" id="pane-(\w+)">(.*?)</section>', t, re.S) for c in re.findall(r'<div data-id="([^"]+)"', m[2])}
    D, cards, meth, cur = {}, [], [], None
    def two(s, n):
        if " || " not in s: raise SystemExit("line %d: no Hebrew: %s" % (n, s[:80]))
        return [x.strip() for x in s.split(" || ", 1)]
    for f in ([letters] if letters else []) + [path]:
        for n, l in enumerate(open(f, encoding="utf8"), 1):
            l = l.rstrip("\n").strip()
            if not l or l.startswith("#"): continue
            if l[0] == "$": k, r = l[1:].split(" ", 1); D[k] = two(r, n); continue
            if l[0] == "@":
                cid = l[1:].strip(); old = _old(t, cid); cur = {"id": cid, "old": old, "b": [], "title": None, "kw": old and old["kw"], "tags": old and old["tags"]}; cards.append(cur); continue
            if l[0] == "!": cur = dict(zip(("m", "part"), l[1:].split()), b=[], texts={}); meth.append(cur); continue
            c, r = (l + " ").split(" ", 1); r = r.strip()
            if c[0] == "+": cur["texts"][c[1:]] = [x.replace("\\n", "\n") for x in two(r, n)]
            elif c == "title": cur["title"] = two(r, n)
            elif c in ("tags", "kw"): cur[c] = r
            elif c in ("k", "k=", "kd", "kp", "k-"):
                for i in r.split():
                    if int(i) > len(cur["old"]["lines"]): raise SystemExit("%s has no line %s" % (cur["id"], i))
                    kind, en = cur["old"]["lines"][int(i) - 1]; kind = KIND.get(c[1:], kind); cur["b"].append((kind, en, (j["cards"][cur["id"]]["b"] + [None] * 99)[cur["old"]["at"][int(i) - 1]], "kept"))
            elif c == "whole": cur["whole"] = True
            elif c == "tools":
                for h, ns in cur["old"]["tool"]: cur["b"].append(("raw", h, [(j["cards"][cur["id"]]["b"] + [None] * 99)[n] for n in ns]))
            elif c in ("svg", "table", "tree"):
                a = r.split(" of "); src = _old(t, a[1].strip()) if len(a) > 1 else cur["old"]
                if c == "table" and not src["table"]:
                    h, ns = src["plain"][int(a[0])]; cur["b"].append(("raw", h, [(j["cards"][a[1].strip() if len(a) > 1 else cur["id"]]["b"] + [None] * 99)[n] for n in ns])); continue
                cur["b"].append(("raw", src[c][int(a[0])], None))
            elif c in KIND:
                en, he = D[r[1:]] if r[0] == "$" else two(r, n); cur["b"].append((KIND[c], en, he))
            else: raise SystemExit("line %d: %s" % (n, l[:80]))
    panes = {}
    for c in cards: panes.setdefault(home.get(c["id"]) or c["id"].split(":")[0], []).append(c)   # a card stays in the tab it is in, whatever its id says
    for pane, cs in panes.items():
        sec = re.search(r'<section class="pane[^"]*" id="pane-%s">\n<h2[^>]*>.*?</h2>\n(.*?)</section>' % pane, t, re.S)
        have = re.findall(r'<div data-id="([^"]+)"', sec[1]); lost = set(have) - {c["id"] for c in cs}
        if lost: raise SystemExit("%s: cards left out: %s" % (pane, lost))
        out = []
        for c in cs:
            old = c["old"]
            if c.get("whole"):                                    # a tool that is a card by itself: only a letter list is added at its end
                o = j["cards"].setdefault(c["id"], {"b": []}); ls = [x for x in c["b"] if x[0] == "sym"]
                if "letters" in old["src"] or len(ls) != len(c["b"]): raise SystemExit("whole: " + c["id"])
                o["b"] = (o["b"] + [None] * 99)[:old["n"]] + [_he(x[1], x[2]) for x in ls]
                box = '  <ul class="letters" data-label="%s">\n%s\n  </ul>\n' % (LETTERS, "\n".join("    <li>%s</li>" % _en(x[1]) for x in ls)) if ls else ""
                out.append(old["src"][:old["src"].rindex("</div>")] + box + "</div>"); continue
            if not c["title"]: title = old["title"]
            else:
                title, ht = c["title"]; j["names"][title] = ht
                if old and old["title"] != title and old["title"] not in (c["kw"] or ""): c["kw"] = ", ".join(x for x in (c["kw"], old["title"]) if x)
            h, b = card(c["id"], title, c["tags"], c["b"], c["kw"]); out.append(h); new = {"b": b}
            was = (j["cards"].get(c["id"]) or {}).get("s")
            svgs = [v for x in c["b"] if x[0] == "raw" for v in re.findall(r"<svg.*?</svg>", x[1], re.S)]
            if was:
                if svgs == old["svgs"]: new["s"] = was
                else: print("picture labels in Hebrew dropped:", c["id"], was)
            j["cards"][c["id"]] = new
        now = [c["id"] for c in cs]
        if [x for x in now if x in have] != have: t2 = _was(t, pane, have); sec = re.search(sec.re, t2); t = t2
        t = t[:sec.start(1)] + "\n".join(out) + "\n" + t[sec.end(1):]
    save(t, j)
    for m in meth:
        src = json.loads(t[t.index('id="biMethods">') + 15:t.index("</script>", t.index('id="biMethods">'))])
        parts = {p["id"]: p["text"] for x in src if x["id"] == m["m"] for p in x["parts"]}
        tx = {k: (parts[k], v[0], v[1]) for k, v in m["texts"].items()}
        o, en, he = tx.get(m["part"]) or (parts[m["part"]], parts[m["part"]], j["text"].get(parts[m["part"]]) or _same(parts[m["part"]]))
        if "### " + LETTERS in o and m["part"] not in tx: raise SystemExit("already has letters: " + m["part"])
        for k, e, h in m["b"]: _he(e, h)
        if m["b"]:
            en += "\n### " + LETTERS + "\n" + "\n".join("- " + x[1] for x in m["b"]); he += "\n### מה כל אות אומרת\n" + "\n".join("- " + x[2] for x in m["b"])
        tx[m["part"]] = (o, en, he); edit_method(m["m"], tx)
        t = open(ETI, encoding="utf8").read(); j = json.load(open(HE, encoding="utf8"))
