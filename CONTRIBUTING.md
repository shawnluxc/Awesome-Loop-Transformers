# Contributing

The quickest way to suggest a paper, model release or correction is to [open the catalog form](https://github.com/shawnluxc/Awesome-Loop-Transformers/issues/new?template=paper.yml). Include the primary link and a sentence explaining what repeats or what should change. English and Chinese are both welcome.

## Add a paper by pull request

1. Look up the title, arXiv ID or DOI in [the catalog data](data/papers.json). Add a conference link to an existing preprint entry when both report the same work.
2. Choose the topic that best matches the paper’s main contribution. Use the title and first author on the primary source. Use the arXiv v1 month when available, otherwise use the linked publication month.
3. Add an English and a Chinese reading note. Name the mechanism, experiment or theorem a reader should look for. In `locator`, give the abstract, section, figure or table supporting that note. Link code or weights when the authors identify the resource.
4. Run `python3 scripts/build_catalog.py` from the repository root, then run `python3 scripts/build_catalog.py --check`. Include the updated data and rendered Markdown in the same pull request. The generator uses only the Python standard library.

An entry follows this format. This excerpt uses Universal Transformers to illustrate the fields.

```json
{
  "id": "1807.03819",
  "title": "Universal Transformers",
  "first_author": "Mostafa Dehghani",
  "date": "2018-07",
  "url": "https://arxiv.org/abs/1807.03819",
  "category": "foundations",
  "en": "Each position repeatedly applies a shared transition. The adaptive version lets positions halt at different depths.",
  "zh": "所有位置反复应用同一组共享层。自适应版本允许各位置在不同深度停止。",
  "locator": "Sections 2.1–2.2",
  "resources": []
}
```

## Correct a benchmark

Give the paper version and exact table, figure or section. Identify the checkpoint, baseline, metric and what was held fixed. For timing results include hardware, batch size, timing window and reference engine where the paper reports them. [Existing comparisons](docs/comparisons.md)

## Suggest a model release

Link the authors’ model card and the configuration showing which layers repeat. Point readers to an actual checkpoint if weights are available. [Selection notes](docs/sources.md)
