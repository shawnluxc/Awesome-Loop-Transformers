"""Render the paper guides, public code index, and bilingual README tables."""
import argparse
import datetime
import json
import re
from collections import Counter
from itertools import groupby
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/shawnluxc/Awesome-Loop-Transformers"
START = "<!-- catalog:start -->"
END = "<!-- catalog:end -->"
WORDS = {
    "en": {
        "catalog": "Paper catalog", "paper": "Paper", "venue": "Venue", "notes": "Reading notes",
        "contents": "Browse by topic", "topic": "Topic", "papers": "Papers",
        "focus": "Reading question", "home": "Home", "other": "中文目录", "compare": "Benchmark comparisons",
        "back": "Back to topics", "model": "Model release", "contribute": "Suggest a paper",
        "code_index": "Papers with code",
        "code": "Code", "weights": "Weights", "project": "Project", "evaluation": "Evaluation", "base": "Base", "thinking": "Thinking", "post-trained": "Post-trained", "instruct": "Instruct",
    },
    "zh": {
        "catalog": "论文目录", "paper": "论文", "venue": "发表渠道", "notes": "阅读笔记",
        "contents": "按主题浏览", "topic": "方向", "papers": "篇数",
        "focus": "阅读问题", "home": "返回首页", "other": "English catalog", "compare": "实验原表对照",
        "back": "返回主题目录", "model": "模型发布", "contribute": "推荐论文",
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
    records = venues(paper)
    if not records and "preprint" in paper:
        records = [paper["preprint"]]
    if records:
        labels = []
        for record in records:
            label = re.sub(r" (?=\d{4}\b)", "\u00a0", record["label"])
            labels.append(label if record["url"] == paper["url"] else link(label, record["url"]))
        return "<br>".join(labels)
    return "arXiv" if urlsplit(paper["url"]).hostname == "arxiv.org" else ""

def code_cell(paper, lang):
    platforms = {"github.com": "GitHub", "huggingface.co": "Hugging Face"}
    return "<br>".join(link(platforms.get(urlsplit(url).hostname, WORDS[lang]["code"]), url)
                       for url in code_links(paper)) or "—"

def reading_notes(papers, lang):
    label = WORDS[lang]["notes"]
    if any(r["label"] != "Code" for p in papers for r in p["resources"]):
        label = "Reading notes and resources" if lang == "en" else "阅读笔记与资源"
    lines = ["<details>", f"<summary>{label} ({len(papers)})</summary>", ""]
    for paper in papers:
        month = datetime.date.fromisoformat(paper["date"] + "-01")
        date = month.strftime("%B %Y") if lang == "en" else f"{month.year} 年 {month.month} 月"
        byline = f"{paper['first_author']}, {date}" if lang == "en" else f"{paper['first_author']}，{date}"
        lines.extend([f"**{paper['title']}**<br>", f"*{byline}*", "", paper[lang], ""])
        extra = [link(WORDS[lang].get(r["label"].lower(), r["label"]), r["url"])
                 for r in paper["resources"] if r["label"] != "Code"]
        if extra:
            lines.extend([" · ".join(extra), ""])
    return [*lines, "</details>"]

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
                      "| Paper / 论文 | Publication / 出处 | Code / 代码 |", "| :--- | :--- | :--- |"])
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
    models = link("Browse the model catalog" if lang == "en" else "浏览模型目录",
                  directory_url(catalog_dir(lang) + "/models", "models"))
    lines.extend(["", f"## {word['model']}", "", data["model"][lang], "", models])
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
    lines = [f'<a id="{anchor}"></a>', "", f"# {topic[lang]}", "", " · ".join(nav), "", topic["question_" + lang]]
    for year, group in groupby(items, key=lambda p: p["date"][:4]):
        papers = list(group)
        lines.extend(["", f"## {year}", "", f"| {word['paper']} | {word['venue']} | {word['code']} |", "| :--- | :--- | :--- |"])
        for paper in papers:
            anchor = f'<a id="{paper_anchor(paper)}"></a>'
            title = link(clean_cell(paper["title"]), paper["url"])
            lines.append(f"| {anchor}{title} | {publication(paper)} | {code_cell(paper, lang)} |")
        lines.extend(["", *reading_notes(papers, lang)])
    return "\n".join(lines) + "\n"

