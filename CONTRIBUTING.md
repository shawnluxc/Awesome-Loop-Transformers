# Contributing

A useful entry helps another researcher choose a paper, checkpoint or comparison. You can open an issue with a link and a correction, or propose a pull request against [the paper guide](docs/papers.md).

## Add a paper

Pick the closest section and add one row with the title, first author, first public posting date and primary paper link. In one or two sentences say **which layers share weights** and **what a reader can learn from the experiment or theorem**. Add the authors’ code, checkpoint or project page when you can confirm it. Label third-party reproductions explicitly.

We include shared Transformer layers applied repeatedly along depth and methods that analyze or accelerate that computation. For a neighboring method, explain which recurrent-depth baseline it measures or changes.

## Add or correct a comparison

Give the version and the exact table, figure or section. Identify the checkpoint, baseline, metric and what the experiment holds fixed. For speed results, include hardware, batch size, timing window and reference engine where reported. Mark missing settings as unreported. Use the paper’s own numbers and label independent reruns with their evaluation settings.

Corrections can be small. A fixed source anchor, a newly released checkpoint or a task where an extra loop hurts is worth a contribution.
