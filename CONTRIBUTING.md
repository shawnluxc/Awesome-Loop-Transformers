# Contributing

The quickest way to suggest a paper, model release or correction is to [open the catalog form](https://github.com/shawnluxc/Awesome-Loop-Transformers/issues/new?template=paper.yml). Include the primary link and a sentence explaining what repeats or what should change. English and Chinese are both welcome.

## Add a paper by pull request

1. Look up the title, arXiv ID or DOI in [the catalog data](data/papers.json). Keep the preprint and its published version in one entry. In `venue`, supply the meeting or journal name, year and a link to the proceedings, journal, accepted program, or authors’ explicit acceptance statement. Include the workshop name or Findings track when applicable. The generator labels arXiv URLs automatically. For another preprint server, supply its name and link in `preprint`.
2. Choose the topic that best matches the paper’s main contribution. Use the title and first author on the primary source. Use the arXiv v1 month when available, otherwise use the linked publication month.
3. Add an English and a Chinese reading note. Name the mechanism, experiment or theorem a reader should look for. In `locator`, give the abstract, section, figure or table supporting that note. Use `Code` for a public author implementation you can open. Use `Weights` for checkpoints and `Project` for companion pages. Leave unverified links out. The public code index is generated from the `Code` entries.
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
  "venue": {"label": "ICLR 2019", "url": "https://openreview.net/forum?id=HyzdRiR9Y7"},
  "resources": [
    {"label": "Code", "url": "https://github.com/tensorflow/tensor2tensor/blob/master/tensor2tensor/models/research/universal_transformer.py"}
  ]
}
```

## Correct a benchmark

Give the paper version and exact table, figure or section. Identify the checkpoint, baseline, metric and what was held fixed. For timing results include hardware, batch size, timing window and reference engine where the paper reports them. [Existing comparisons](docs/comparisons.md)

## Suggest a model release

Link the developer’s technical report, model card, or implementation showing which parameters repeat during a forward pass. Name the exact variant. For downloadable weights, link the checkpoint and its code when available. For hosted models, link the provider’s access instructions and date any announced API or weight-release plans. Model entries and their bilingual descriptions live in [data/models.json](data/models.json). Run the catalog generator after editing them.
