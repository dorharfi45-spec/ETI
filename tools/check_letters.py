"""Finds letters that a card uses but never explains (docs/CONTENT-RULES.md, rule 2). Needs lxml.
usage: check_letters.py [tab …]     e.g. check_letters.py mec11 mec12"""
import re, sys, unicodedata
from lxml import html
UNIT = r"kWh|kJ|kg|km|cm|mm|kW|Hz|Pa|rad|mol|min|J|N|W|V|A|C|K|T|Ω|F|m|s|h"
FUNC = r"arcsin|arccos|arctan|sinh|cosh|tanh|sin|cos|tan|cot|sec|csc|log|ln|lim|max|min|det"
SAYS = re.compile(r"^\s*(?:\([^)]*\)\s*)?(?:is|are|means|—|=\s*the)\b|^\s*—")

def letters(code):
    s = unicodedata.normalize("NFD", code)
    s = re.sub(r"([\d⁰-⁹²³])\s*(?:%s)(?:[⁰-⁹²³⁻]*)(?:\s*[/·]\s*\(?(?:%s)[²³]?(?:·(?:%s))?\)?)*(?![A-Za-z])" % (UNIT, UNIT, UNIT), r"\1 ", s)
    s = re.sub(r"\b(?:%s)\b" % FUNC, " ", s)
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

def main():
    want = sys.argv[1:]; bad = n = 0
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
