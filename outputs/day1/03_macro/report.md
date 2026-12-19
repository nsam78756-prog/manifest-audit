# Paired binary audit

**PASS**

AGGREGATION_SENSITIVITY

|System|Solved|Micro|Macro|Macro n ≥ 10|
|---|---:|---:|---:|---:|
|Sonar|396/500|79.20%|74.13%|75.22%|
|OpenHands|388/500|77.60%|74.61%|74.48%|

Small groups below cutoff (minimum n=1): mwaskom/seaborn, pallets/flask, psf/requests

Winners: {"micro": "Sonar", "macro": "OpenHands", "thresholded_macro": "Sonar"}
Reversals: [["micro", "macro"], ["macro", "thresholded_macro"]]

Both solved 374, neither 90, discordant 36.
Exact two-sided McNemar p = 0.24298495 (paired binary outcomes only).
This test does not assess macro rankings or establish superiority. Group dependence may matter.

Different weighting can change the winner. This does not establish an error or AI authorship.

## Discordant IDs

Sonar only (22)

- `astropy__astropy-14539`
- `django__django-11265`
- `django__django-11490`
- `django__django-11885`
- `django__django-12273`
- `django__django-12663`
- `django__django-13344`
- `django__django-13925`
- `django__django-14053`
- `django__django-15503`
- `django__django-15554`
- `django__django-15916`
- `django__django-15973`
- `matplotlib__matplotlib-24870`
- `psf__requests-1142`
- `pydata__xarray-4687`
- `pytest-dev__pytest-7205`
- `sphinx-doc__sphinx-7440`
- `sympy__sympy-15017`
- `sympy__sympy-17630`
- `sympy__sympy-18211`
- `sympy__sympy-20916`

OpenHands only (14)

- `astropy__astropy-14369`
- `django__django-10973`
- `django__django-11206`
- `django__django-14140`
- `django__django-15022`
- `django__django-15695`
- `django__django-15732`
- `psf__requests-1921`
- `psf__requests-2317`
- `pylint-dev__pylint-4970`
- `sphinx-doc__sphinx-10673`
- `sympy__sympy-14248`
- `sympy__sympy-15599`
- `sympy__sympy-19495`

Report SHA-256: `beefaceb5fff0ec3c892aaa3c9303570fb0bd7f12ff9b0c4b761610270fc2c80`