def model_table(models, lang):
    header = "| Model | What repeats | Access |" if lang == "en" else "| 模型 | 循环位置 | 获取方式 |"
    labels = {"Weights": "权重", "Code": "代码", "Config": "配置", "Availability": "开放状态",
              "Base": "基础版", "Post-trained": "后训练版", "Instruct": "指令版", "Thinking": "推理版"}
    lines = [header, "| :--- | :--- | :--- |"]
    for model in models:
        source = model.get("source_zh", model["source"]) if lang == "zh" else model["source"]
        links = [link(labels.get(r["label"], r["label"]) if lang == "zh" else r["label"], r["url"])
                 for r in model["links"]]
        lines.append(f"| {link(model['name'], source)} | {clean_cell(model[lang])} | {' · '.join(links)} |")
    return lines

def model_guide(data, lang):
    other = "en" if lang == "zh" else "zh"
    nav = [link(WORDS[lang]["home"], REPO_URL), link(WORDS[lang]["catalog"], directory_url(catalog_dir(lang), "topics")),
           link("中文" if lang == "en" else "English", directory_url(catalog_dir(other) + "/models", "models"))]
    title = "Models with recurrent depth" if lang == "en" else "使用循环深度的模型"
    intro = ("Model names link to architecture evidence from the developers. Open-weight entries link to specific checkpoints. "
             f"Access checked {data['checked']}." if lang == "en" else
             f"点击模型名可查看开发团队的架构说明，权重链接指向相应检查点。最近核对日期为 {data['checked']}。")
    lines = ['<a id="models"></a>', "", "# " + title, "", " · ".join(nav), "", intro]
    for group in data["groups"]:
        lines.extend(["", "## " + group[lang], "", *model_table(group["models"], lang)])
        for model in group["models"]:
            if "availability" in model:
                lines.extend(["", model["availability"][lang]])
    return "\n".join(lines) + "\n"

def homepage(data, models, lang, existing):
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
    word = WORDS[lang]
    table = [f"| {word['paper']} | {word['venue']} | {word['code']} |", "| :--- | :--- | :--- |"]
    for item in picks["papers"]:
        paper = papers_by_id[item["id"]]
        title = link(item["name"], paper["url"])
        table.append(f"| **{title}**<br>{clean_cell(item[lang])} | {publication(paper)} | {code_cell(paper, lang)} |")
    releases = [m for group in models["groups"] for m in group["models"]]
    model_link = link(f"Browse all {len(releases)} model entries" if lang == "en" else f"查看全部 {len(releases)} 个模型条目",
                      directory_url(catalog_dir(lang) + "/models", "models"))
    model_title = "Models" if lang == "en" else "模型"
    old_anchor = "open-checkpoints" if lang == "en" else "开放权重"
    block = "\n".join([START, "", line, "", *topic_index(data, lang),
                       "", f"## {picks[lang]}", "", *table, "", f'<a id="{old_anchor}"></a>', "",
                       f"## {model_title}", "", *model_table([m for m in releases if m.get("featured")], lang),
                       "", model_link, "", END])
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
    models = json.loads((ROOT / "data/models.json").read_text(encoding="utf-8"))
    validate(data)
    code = code_index(data)
    targets = {ROOT/"docs"/"code.md": code, ROOT/"docs"/"code"/"README.md": code}
    for lang in WORDS:
        home, filename, _ = by_language(lang)
        index = guide_index(data, lang)
        targets[ROOT/"docs"/filename] = index
        targets[ROOT/catalog_dir(lang)/"README.md"] = index
        targets[ROOT/catalog_dir(lang)/"models"/"README.md"] = model_guide(models, lang)
        for topic in data["topics"]:
            targets[ROOT/topic_dir(topic, lang)/"README.md"] = topic_guide(data, topic, lang)
        targets[ROOT/home] = homepage(data, models, lang, (ROOT/home).read_text(encoding="utf-8"))
    for path, content in targets.items():
        if args.check:
            if not path.exists() or path.read_bytes() != content.encode():
                raise SystemExit(f"Regenerate {path.relative_to(ROOT)} with python3 scripts/build_catalog.py")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")

if __name__ == "__main__":
    main()
