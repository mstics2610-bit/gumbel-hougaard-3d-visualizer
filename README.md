# Monsoon and River: a bivariate normal atlas
By Krishnendhu P

X = daily monsoon rainfall (mm), Y = river crest (m), in a Kerala scenario.
(X, Y) ~ N2(mu = (60, 6), sd = (25, 1.2), rho = 0.75). Values are illustrative, not observed data.

- `index.html`: interactive rotating 3D atlas (needs internet to load Plotly)
- `monsoon_bivariate.py`: figures (`pip install numpy scipy matplotlib`, then `python monsoon_bivariate.py`)
- `figures/`: PNG output

Limitation: rainfall cannot be negative and is usually skewed, so the normal model is a teaching approximation.

## References
1. Anderson, T. W. (2003). An Introduction to Multivariate Statistical Analysis, 3rd ed. Wiley.
2. Kotz, S., Balakrishnan, N. & Johnson, N. L. (2000). Continuous Multivariate Distributions, Vol. 1, 2nd ed. Wiley.
3. Hogg, R. V., McKean, J. W. & Craig, A. T. Introduction to Mathematical Statistics. Pearson.
