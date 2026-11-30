"""Render the paper guides, public code index, and bilingual README tables."""
import argparse
import datetime
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/shawnluxc/Awesome-Loop-Transformers"
START = "<!-- catalog:start -->"
END = "<!-- catalog:end -->"
WORDS = {
    "en": {
        "catalog": "Paper catalog", "paper": "Paper and resources", "note": "What to look for",
        "contents": "Browse by topic", "topic": "Topic", "papers": "Papers",
        "focus": "Reading question", "home": "Home", "other": "中文目录", "compare": "Benchmark comparisons",
        "back": "Back to topics", "model": "Model release", "contribute": "Suggest a paper",
        "metadata": "Each title is followed by its verified publication venue or preprint source. A venue links to the publication or acceptance record. An arXiv label alone means we have only verified the preprint. Dates give the first arXiv version’s month when available. Code links open public author implementations.",
        "code_index": "Papers with code",
        "code": "Code", "weights": "Weights", "project": "Project", "evaluation": "Evaluation", "base": "Base", "thinking": "Thinking", "post-trained": "Post-trained", "instruct": "Instruct",
    },
    "zh": {
        "catalog": "论文目录", "paper": "论文与资源", "note": "这篇看什么",
        "contents": "按主题浏览", "topic": "方向", "papers": "篇数",
        "focus": "阅读问题", "home": "返回首页", "other": "English catalog", "compare": "实验原表对照",
        "back": "返回主题目录", "model": "模型发布", "contribute": "推荐论文",
        "metadata": "论文标题下方列出已核实的发表渠道或预印本来源。点击会议或期刊名称可查看收录依据。单列 arXiv 表示目前只核实到预印本。有 arXiv 版本时，日期采用首版月份。「代码」直达作者公开的实现。",
        "code_index": "有代码的论文",
        "code": "代码", "weights": "权重", "project": "项目", "evaluation": "评测", "base": "基础权重", "thinking": "推理权重", "post-trained": "后训练权重", "instruct": "指令权重",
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

def catalog_dir(lang):
    return "docs/zh" if lang == "zh" else "docs"

def topic_dir(topic, lang):
    return f"{catalog_dir(lang)}/topics/{topic['id']}"

def directory_url(path, anchor):
    # Link directly to GitHub's directory README instead of the file-preview route.
    return f"{REPO_URL}/tree/main/{path}#{anchor}"

def paper_anchor(paper):
    return "paper-" + paper["id"].lower().replace("/", "-")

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
        records = venues(paper)
        if "preprint" in paper:
            records.append(paper["preprint"])
        for record in records:
            if not record["label"].strip() or not record["url"].startswith("https://"):
                raise ValueError(f"Invalid publication record for {paper['id']}")
        if not publication(paper):
            raise ValueError(f"Missing publication or preprint source for {paper['id']}")
        for url in [paper["url"], *(r["url"] for r in paper["resources"])]:
            if not url.startswith("https://"):
                raise ValueError(f"Expected an HTTPS URL for {paper['id']}")
    if set(topics) != {p["category"] for p in data["papers"]}:
        raise ValueError("Topic has no papers")

def topic_index(data, lang):
    word = WORDS[lang]
    counts = Counter(p["category"] for p in data["papers"])
    code_counts = Counter(p["category"] for p in data["papers"] if code_links(p))
    lines = [f"| {word['topic']} | {word['papers']} | {word['code']} | {word['focus']} |", "| --- | ---: | ---: | --- |"]
    for topic in data["topics"]:
        label = link(topic[lang], directory_url(topic_dir(topic, lang), "topic-" + topic["id"]))
        n = code_counts[topic['id']]
        code = link(str(n), directory_url("docs/code", "code-" + topic["id"])) if n else "0"
        lines.append(f"| {label} | {counts[topic['id']]} | {code} | {topic['question_' + lang]} |")
    return lines

def venues(paper):
    primary = [paper["venue"]] if "venue" in paper else []
    return primary + paper.get("additional_venues", [])

def publication(paper):
    links = [link(v["label"], v["url"]) for v in venues(paper)]
    if urlsplit(paper["url"]).hostname == "arxiv.org":
        links.append(link("arXiv", paper["url"]))
    elif "preprint" in paper:
        links.append(link(paper["preprint"]["label"], paper["preprint"]["url"]))
    return " · ".join(links)

def resources(paper, lang):
    links = []
    for item in paper["resources"]:
        label = WORDS[lang].get(item["label"].lower(), item["label"])
        links.append(link(label, item["url"]))
    return " · ".join(links)

def by_topic(papers, topic_id):
    return sorted((p for p in papers if p["category"] == topic_id),
                  key=lambda p: (-int(p["date"].replace("-", "")), p["title"].casefold()))

def code_links(paper):
    return [resource["url"] for resource in paper["resources"] if resource["label"] == "Code"]

def code_index(data):
    papers = [p for p in data["papers"] if code_links(p)]
    nav = [link("Home", REPO_URL), link("English catalog", directory_url("docs", "topics")),
           link("中文目录", directory_url("docs/zh", "topics"))]
    lines = ['<a id="code-index"></a>', "", "# Papers with code · 有代码的论文", "", " · ".join(nav), "",
             f"{len(papers)} papers link to public implementations from the authors. "
             f"本页按主题列出 {len(papers)} 篇有作者公开实现的论文。", ""]
    sections = [(topic, by_topic(papers, topic["id"])) for topic in data["topics"]]
    lines.append(" · ".join(link(t["en"], "#code-" + t["id"]) for t, items in sections if items))
    for topic, items in sections:
        if not items:
            continue
        lines.extend(["", f'<a id="code-{topic["id"]}"></a>', "",
                      f"## {topic['en']} · {topic['zh']}", "",
                      "| Paper / 论文 | Publication / 出处 | Code / 代码 |", "| --- | --- | --- |"])
        for paper in items:
            implementations = []
            for url in code_links(paper):
                path = urlsplit(url).path.strip("/").split("/")
                label = "/".join(path[:2]) if len(path) >= 2 else urlsplit(url).netloc
                implementations.append(link(label, url))
            lines.append(f"| {link(clean_cell(paper['title']), paper['url'])} | {publication(paper)} | {' · '.join(implementations)} |")
    return "\n".join(lines) + "\n"

def guide_index(data, lang):
    word = WORDS[lang]
    other_lang = "en" if lang == "zh" else "zh"
    nav = [link(word["home"], REPO_URL), link(word["other"], directory_url(catalog_dir(other_lang), "topics")),
           link(word["code_index"], directory_url("docs/code", "code-index")),
           link(word["compare"], REPO_URL + "/blob/main/docs/comparisons.md"),
           link(word["contribute"], REPO_URL + "/blob/main/CONTRIBUTING.md")]
    intro = ("Choose a topic to browse its papers, or find a title on this page and open its publication and code links."
             if lang == "en" else "选择主题可阅读该方向的论文。也可以在本页搜索论文标题，点击标题查看出处、代码和导读。")
    lines = [f"# {word['catalog']}", "", " · ".join(nav), "", intro, "",
             '<a id="topics"></a>', "", f"## {word['contents']}", "", *topic_index(data, lang)]
    for topic in data["topics"]:
        items = by_topic(data["papers"], topic["id"])
        lines.extend(["", f'<a id="topic-{topic["id"]}"></a>'])
        for alias in topic.get("aliases", []):
            lines.append(f'<a id="{alias}"></a>')
        target = topic_dir(topic, lang)
        open_topic = "Read this topic" if lang == "en" else "阅读本主题"
        lines.extend(["", f"## {topic[lang]}", "", link(open_topic, directory_url(target, "topic-" + topic["id"])), ""])
        for p in items:
            lines.append("- " + link(p["title"], directory_url(target, paper_anchor(p))))
        lines.extend(["", link(word["back"], "#topics")])
    lines.extend(["", f"## {word['model']}", "", data["model"][lang]])
    related = "Related collections" if lang == "en" else "相关文献库"
    lines.extend(["", '<a id="related-collections"></a>', "", link(related, REPO_URL + "/blob/main/docs/sources.md#related-collections")])
    return "\n".join(lines) + "\n"

def topic_guide(data, topic, lang):
    word = WORDS[lang]
    items = by_topic(data["papers"], topic["id"])
    other_lang = "en" if lang == "zh" else "zh"
    anchor = "topic-" + topic["id"]
    nav = [link(word["home"], REPO_URL), link(word["catalog"], directory_url(catalog_dir(lang), "topics")),
           link("English" if lang == "zh" else "中文", directory_url(topic_dir(topic, other_lang), anchor))]
    if any(code_links(p) for p in items):
        nav.append(link(word["code_index"], directory_url("docs/code", "code-" + topic["id"])))
    lines = [f'<a id="{anchor}"></a>', "", f"# {topic[lang]}", "", " · ".join(nav), "", topic["question_" + lang], "",
             f"| {word['paper']} | {word['note']} |", "| --- | --- |"]
    for paper in items:
        anchor = f'<a id="{paper_anchor(paper)}"></a>'
        title = link(clean_cell(paper["title"]), paper["url"])
        byline = " · ".join(filter(None, [publication(paper), paper["date"], paper["first_author"],
                                          resources(paper, lang)]))
        lines.append(f"| {anchor}{title}<br>{byline} | {clean_cell(paper[lang])} |")
    return "\n".join([*lines, "", word["metadata"], ""])

def homepage(data, lang, existing):
    home = by_language(lang)[0]
    catalog = link("paper catalog" if lang == "en" else "全部论文", directory_url(catalog_dir(lang), "topics"))
    count = len(data["papers"])
    topics = len(data["topics"])
    codes = sum(bool(code_links(p)) for p in data["papers"])
    if lang == "en":
        code = link(f"{codes} papers with code", directory_url("docs/code", "code-index"))
        line = f"**{count} papers across {topics} topics** · {catalog} · {code} · Updated {data['updated']}"
    else:
        code = link(f"{codes} 篇有作者代码", directory_url("docs/code", "code-index"))
        line = f"**{count} 篇论文，{topics} 个方向** · {catalog} · {code} · 更新于 {data['updated']}"
    picks = data["featured"]
    papers_by_id = {paper["id"]: paper for paper in data["papers"]}
    table = ["| Paper | Why read it |" if lang == "en" else "| 论文 | 值得看什么 |", "| --- | --- |"]
    for item in picks["papers"]:
        paper = papers_by_id[item["id"]]
        badges = " · ".join(filter(None, [publication(paper), resources(paper, lang)]))
        table.append(f"| {link(item['name'], paper['url'])}<br>{badges} | {clean_cell(item[lang])} |")
    block = "\n".join([START, "", line, "", *topic_index(data, lang),
                       "", f"## {picks[lang]}", "", *table, "", END])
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
    code = code_index(data)
    targets = {ROOT/"docs"/"code.md": code, ROOT/"docs"/"code"/"README.md": code}
    for lang in WORDS:
        home, filename, _ = by_language(lang)
        index = guide_index(data, lang)
        targets[ROOT/"docs"/filename] = index
        targets[ROOT/catalog_dir(lang)/"README.md"] = index
        for topic in data["topics"]:
            targets[ROOT/topic_dir(topic, lang)/"README.md"] = topic_guide(data, topic, lang)
        targets[ROOT/home] = homepage(data, lang, (ROOT/home).read_text(encoding="utf-8"))
    for path, content in targets.items():
        if args.check:
            if not path.exists() or path.read_bytes() != content.encode():
                raise SystemExit(f"Regenerate {path.relative_to(ROOT)} with python3 scripts/build_catalog.py")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

if __name__ == "__main__":
    main()
