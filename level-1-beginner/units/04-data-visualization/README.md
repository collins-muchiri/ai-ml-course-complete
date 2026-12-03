# Unit 04 — Data Visualization

**Level 1 · Unit 04 · Est. 6 h · Prerequisites: Unit 03**

## Overview

A model is only as good as your understanding of the data, and charts are how you build that understanding. This unit teaches the matplotlib figure/axes model, the workhorse chart types (line, scatter, histogram, bar, box), and how to compose them in figures and faceted panels. You will learn the discipline that separates professional charts from clutter: labeling with units, titling with the takeaway, restrained color, and deleting chart junk — plus the mechanics of saving publication-quality PNGs. seaborn layers a concise, dataset-friendly API on top of matplotlib for all of it.

## Learning objectives

- Explain the matplotlib Figure / Axes anatomy and draw with the object-oriented API
- Choose the right chart for the question: line for trends, scatter for relationships, histogram/box for distributions, bar for group comparison
- Build multi-panel figures with subplots and faceted panels (displot / FacetGrid)
- Label axes with units, add titles, legends, and annotations
- Apply seaborn's relational, categorical, and distribution APIs with hue
- Apply color discipline and remove chart junk from an existing bad chart
- Save figures with savefig at a chosen dpi

## Theory

Every matplotlib image is a Figure containing one or more Axes; you draw on Axes and configure the Figure:

```python
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(x, y)
ax.set(title="Takeaway, not topic", xlabel="weight (kg)", ylabel="price")
fig.savefig("out.png", dpi=150, bbox_inches="tight")
```

Chart choice follows the question: trend over an ordered dimension -> line; relationship between two numerics -> scatter (add `hue` for a category); distribution of one numeric -> histogram or boxplot; comparison across categories -> bar chart of means with error bars. seaborn sits on matplotlib and exposes three families: relational (`relplot`, `scatterplot`), categorical (`boxplot`, `barplot`), and distribution (`histplot`, `displot`), with `hue` for color splits and `col` for faceted small multiples sharing one scale.

Annotation is not optional: every chart needs axis labels with units, a title that states the takeaway, and a legend whenever more than one series is present. Color discipline means one accent color plus muted grays, and sequential palettes for ordered data. Chart junk — gridline spam, 3D pies, dual axes, rainbow palettes — adds pixels but not information; delete it. Finally, `dpi` controls saved resolution: 150 dpi is fine for reports, 300 for print.

## Lab walkthrough

1. **Setup and anatomy** — load tips/mpg/penguins (small seaborn downloads), then draw a two-series line plot with title, axis labels, and legend to see the Figure/Axes model.
2. **Distributions** — histogram of tip percent next to a boxplot by day in one figure; observe the right skew and compare medians.
3. **Relationships** — scatter of total_bill vs tip colored by smoker, and a bar chart of mean tip by day with SEM error bars.
4. **Faceting** — a `displot` panel per penguin species and a mpg-vs-weight scatter by origin.
5. **Bad chart and fix** — a rainbow pie of group means, then the sorted, single-color horizontal bar version with labeled values.
6. **Saving** — `savefig` a histogram at 150 dpi with `bbox_inches="tight"` and verify the PNG exists.
7. **Wrap-up** — recap chart-choice heuristics.

## Tools

| Tool | Why it is used here |
| --- | --- |
| matplotlib | Figures, Axes, and low-level control over every element |
| seaborn | Concise APIs for relational, categorical, and distribution charts |
| pandas groupby | Computing the means/SEMs that the charts display |
| Jupyter Notebook | Inline rendering and iteration |

## Video lessons

| Lesson | Channel | Link / how to find |
| --- | --- | --- |
| Data Analysis with Python - Full Course | freeCodeCamp | https://www.youtube.com/watch?v=r-uOLxNrNk8 |
| Complete matplotlib tutorial | Keith Galli | Channel: Keith Galli — search: "Complete matplotlib tutorial" |
| Pyplot tutorial (official docs) | matplotlib | https://matplotlib.org/stable/tutorials/pyplot.html |

## Exercises

1. **MPG distribution panel** — Using the lab's mpg data, draw one figure with a histogram of `mpg` beside a boxplot of `mpg` grouped by `origin`. Title each Axes with the takeaway, label units, keep one accent color plus muted grays, and save the PNG at 150 dpi with `bbox_inches="tight"`.
2. **Redeem another bad chart** — Build a rainbow-colored pie of mean penguin body mass by species, then fix it the way the lab redeemed the group-means pie: a sorted, single-color horizontal bar chart with values labeled at the bar ends and the chart junk deleted. Write one sentence on why the bar version answers the question faster.
3. **Faceted tip behavior** — With tips, create a `displot` of tip percentage faceted by `smoker` (columns) and `time` (rows) on a shared x-scale, annotate the overall median with a vertical line, and state which facet skews highest. Save the figure at 300 dpi for print.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

**Tell a story with 4 charts**: pick one seaborn dataset, pose four questions, answer each with one publication-quality chart saved as a PNG, and bind them together with a short written narrative. Full specification and rubric: [project/README.md](project/README.md).

## Assessment

Check your understanding with a 10-question knowledge quiz and three practical coding tasks; target 70/100. See [assessment.md](assessment.md).

## Files in this unit

- [README.md](README.md) — this file
- [04-data-visualization.ipynb](04-data-visualization.ipynb) — lab (internet needed on first run; writes one PNG)
- [assessment.md](assessment.md) — quiz, practicals, and grading rubric
- [project/README.md](project/README.md) — Four-charts story specification

## Further reading

- matplotlib tutorials: https://matplotlib.org/stable/tutorials/index.html
- Pyplot introduction: https://matplotlib.org/stable/tutorials/pyplot.html
- Anatomy of a figure (showcase): https://matplotlib.org/stable/gallery/showcase/anatomy.html
- Choosing colormaps: https://matplotlib.org/stable/tutorials/colors/colormaps.html
