# Forecasting oscillations from a single sensor

A single reading can't tell you whether a wave is rising or falling. How much does a short history help? This experiment compares dynamic mode decomposition (DMD) on individual readings with DMD on overlapping windows.

![Forecasts against clean signal for ranks two and four](forecast.png)

## Experiment

Generate two superimposed sinusoids with Gaussian noise (standard deviation 0.05, seed 17). Fit on 300 noisy observations. Forecast 100 steps without feeding in any future observations. Score against the known clean signal.

| Input | Rank | Forecast RMSE |
|---|---:|---:|
| Last value repeated | — | 0.84335 |
| One reading | 1 | 0.77017 |
| 32 readings | 2 | 0.28401 |
| 32 readings | 4 | **0.01278** |
| 32 readings | 12 | 0.01432 |

## What I learned

My original DMD and time-delay notebooks used different examples. Putting both methods on one signal made the effect of the state representation easier to see. A scalar linear update has just one real multiplier. Stacking successive observations into a Hankel matrix lets the reduced operator encode phase. Each frequency needs a sine and cosine coordinate, so rank four has a physical interpretation here.

Increasing rank to twelve slightly worsened this run. Extra directions can capture noise. The generator has exactly two frequencies and rank four was chosen with that knowledge. A real sensor benchmark would need validation windows for rank selection and tests under changing frequencies.

## Implementation

The original notebooks reconstructed trajectories from complex eigenmodes. Here, forecast.py directly iterates the reduced real operator from the final training window. It rejects ranks that would require dividing by numerically zero singular values. The last coordinate of each reconstructed window gives the next reading.

## Run with Python 3.13

```sh
python -m pip install -r requirements.txt
python forecast.py
python -m unittest
python plot.py
```

Only the plot requires Matplotlib. The tests cover phase alignment, a constant signal and a rank-deficient input.
