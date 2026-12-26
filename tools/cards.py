"""Writes library cards and methods in both languages from one source (see docs/CONTENT-RULES.md).

A block is (kind, english, hebrew); `math` in backticks, **bold**. Kinds:
  eq    a line of the formula list        sym   a line of the "What each letter means" list
  p     an explanation paragraph          li    a line of a list inside the explanation
  desc  a plain paragraph                 raw   HTML kept as is (a picture, a table); hebrew is unused
Hebrew text must use exactly the same `math` pieces as the English, in any order.
"""
import json, re, html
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
    b, open_ = [None], None
    for kind, en, he in blocks:
        if open_ and open_ != kind: h.append("  </ul>"); open_ = None
        if kind == "raw": h.append("  " + en); continue
        if kind in wrap:
            if not open_: h.append("  " + wrap[kind]); open_ = kind
            h.append("    <li>%s</li>" % _en(en))
        else: h.append(('  <p class="muted">%s</p>' if kind == "p" else "  <p>%s</p>") % _en(en))
        b.append(_he(en, he))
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
