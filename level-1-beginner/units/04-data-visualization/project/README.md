# Unit 04 Project — Tell a Story with 4 Charts

## Goal

Produce a short visual story: choose one seaborn dataset, pose four questions a reader cares about, answer each with exactly one publication-quality chart, and connect the four answers with a written narrative. The point is chart choice and craft, not quantity.

## Dataset

Any single dataset loadable with `sns.load_dataset` (tips, mpg, penguins, taxis, ...). First load downloads a small CSV and caches it locally; afterwards the project runs offline.

## Requirements

- [ ] State four questions explicitly, each answerable by one chart (one question per chart type: distribution, relationship, group comparison, trend or facet)
- [ ] One figure per question, each saved as a PNG at 150 dpi with `bbox_inches="tight"` (files: `chart1.png` ... `chart4.png`)
- [ ] Every chart has axis labels with units, a title that states the takeaway, and a legend when more than one series is present
- [ ] Consistent style across all four charts (one `sns.set_theme` call, one accent color)
- [ ] No chart junk: no pies with 5+ slices, no dual axes, no rainbow palettes
- [ ] At least one chart uses `hue` or faceting to add a categorical dimension
- [ ] A 300-500 word narrative that walks through the four questions in order and cites specific numbers visible in the charts

## Deliverables

- `story.ipynb` (or script + markdown) with the four questions, four charts, and the narrative
- `chart1.png` through `chart4.png` — the saved figures
- A two-line README note stating which dataset you chose and why

## Rubric

| Criterion | Points |
| --- | --- |
| Four questions are explicit, distinct, and answerable by charts | 20 |
| Chart correctness (right chart type, right data, error bars where relevant) | 25 |
| Craft: labels with units, takeaway titles, consistent restrained style | 20 |
| Narrative quality (flows logically, cites concrete numbers) | 20 |
| Saved PNGs exist at 150 dpi and the notebook reruns cleanly | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
