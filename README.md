# Data-driven dynamics and control

I started with equations for two interacting populations and simulated what would happen. By the end of the semester I was working backwards. Given two population traces, could I recover the equations, find the inputs needed to hold a target, and design feedback to get there?

**[Start with the controller](notebooks/06-feedback.ipynb)** to see the result, or [follow the identification step](notebooks/05-sindy.ipynb) to see where its coefficients came from.

![Phase portrait comparing the uncontrolled orbit with the controlled path toward the target](figures/phase.png)

## From simulation to feedback

| Project | What I worked out |
| --- | --- |
| 1 · [Predator–prey cycles and an RLC circuit](notebooks/01-simulation.ipynb) | I changed initial populations to trace different orbits, then compared the startup transient of a circuit with its frequency response at 1,000 rad/s. |
| 2 · [POD and dynamic mode decomposition](notebooks/02-pod-dmd.ipynb) | I decomposed 801 reaction–diffusion snapshots, reconstructed a frame at three ranks and used ten DMD modes to evolve the field. |
| 3 · [Time-delay DMD on the Duffing oscillator](notebooks/03-duffing.md) | Sam Knowles and I compared a nonlinear trajectory with a reconstruction built from overlapping windows of position and velocity. |
| 4 · [Koopman observables and control](notebooks/04-koopman.ipynb) | I lifted two state variables into five coordinates, fitted their dynamics and designed a discrete-time linear quadratic regulator. |
| 5A · [Sparse identification of nonlinear dynamics](notebooks/05-sindy.ipynb) | I smoothed two time series, estimated their derivatives and fitted a library of candidate terms. |
| 5B · [Feedback on the nonlinear model](notebooks/06-feedback.ipynb) | I linearized at the target, calculated a feedback gain and simulated both the controlled and uncontrolled equations. |

## How much of a moving field fits in two modes?

![First three spatial modes of the reaction–diffusion field](figures/spatial-modes.png)

My snapshot matrix had 65,536 rows, one per pixel. The first two spatial modes accounted for 50.86% and 48.64% of the squared singular values. Together they captured **99.50% of the snapshot energy**. That answered how compactly I could represent the observations. To model how they change, I paired each snapshot with its successor and fitted a time-evolution operator.

## What did the population data tell me?

I tried ten candidate terms per equation, from a constant through cubic interactions. After thresholding and refitting, just two terms remained in each equation. With $x$ representing rainbow trout and $y$ brown trout, the fitted system was

$$
\dot{x}=0.9976x-0.4993xy,\qquad
\dot{y}=-0.4994y+0.2001xy.
$$

At the requested target $(4,3)$, the populations would still change even if the tracking error were zero. I needed a constant input of $(2.0012,-0.9030)$ to cancel that drift. Feedback then corrected deviations from the target.

![Time traces from the nonlinear model with and without feedback](figures/feedback.png)

Starting from $(1,0.5)$, the controlled simulation finished at $(4.0000,3.0000)$. This example assumes I can add or remove either population independently, with no input limits. The simulation checks one starting point and a controller designed around one equilibrium.

## Reading the notebooks

The notebooks retain the original calculations, saved plots and selected explanations. I removed assignment instructions and large embedded animation players. The first simulation plots were regenerated from the original code. Project 3 is a credited write-up of joint work.

Projects 1 and 5B run from the equations alone with NumPy, SciPy and Matplotlib. The other full notebooks show saved results and name the original course arrays required to rerun them. Those arrays are excluded. Project 4 also uses python-control.

[Later experiment · Forecasting from a single noisy sensor](extension/README.md) tests prediction on a held-out interval. I added it after the course to separate reconstruction from forecasting.
