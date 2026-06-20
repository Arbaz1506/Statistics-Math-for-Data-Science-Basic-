# Regression & Correlation (Intro)

This explains simple linear regression and correlation in plain language.

- **Correlation (Pearson r)**: measures linear association between two variables. Ranges from -1 (perfect negative) to +1 (perfect positive). 0 means no linear relationship.
- **Simple Linear Regression**: model y ≈ a + b*x. We find `a` (intercept) and `b` (slope) that best fit the data (usually by minimizing squared errors).

How to interpret:
- If slope `b` is positive, y tends to increase with x.
- R-squared (coefficient of determination): fraction of variance in y explained by x (0 to 1).

Limitations:
- Correlation is not causation.
- Linear models assume a linear relationship; check residuals for patterns.
