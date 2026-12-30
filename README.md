# Data-Driven Dynamics and Control

**How much can I learn about a physical system from observations alone?** In CSC 492 at South Dakota Mines, I worked through that question with NumPy and SciPy. I started by simulating systems with known equations. By the end, I was recovering equations from measurements and using them to design feedback.

![The first three spatial modes extracted from a reaction–diffusion field](figures/spatial-modes.png)

*Each frame had 65,536 values. Across 801 frames, the first two modes captured **99.50% of the snapshot energy**.*

[Explore the spatial modes](notebooks/02-pod-dmd.ipynb) · [See how I recovered the equations](notebooks/05-sindy.ipynb) · [Run the controller](notebooks/06-feedback.ipynb)

## What do two modes tell me about the next frame?

I flattened each 256 × 256 reaction–diffusion frame into a column of a matrix $F$. For proper orthogonal decomposition (POD), I computed $F=U\Sigma V^\top$. Each column of $U$ gives a spatial pattern. The corresponding singular value and row of $V^\top$ tell me how strongly that pattern appears in each frame.

$$
E_r=\frac{\sum_{i=1}^{r}\sigma_i^2}{\sum_j \sigma_j^2}
$$

The first two modes contributed 50.86% and 48.64%. I could reconstruct the observed field with very little energy loss, but I still needed a rule for how the coefficients change over time.

For [dynamic mode decomposition (DMD)](notebooks/02-pod-dmd.ipynb), I paired each frame with its successor. Given $X=[x_0,\ldots,x_{m-1}]$ and $X'=[x_1,\ldots,x_m]$, I fitted $X'\approx AX$. Using the truncated SVD of $X$ let me solve a **10 × 10 eigenproblem** instead of forming a 65,536 × 65,536 matrix.

$$
\widetilde A=U_r^\top X' V_r\Sigma_r^{-1},\qquad r=10
$$

The notebook shows reconstruction over the fitted sequence. In a [later forecasting experiment](extension/README.md), I held out the last 100 samples of a noisy signal to see how well a model could predict beyond its training window.

## What should count as the state?

A position near zero could mean an object is moving in either direction. I explored two ways to give a linear model more information.

| Approach | What went into the model | What I checked |
| --- | --- | --- |
| [Time-delay DMD](notebooks/03-duffing.md) | Sam Knowles and I stacked 300 samples each of position and velocity from a Duffing oscillator into each column of a Hankel matrix. | We compared the rank-20 reconstruction with the original trajectory in time and in the phase plane. |
| [Extended DMD and Koopman observables](notebooks/04-koopman.ipynb) | I mapped two measurements to five coordinates, $\phi(x)=(x_1,x_2,x_1^2,x_2^2,x_1x_2)^\top$, and fitted $K=\Phi'\Phi^\dagger$. | The controllability matrix had rank five for the fitted model and chosen input. After discrete LQR feedback, all five closed-loop eigenvalues were inside the unit circle. |

## From population measurements to feedback

In my [first simulation](notebooks/01-simulation.ipynb), I knew the predator–prey equations and varied the starting populations. I also simulated an RLC circuit and compared its startup transient with its frequency response. For the final project, I had to work backwards from two population traces.

### Which terms belong in the equations?

I used [sparse identification of nonlinear dynamics (SINDy)](notebooks/05-sindy.ipynb). After smoothing the traces and estimating their derivatives, I built a matrix $\Theta(X)$ with ten candidate terms, ranging from a constant to cubic interactions. I fitted $\dot X\approx\Theta(X)\Xi$, removed coefficients smaller than 0.1 in magnitude and refitted the remaining terms over five passes.

Just two terms survived in each equation. For rainbow trout $x$ and brown trout $y$, I got

$$
\dot{x}=0.9976x-0.4993xy,\qquad
\dot{y}=-0.4994y+0.2001xy.
$$

### Why does the controller still need to act at the target?

At $(4,3)$ the tracking error is zero, but the fitted population derivatives are $(-2.0012,0.9030)$. The system would immediately drift away. I used a constant input to cancel that drift, then designed a [linear quadratic regulator (LQR)](notebooks/06-feedback.ipynb) around the target to correct deviations.

$$
u=u_* - K(z-z_*),\qquad z=(x,y)^\top,\qquad u_*=(2.0012,-0.9030)^\top
$$

![Controlled and uncontrolled trajectories of the two populations over time](figures/feedback.png)

Starting from $(1,0.5)$, the controlled simulation reached $(4.0000,3.0000)$ at the final sample. The [phase portrait](figures/phase.png) shows the uncontrolled orbit alongside the path to the target. This run assumes independent, unconstrained inputs and tests one initial condition.

## Why this matters to my perception work

The reaction–diffusion experiment changed how I think about compression. Two directions captured almost all the energy in the frames, but a perception system might depend on a small change that contributes very little energy. In my [image orientation experiment](https://github.com/MateoClagg/ml-from-scratch/blob/main/experiments/README.md), keeping more PCA directions helped distinguish the two ends of a nearly symmetric marker.

The next question I want to study is how to update a low-rank basis as sensor data arrives and detect when it starts losing information that matters to the task.

## Running the notebooks

The [simulation](notebooks/01-simulation.ipynb) and [feedback controller](notebooks/06-feedback.ipynb) run from the equations alone with NumPy, SciPy and Matplotlib. The other notebooks include saved figures and need the original course arrays to rerun. Those files are excluded. The Koopman notebook also uses python-control. The Duffing project is a credited summary of joint work.
