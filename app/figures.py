"""Decides how images appear in an answer: a short caption, and open only when they are relevant."""
import re

ASKS_FOR_VISUAL = re.compile(r"\b(figures?|fig\.|diagrams?|images?|pictures?|photos?|charts?|flowcharts?|illustrat\w*)", re.I)
NUMBER = re.compile(r"\bfig(?:ure|\.)?\s*(\d+)", re.I)
MAX_OPEN = 2

def label_of(description):
    """The document's own caption. The model's description is only for search."""
    found = re.findall(r"^Caption:\s*(.+)$", description, re.M)
    return " ".join(found[-1].split())[:160] if found else "Related figure"

def relevant(question, passage, label):
    number = NUMBER.match(label)
    if ASKS_FOR_VISUAL.search(question):
        asked = NUMBER.findall(question)
        return not asked or bool(number and number[1] in asked)
    if not number:
        return False
    # The caption line sits next to its figure, so only a mention in the running text counts.
    text = re.sub(r"^\s*fig(?:ure|\.)?\s*\d+\s*[:.|].*$", "", passage, flags=re.I | re.M)
    return number[1] in NUMBER.findall(text)

def present(blocks, sources, question):
    """Gives image blocks a label and an open flag, and drops repeats."""
    out, seen, opened = [], set(), 0
    for block in blocks:
        if block["type"] == "image":
            if block["url"] in seen:
                continue
            seen.add(block["url"])
            label = label_of(block.pop("caption"))
            passage = sources[int(block["source"][1:]) - 1]["text"]
            show = opened < MAX_OPEN and relevant(question, passage, label)
            opened += show
            block |= {"label": label, "open": show}
        out.append(block)
    return out
