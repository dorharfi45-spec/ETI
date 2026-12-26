"""Finds letters that a card uses but never explains (docs/CONTENT-RULES.md, rule 2). Needs lxml.
usage: check_letters.py [tab …]              e.g. check_letters.py mec11 mec12
       check_letters.py --methods [start …]  the same for methods, by the start of their id: --methods mec wav"""
import json, re, sys, unicodedata
from lxml import html
UNIT = r"g/cm³|g/mol|C/mol|μs|μF|pF|μJ|kΩ|kV|Wb|MeV|eV|nF|μC|nC/m|nC|MHz|atm|nm|kWh|hp|°C|kJ|kg|km|cm|mm|kW|Hz|Pa|rad|mol|min|J|N|W|V|A|C|K|T|Ω|F|m|s|h"
FUNC = r"arcsin|arccos|arctan|sinh|cosh|tanh|sin|cos|tan|cot|sec|csc|log|ln|lim|max|min|det"
SAYS = re.compile(r"^\s*(?:\([^)]*\)\s*)?(?:is|are|means|—|=\s*the)\b|^\s*—")

# a unit written alone (`m/s²`, `kg/(m·s)`) has no letters to explain; one that could also be a formula (`F/m`) is not on this list
ALONE = re.compile(r"^[\s\d.()/·²³⁻¹]*(?:m[²³]|°C|(?:kg|km|cm|mm|kWh|kJ|kW|Hz|Pa|rad|mol|dyn|eV)|m/s|N/m|N·m|V/m|J/s|J/C|V/A|A·s|1/s|J/K|N/C)(?:[\s\d.()/·×=²³⁻¹]|kWh|kg|km|cm|mm|Hz|Pa|rad|mol|m|s|N|J|K|h|C|A|V)*$")
def letters(code):
    if ALONE.match(code): return set()
    s = unicodedata.normalize("NFD", code)
    s = re.sub(r"(\d) g$", r"\1", s)                               # ≈ 8.05 g: grams
    s = re.sub(r"\((?:eV|MeV|nm|u)\)|[A-Z][a-z]?[⁺⁻](?![\w¹²³])", "", s)                 # λ(nm) names its unit; Ag⁺ is an ion
    s = re.sub(r"^\s*(?:%s)\s*=(?=\s*\d)" % UNIT, "", s)  # `μC = 10⁻⁶ C` explains a unit
    s = re.sub(r"([\d⁰-⁹¹²³π])\s*(?:%s)(?:[⁰-⁹²³⁻]*)(?:\s*[/·]\s*\(?(?:%s)[²³]?(?:·(?:%s))?\)?)*(?![A-Za-z])" % (UNIT, UNIT, UNIT), r"\1 ", s)
    s = re.sub(r"(?<![A-Za-z])(?:%s)(?![A-Za-z])" % FUNC, " ", s)
    s = re.sub(r"_\([A-Za-z]{3,}\)", "", s)                       # a word as an index (W_net) explains itself
    s = re.sub(r"[A-Za-z]{4,}", " ", s)                           # words
    s = re.sub(r"(?<![A-Za-z])d(?=[a-zθφ])", "", s)               # dx: x is what has to be explained
    return set(re.findall(r"[A-Za-zΑ-Ωα-ω]", s))

def check(card):
    used, said = {}, set()
    for c in card.iter("code"):
        t = c.text_content(); inside = c.xpath("ancestor::ul[contains(@class,'letters')]")
        for x in letters(t): used.setdefault(x, t)
        if inside or SAYS.match(c.tail or ""): said |= letters(t)
    return {x: t for x, t in used.items() if x not in said}

def methods(want):
    t = open("Files/content/eti.html", encoding="utf8").read(); i = t.index('id="biMethods">') + 15; bad = n = 0
    for m in json.loads(t[i:t.index("</script>", i)]):
        if want and not m["id"].replace("pp_bi_", "").startswith(tuple(want)): continue
        n += 1; esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        text = re.sub(r"`([^`]+)`", r"<code>\1</code>", "\n".join(esc(p.get("text") or "") for p in m["parts"]))
        text = re.sub(r"### What each letter means\n((?:- .*(?:\n|$))+)", r"<ul class='letters'>\1</ul>", text)   # a letter list counts as in a card
        miss = check(html.fromstring("<div>" + text + "</div>"))
        if miss: bad += 1; print(m["id"], "—", ", ".join("%s (in %s)" % (k, v[:40]) for k, v in sorted(miss.items())))
    print("%d of %d methods use a letter they never explain" % (bad, n))
    sys.exit(1 if bad else 0)

def main():
    sys.stdout.reconfigure(encoding="utf8")
    want = sys.argv[1:]; bad = n = 0
    if want[:1] == ["--methods"]: methods(want[1:])
    doc = html.fromstring("<div>" + open("Files/content/eti.html", encoding="utf8").read() + "</div>")
    for card in doc.xpath("//section//*[@data-id]"):
        cid = card.get("data-id")
        if want and cid.split(":")[0] not in want: continue
        n += 1; miss = check(card)
        if miss:
            bad += 1; print(cid, "—", ", ".join("%s (in %s)" % (k, v[:40]) for k, v in sorted(miss.items())))
    print("%d of %d cards use a letter they never explain" % (bad, n))
    sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
