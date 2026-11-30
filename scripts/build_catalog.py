"""Render the bilingual paper guides and the topic index in each README."""
import argparse
import datetime
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- catalog:start -->"
END = "<!-- catalog:end -->"
WORDS = {
    "en": {
        "catalog": "Paper catalog", "paper": "Paper and resources", "note": "What to look for",
        "contents": "Browse by topic", "topic": "Topic", "papers": "Papers",
        "focus": "Reading question", "home": "Home", "other": "中文目录", "compare": "Benchmark comparisons",
        "back": "Back to topics", "model": "Model release", "contribute": "Suggest a paper",
        "metadata": "Dates give the arXiv v1 month or, for other sources, the linked publication month. Names below are first authors. A linked venue identifies a proceedings record. Code and checkpoint links lead to selected author resources.",
        "code": "Code", "weights": "Weights", "project": "Project", "base": "Base", "thinking": "Thinking", "post-trained": "Post-trained", "instruct": "Instruct",
    },
    "zh": {
        "catalog": "论文目录", "paper": "论文与资源", "note": "这篇看什么",
        "contents": "按主题浏览", "topic": "方向", "papers": "篇数",
        "focus": "阅读问题", "home": "返回首页", "other": "English catalog", "compare": "实验原表对照",
        "back": "返回主题目录", "model": "模型发布", "contribute": "推荐论文",
        "metadata": "日期采用 arXiv 首版月份，其他来源采用所链接版本的发表月份。姓名为第一作者。会议链接指向已核实的正式收录页面。代码和权重链接指向作者资源。",
        "code": "代码", "weights": "权重", "project": "项目", "base": "基础权重", "thinking": "推理权重", "post-trained": "后训练权重", "instruct": "指令权重",
    },
}

def link(label, target):
    return f"[{label}]({target})"

def clean_cell(text):
    return text.replace("|", r"\|")

def by_language(language):
    if language == "zh":
        return "README.zh-CN.md", "papers.zh-CN.md", "papers.md"
    return "README.md", "papers.md", "papers.zh-CN.md"

def validate(data):
    topics = [topic["id"] for topic in data["topics"]]
    if len(topics) != len(set(topics)):
        raise ValueError("Duplicate topic ID")
    ids, titles, urls = set(), set(), set()
    for paper in data["papers"]:
        key = "".join(ch for ch in paper["title"].casefold() if ch.isalnum())
        if paper["id"] in ids or key in titles or paper["url"] in urls:
            raise ValueError(f"Duplicate paper: {paper['title']}")
        ids.add(paper["id"])
        titles.add(key)
        urls.add(paper["url"])
        if paper["category"] not in topics:
            raise ValueError(f"Unknown topic for {paper['id']}")
        datetime.date.fromisoformat(paper["date"] + "-01")
        for field in ("en", "zh", "first_author", "locator"):
            if not paper[field].strip():
                raise ValueError(f"Missing {field} for {paper['id']}")
        for url in [paper["url"], *(r["url"] for r in paper["resources"])]:
            if not url.startswith("https://"):
                raise ValueError(f"Expected an HTTPS URL for {paper['id']}")
    if set(topics) != {p["category"] for p in data["papers"]}:
        raise ValueError("Topic has no papers")

def topic_index(data, lang, on_home):
    word = WORDS[lang]
    guide = by_language(lang)[1]
    prefix = "docs/" + guide if on_home else ""
    counts = Counter(p["category"] for p in data["papers"])
    lines = [f"| {word['topic']} | {word['papers']} | {word['focus']} |", "| --- | ---: | --- |"]
    for topic in data["topics"]:
        label = link(topic[lang], f"{prefix}#topic-{topic['id']}")
        lines.append(f"| {label} | {counts[topic['id']]} | {topic['question_' + lang]} |")
    return lines

def resources(paper, lang):
    links = []
    if "venue" in paper:
        links.append(link(paper["venue"]["label"], paper["venue"]["url"]))
    for item in paper["resources"]:
        label = WORDS[lang].get(item["label"].lower(), item["label"])
        links.append(link(label, item["url"]))
    return " · ".join(links)

def guide(data, lang):
    word = WORDS[lang]
    home, _, other = by_language(lang)
    nav = [link(word["home"], "../"+home), link(word["other"], other),
           link(word["compare"], "comparisons.md"), link(word["contribute"], "../CONTRIBUTING.md")]
    lines = [f"# {word['catalog']}", "", " · ".join(nav), "", word["metadata"], "",
             '<a id="topics"></a>', "", f"## {word['contents']}", "", *topic_index(data, lang, False)]
    for topic in data["topics"]:
        items = sorted((p for p in data["papers"] if p["category"] == topic["id"]),
                       key=lambda p: (-int(p["date"].replace("-", "")), p["title"].casefold()))
        lines.extend(["", f'<a id="topic-{topic["id"]}"></a>'])
        for alias in topic.get("aliases", []):
            lines.append(f'<a id="{alias}"></a>')
        lines.extend(["", f"## {topic[lang]}", "", topic["question_"+lang], "",
                      f"| {word['paper']} | {word['note']} |", "| --- | --- |"])
        for p in items:
            extra = resources(p, lang)
            byline = f"{p['date']} · {p['first_author']}"
            if extra:
                byline += " · " + extra
            lines.append(f"| {link(clean_cell(p['title']), p['url'])}<br>{byline} | {clean_cell(p[lang])} |")
        lines.extend(["", link(word["back"], "#topics")])
    lines.extend(["", f"## {word['model']}", "", data["model"][lang]])
    related = "Related collections" if lang == "en" else "相关文献库"
    lines.extend(["", '<a id="related-collections"></a>', "", link(related, "sources.md#related-collections")])
    return "\n".join(lines) + "\n"

def homepage(data, lang, existing):
    home, paperfile, _ = by_language(lang)
    catalog = link("paper catalog" if lang == "en" else "全部论文", "docs/" + paperfile)
    count = len(data["papers"])
    topics = len(data["topics"])
    if lang == "en":
        line = f"**{count} papers across {topics} topics** · {catalog} · Updated {data['updated']}"
    else:
        line = f"**{count} 篇论文，{topics} 个方向** · {catalog} · 更新于 {data['updated']}"
    block = "\n".join([START, "", line, "", *topic_index(data, lang, True), "", END])
    if existing.count(START) != 1 or existing.count(END) != 1:
        raise ValueError(f"Missing catalog markers in {home}")
    before, rest = existing.split(START)
    _, after = rest.split(END)
    return before + block + after

def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--check", action="store_true", help="Verify generated files without changing them")
    args = arg.parse_args()
    data = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    validate(data)
    for lang in WORDS:
        home, filename, _ = by_language(lang)
        targets = {ROOT/"docs"/filename: guide(data, lang),
                   ROOT/home: homepage(data, lang, (ROOT/home).read_text(encoding="utf-8"))}
        for path, content in targets.items():
            if args.check:
                if not path.exists() or path.read_bytes() != content.encode():
                    raise SystemExit(f"Regenerate {path.relative_to(ROOT)} with python3 scripts/build_catalog.py")
            else:
                path.write_text(content, encoding="utf-8")

if __name__ == "__main__":
    main()
