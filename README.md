# Resonance in a real RLC circuit

**Question:** which circuit model best describes this measured impedance, and how well can R, L and C be determined from it?

Data: see [`data/README.md`](data/README.md).

## Run
```
pip install -r requirements.txt
python analysis.py
```

## Plan (15 December to 12 January, about 3–4 hours a week)

### Week 1: explore
- [ ] Derive $Z(\omega)$ for a series RLC and a parallel RLC circuit by hand
- [ ] Plot $|Z|$, phase, and the Nyquist plot ($\mathrm{Im}\,Z$ against $\mathrm{Re}\,Z$)
- [ ] From the plots, predict the topology. Check the limits $\omega \to 0$ and $\omega \to \infty$
- [ ] Make rough hand estimates of R, L and C

### Week 2: model
- [ ] Draw at least two candidate circuits, including one where the inductor has resistance
- [ ] Code each model and overlay it on the data using your estimates
- [ ] Test the code on a limiting case with a known answer

### Week 3: statistics
- [ ] Test your fitter on synthetic data with known R, L, C and added noise
- [ ] Fit each model; report values with uncertainties
- [ ] Plot residuals against frequency. Do they look random?
- [ ] Estimate the noise level, and compare models (reduced $\chi^2$, AIC)
- [ ] Bootstrap the uncertainties and compare with the covariance matrix

### Week 4: conclude and write
- [ ] Find the resonant frequency and Q factor. Do "maximum $|Z|$" and "zero phase" agree?
- [ ] Write `report/report.md`
- [ ] Re-run everything from a fresh clone, then push

## Stretch goal
Fit only the points below resonance, then only those above. Do the parameters agree within their uncertainties?
