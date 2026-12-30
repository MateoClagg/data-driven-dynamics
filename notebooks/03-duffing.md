# Reconstructing the Duffing oscillator

**Joint project by Sam Knowles and Mateo Clagg** · [Back to the project sequence](../README.md)

A position measurement near zero could describe motion in either direction. We explored how much of that missing information a short history of positions can recover, then fitted a model using histories of both state variables.

$$
\dot{x}_1=x_2, \qquad \dot{x}_2=x_1-x_1^3.
$$

## From the phase portrait to delayed measurements

We inspected the vector field and trajectories, then simulated from $(0,-0.2)$ with a sample spacing of 0.01 over 100 time units. First we used 20 successive position measurements to form a delay embedding. For the final reconstruction, we stacked 300 samples of position above 300 samples of velocity.

Each column held a window. Its paired column started one sample later. Aligning the two matrices left 9,700 paired windows, each with 600 entries. We retained 20 singular directions and used the DMD eigenvalues and amplitudes to reconstruct the sequence.

## What the original run showed

| Position | Minimum | Maximum |
| --- | ---: | ---: |
| Simulated | −1.428 | 1.428 |
| Reconstructed | −1.428 | 1.427 |

The extremes agree to about 0.001, but two trajectories can have the same amplitude and be out of phase. That is why we also looked at the time traces and phase portrait. These windows came from the fitted trajectory. A forecast would require withholding a future segment before constructing the training windows.

[Next · Lift the current state into polynomial coordinates](04-koopman.ipynb)
