import re
SPLIT = re.compile(r"\b(?:then\b|(?:the )?(?:project manager|PM|project lead|team|scrum master|product owner)\s+(?:should|must|can|will|needs? to|has to)\b|should\b)", re.I)
FALL = re.compile(r",?\s*(?:the\s+)?(?:tne\s+)?(?:project manager|PM)\b", re.I)
def card(i, n, kind):
    t = i["body"].strip(); m = SPLIT.search(t, 15)
    if not (m and m.start() > 25 and len(t) - m.end() > 15):
        m = FALL.search(t, 15)
        if m and m.start() < 25: m = None
    letter = re.sub(r".*answer\s*", "", i["title"]).strip()
    if m:
        sit = t[:m.start()].strip(" ,")
        sit = re.sub(r"^(Where|When)\s+", "", sit); sit = re.sub(r"(\s+(a|an|the|and|so|to|then|that|which))+$", "", sit, flags=re.I).strip(" ,"); sit = sit[0].upper() + sit[1:]
        stem = f"{sit}.\n\nWhat should the project manager do?"
    else:
        stem = "Recall the key takeaway for this question from the video, then reveal it."
    return dict(id=f"acs-{kind}-{n}", n=n, stem=stem, options=[], reveal=f"Answer: {letter or '—'}\n\n{t}", why="")
def build(items):
    nb = sorted([i for i in items if i["src"] == "d-notebook"], key=lambda i: i["id"])
    crack = [i for i in nb if i["id"].startswith("nb-crack")]; shift = [i for i in nb if i["id"].startswith("nb-shift")]
    qn = lambda i: int(re.search(r"(\d+)", i["id"]).group(1))
    return ([card(i, qn(i), "crack") for i in crack], [card(i, qn(i), "shift") for i in shift])
