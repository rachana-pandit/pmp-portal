import re
FIX = {"acost": "a cost", "amember": "a member", "andeducate": "and educate", "arisk": "a risk", "aroot": "a root", "asenior": "a senior",
       "ata": "at a", "conducta": "conduct a", "geta": "get a", "ina": "in a", "inthe": "in the", "itis": "it is", "itreduces": "it reduces",
       "itwill": "it will", "notat": "not at", "ona": "on a", "runa": "run a", "seta": "set a", "witha": "with a", "pmis": "PM is",
       "egal": "legal", "uuser": "user", "pproduct": "product", "ad-hoe": "ad-hoc"}
def _fx(t):
    def rep(m):
        w = m.group(0); r = FIX.get(w.lower())
        if not r: return w
        return r[:1].upper() + r[1:] if w[0].isupper() else r
    return re.sub(r"[A-Za-z][A-Za-z-]*", rep, t)
def apply(quizzes):
    n = 0
    for z in quizzes:
        if not z["id"].startswith(("vmock", "most180")): continue
        for q in z["questions"]:
            for k in ("stem", "why", "reveal"):
                if q.get(k): nv = _fx(q[k]); n += nv != q[k]; q[k] = nv
            if q.get("options"): q["options"] = [_fx(o) for o in q["options"]]
    return n, FIX
