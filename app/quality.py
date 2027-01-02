"""Retrieval reranking and citation cleanup."""
import os, re
from functools import lru_cache

RERANK_MODEL = os.getenv("RERANK_MODEL", "cross-encoder/ms-marco-MiniLM-L-6-v2")  # empty disables
CANDIDATES = 20
PAPER_REF = re.compile(r"[ \t]?\[\d{1,3}(?:\s*[,–-]\s*\d{1,3})*\]")
REFUSAL = re.compile(
    r"\b(sources?|paper|documents?|passages?|(given|provided) (text|information))\b[^.]{0,40}"
    r"\b(do(es)? not|don't|doesn't)\b[^.]{0,25}\b(contain|mention|provide|include|specify|say|state|report|give)|"
    r"\b(could not|cannot|can't) be determined\b|"
    r"\b(is|are|was|were) not (directly )?(mentioned|specified|provided|stated|reported|included)\b", re.I)
FIGURE = re.compile(r"\bfig(?:ure|\.)?\s*(\d+)", re.I)

def figure_number(question):
    m = FIGURE.search(question)
    return int(m[1]) if m else None

def is_figure(description, number):
    return bool(re.search(rf"Caption:\s*fig(?:ure|\.)?\s*{number}(?!\d)", description, re.I))

def is_bibliography(headings):
    return any(re.fullmatch(r"\W*([ivx\d]+\.\s*)?(references|bibliography)\W*", h.strip(), re.I) for h in headings)

def strip_paper_refs(text):
    """The paper's own [n] references look like source citations to the model."""
    return PAPER_REF.sub("", text)

def windows(text, size=1200, step=900):
    """The reranker reads at most 512 tokens, so long chunks are scored in overlapping parts."""
    return [text[i:i + size] for i in range(0, max(len(text) - (size - step), 1), step)]

@lru_cache
def reranker():
    from transformers import AutoModelForSequenceClassification, AutoTokenizer
    return (AutoTokenizer.from_pretrained(RERANK_MODEL),
            AutoModelForSequenceClassification.from_pretrained(RERANK_MODEL).eval())

def score(question, passages):
    import torch
    tok, model = reranker()
    batch = tok([question] * len(passages), passages, padding=True, truncation=True, max_length=512, return_tensors="pt")
    with torch.no_grad():
        return model(**batch).logits[:, 0].tolist()

def rerank(question, items, top, scorer=score):
    """items: (id, text) in hybrid order. Returns the best ids."""
    if not RERANK_MODEL or not items:
        return [i for i, _ in items[:top]]
    pairs = [(i, w) for i, text in items for w in windows(text)]
    best = {}
    for (i, _), s in zip(pairs, scorer(question, [w for _, w in pairs])):
        best[i] = max(s, best.get(i, s))
    return sorted(best, key=best.get, reverse=True)[:top]

NUMBERS = r"(\d+(?:\s*,\s*\d+)*)"
# "[SOURCE 1]", "[Source [1]]", "[Sources 1, 2]", or the bare label "SOURCE [1]"
LONG_TAG = re.compile(rf"\[\s*(?i:sources?)\s*\[?{NUMBERS}\]?\s*\]|\bSOURCES?\s*\[{NUMBERS}\]")

def clean_citations(answer, n_sources):
    """[1, 2] becomes [1][2]; numbers that match no source are removed."""
    def fix(m):
        refs = "".join(f"[{x}]" for x in re.findall(r"\d+", m[2]) if 0 < int(x) <= n_sources)
        return m[1] + refs if refs else ""
    answer = LONG_TAG.sub(lambda m: f"[{m[1] or m[2]}]", answer)
    return re.sub(r"([ \t]?)\[(S?\d+(?:\s*,\s*S?\d+)*)\]", fix, answer)

def needs_citations(answer):
    return not re.search(r"\[\d+\]", answer) and not REFUSAL.search(answer)