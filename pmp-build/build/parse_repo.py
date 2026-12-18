import re, json
raw = open("/home/claude/work/repo.txt", encoding="utf-8").read()
start = raw.index("RECENT COMMONLY QUESTIONED  TOPIC FOR PMP")
head, body = raw[:start], raw[start:]

def md(s):
    s = s.replace("\\", "")
    s = re.sub(r"\*\*|__|^#+\s*|!\[\]\[image\d+\]", "", s, flags=re.M)
    s = re.sub(r"[⁠​ ]", " ", s)
    s = re.sub(r"^\s*[\*•]\s*", "", s, flags=re.M)
    s = re.sub(r"[ \t]+", " ", s)
    return s

# links
links = []
for m in re.finditer(r"\[([^\]]+)\]\((https?://[^)]+)\)|(?<!\()(https?\\?://\S+)", head):
    url = (m.group(2) or m.group(3)).replace("\\", "")
    links.append(url)
lines = [l.strip() for l in md(head).split("\n") if l.strip()]

# split body into blocks at lines that look like a question start (contain '?' or long sentence) - use 'Correct Answer' as anchor
text = md(body)
L = [l.strip() for l in text.split("\n")]
blocks, cur = [], []
for l in L:
    if not l:
        cur.append(""); continue
    cur.append(l)
txt = "\n".join(cur)
txt = re.sub(r"\n{2,}", "\n\n", txt)
paras = txt.split("\n\n")
json.dump({"links_head": lines, "paras": paras}, open("/home/claude/build/repo_paras.json", "w"), ensure_ascii=False, indent=0)
print(len(paras))
for i, p in enumerate(paras):
    print(f"[{i}]", p[:150].replace("\n", " | "))
