# Unit 04 , Assessment

## Knowledge quiz

1. `fig, ax = plt.subplots()` returns:
   - A) A list of figures
   - B) A (Figure, Axes) tuple
   - C) Only an Axes object
   - D) None

2. A histogram is the right chart for:
   - A) The relationship between two numeric variables
   - B) The distribution of one numeric variable
   - C) Comparing categories
   - D) A trend over time

3. A boxplot displays:
   - A) Median, interquartile range, whiskers, and outliers
   - B) Only the mean
   - C) Raw counts per bin
   - D) Cumulative sums

4. In seaborn, `hue` does:
   - A) Change marker size
   - B) Set the theme
   - C) Rotate tick labels
   - D) Split the data into colored groups by a categorical variable

5. To compare the means of a handful of categories, prefer:
   - A) A pie chart
   - B) A bar chart
   - C) A radar chart
   - D) A 3D surface

6. "Chart junk" refers to:
   - A) Necessary gridlines
   - B) Decorative elements that do not add information
   - C) Datasets that are too large
   - D) Small font sizes only

7. `savefig("out.png", dpi=150)` means the saved file has:
   - A) 150 dots per inch of resolution
   - B) 150 pixels of width
   - C) 150 colors
   - D) 150 percent zoom

8. Compared to `plt.title`, `ax.set_title`:
   - A) Is identical in every context
   - B) Only works for figures
   - C) Targets that specific Axes, which matters with multiple subplots
   - D) Is deprecated

9. Good color discipline for a comparison chart is:
   - A) A different rainbow color for every bar
   - B) One accent color plus muted tones for the rest
   - C) Never using any color
   - D) Color that changes meaning between charts

10. A line chart is best for:
    - A) A trend over an ordered dimension such as time
    - B) Comparing unrelated categories
    - C) Showing a single distribution
    - D) Displaying a correlation matrix

## Practical tasks

**Task 1 , distribution chart.** Plot a 20-bin histogram of tip percent from the tips dataset. Expected result: a right-skewed histogram with the tallest bars just below 0.2, axis labels with units, and a title stating the takeaway.

**Task 2 , group comparison.** Plot mean tip by day as a bar chart with SEM error bars. Expected result: four bars (Thur, Fri, Sat, Sun) with visible error caps, y-axis labeled "tip", and a one-sentence caption stating which day wins.

**Task 3 , fix the bad chart.** Convert a rainbow pie chart of group means into a sorted horizontal bar chart with one accent color and value labels. Expected result: bars sorted ascending or descending, each labeled with its value, no pie, and a title stating the takeaway.

## Answer key

1. B , `plt.subplots` returns the Figure and its Axes for object-oriented plotting.
2. B , Histograms bin a single numeric variable to show its distribution.
3. A , Boxplots show median, IQR, whiskers, and outlier points.
4. D , `hue` maps a categorical variable to color, splitting the data visually.
5. B , Bars let readers compare magnitudes honestly; pies distort area judgments.
6. B , Chart junk is decoration that carries no information.
7. A , dpi is dots per inch in the saved file.
8. C , With several Axes, only `ax.set_title` targets the intended panel.
9. B , One accent draws the eye; muted tones keep the rest readable.
10. A , Lines encode ordered, connected trends such as time series.

## Grading rubric

| Criterion | Points |
| --- | --- |
| Knowledge quiz (10 questions x 4) | 40 |
| Practical task 1 | 15 |
| Practical task 2 | 15 |
| Practical task 3 | 15 |
| Code quality (labeled axes, titles, captions, saved files) | 15 |
| **Total** | **100** |

Pass threshold: **70 / 100**.
