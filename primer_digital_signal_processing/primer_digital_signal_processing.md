# Digital Signal Processing: A Technical Primer

## Introduction

Digital signal processing (DSP) is often introduced as a bag of transforms: take a Fourier transform, multiply by a filter response, and transform back. That description is mathematically correct and practically incomplete. Real DSP is the discipline of turning a physical measurement into a sequence of numbers, deciding what information matters, transforming or estimating that information, and producing an output whose timing, phase, noise, and numerical error are acceptable. The Fourier transform is one of its most useful coordinate systems, not the whole subject.

This primer builds a working model from first principles. It starts with what a signal and a system mean, uses convolution and Fourier analysis to explain sampling, and then develops finite transforms, the z-transform, digital filter design, multirate processing, spectral estimation, and common adaptive and time-frequency methods. It connects the mathematics to implementation details: finite records, windows, latency, state, floating-point arithmetic, fixed-point overflow, and the difference between an attractive plot and a correct measurement.

### What This Primer Covers

You will learn how a continuous-time waveform becomes a discrete-time sequence; why the Nyquist rate is a statement about bandwidth rather than a magic property of a device; how linear time-invariant systems are completely described by an impulse response; and why convolution in time becomes multiplication in frequency. You will derive the discrete Fourier transform (DFT), see why the fast Fourier transform (FFT) is an algorithm rather than a different transform, and use the z-transform to reason about poles, zeros, causality, and stability.

The filter sections cover finite impulse response (FIR) and infinite impulse response (IIR) structures, design from frequency specifications, phase and group delay, bilinear-transform frequency warping, numerical implementation with second-order sections, and the choices involved in real-time versus offline filtering. Later sections cover decimation and interpolation, power spectral density, Welch estimation, matched and adaptive filtering, analytic signals, short-time Fourier analysis, image processing, and an end-to-end workflow in Python (NumPy and SciPy) and R.

### What This Primer Is Not

This is not a replacement for a signals-and-systems or DSP textbook. It does not prove every convergence theorem, derive every window's closed-form transform, or give a complete treatment of communication theory, control, radar, biomedical instrumentation, or audio perception. Those subjects use the machinery developed here but deserve primers of their own. It is also not a catalogue of library calls. A library can design a filter in one line; it cannot decide whether the cutoff should be specified before or after decimation, whether phase distortion is acceptable, or whether the spectrum you plotted is scaled correctly.

### Assumed Background

You should be comfortable with algebra, complex numbers, functions, and basic calculus. You need to know what a vector and matrix are, but not to have taken an electrical-engineering course. The text introduces the notation it uses. A small amount of probability helps for the sections on noise and spectral estimation. The examples pair Python with base R. Follow one language through the vibration case, reusing the filtering and power estimation helpers introduced earlier. The mathematical ideas carry over to MATLAB, Julia, C, and embedded libraries.

```{=latex}
\newpage
```

### Notation

Read each frequency with its units. This table gives the conventions for the signal chain and points to their first applications.

| Symbol | Meaning | First use |
|---|---|---|
| $x(t),x[n]$ | Input at time $t$ in seconds or sample index $n$ | Signals |
| $y[n],h[n]$ | Output and impulse response | Systems |
| $j,\ j^2=-1$ | Imaginary unit | Correlation |
| $x^*,\ \mathbf{x}^{\mathrm H}$ | Complex conjugate and conjugate transpose | Correlation |
| $f_s,\ T_s=1/f_s$ | Sample rate in Hz and interval in seconds | Fourier analysis |
| $f,\ \Omega=2\pi f$ | Cycles and radians per second | Fourier analysis |
| $\omega=\Omega T_s$ | Radians per sample | Fourier analysis |
| $H(e^{j\omega})$ | Frequency response | Eigenfunctions |
| $X(e^{j\omega})$ | Discrete-time Fourier transform | Fourier analysis |
| $z$ | Complex transform variable | Poles and stability |
| $\varepsilon_n$ | Signed timing error in seconds | Clock jitter |
| $f_p,\ f_{\mathrm{stop}}$ | Passband and stopband edges in hertz | Filter design |
| $R_p,\ A_s$ | Peak-to-peak ripple and minimum stopband attenuation in decibels | Filter design |
| $R_{\mathrm{dec}},R_{\mathrm{hop}}$ | Rate reduction factor and frame advance in samples | Rate conversion and local spectra |
| $R_{xx}[\ell]$ | Autocorrelation at lag $\ell$ | Random signals |
| $\mathbf{R}$ | Noise covariance matrix | Matched filtering |
| $\varepsilon$ | Positive offset in the energy denominator | Adaptive filtering |

For the full measurement chain, follow the sections in order. To check a spectrum, start with the four-point DFT and continue to spectral measurement. For a live filter, compare the specification, state and deadline checks with the causal path in the final example. The reference appendix collects unit conversions and diagnostics.

### A Mental Model: DSP as Controlled Information Flow

Follow a measurement from the sensor to the decision. At each step ask which information the next step will still need.

```text
Physical quantity
  ↓ Sense and condition
Analogue voltage or current
  ↓ Filter, sample and quantise
Digital input x[n]
  ↓ Process with state and delay
Digital output y[n]
  ↓ Reconstruct if required
Actuator, display or decision
```

Every arrow can lose information or introduce error. A low-pass filter before an analogue-to-digital converter (ADC) prevents frequencies above the usable band from folding into it. A quantiser replaces a continuum of amplitudes with a finite set of codes. A causal filter cannot use samples that have not arrived yet, so phase and latency are design constraints rather than afterthoughts. A spectrum computed from a finite record is an estimate with a window, not a direct photograph of an infinite signal.

The central DSP question is therefore not “which transform should I call?” It is “what information is present, what information do I need, and what operations preserve or deliberately discard it?”

## Signals, Systems, and Convolution

Start with the objects DSP operates on: sequences, systems, impulses, recurrences, and the convolution and correlation operations that connect them.

### What Is a Signal?

A signal is a quantity that varies over an independent variable and carries information. For a microphone, the independent variable is time and the signal may be acoustic pressure or voltage. For an image, the independent variables are two spatial coordinates. For a sensor network, the signal may be indexed by time and sensor number. DSP usually denotes a continuous-time signal by $x(t)$ and a discrete-time sequence by $x[n]$, where $n$ is an integer sample index.

The distinction is important. A discrete-time signal is indexed only at integer positions; it is not automatically quantised in amplitude. A sequence such as
$$
x[n] = \sin(0.2\pi n)
$$

has discrete time but real-valued amplitude. A digital signal normally has both discrete time and finite-precision amplitude because a computer or converter stores a finite representation. Keeping time discretisation and amplitude discretisation separate prevents many sloppy explanations of sampling.

Signals can be classified along several axes. A deterministic signal is specified by a rule or known record; a stochastic process is described by probability distributions and statistical properties. A periodic sequence repeats exactly, while an aperiodic sequence does not. An energy signal has finite total energy,
$$
E_x = \sum_{n=-\infty}^{\infty} |x[n]|^2 < \infty,
$$

whereas a power signal has finite nonzero average power,
$$
P_x = \lim_{N\to\infty}\frac{1}{2N+1}
\sum_{n=-N}^{N}|x[n]|^2.
$$

The categories overlap imperfectly in practical finite records. A finite audio clip is an energy signal in the mathematical model; a stationary noise process is usually discussed through its power spectral density (PSD). The classification tells you which normalisation and convergence ideas are appropriate.

### Common Discrete-Time Operations

The basic operations are simple but form the vocabulary of every later derivation:

- **Shift:** $x[n-n_0]$ delays a sequence by $n_0$ samples; $x[n+n_0]$ advances it.
- **Reversal:** $x[-n]$ reflects the sequence around $n=0$.
- **Scaling:** $A x[n]$ changes amplitude; $x[Mn]$ keeps every $M$th sample and is decimation without anti-alias filtering.
- **Expansion:** $x[\frac{n}{L}]$ when $n$ is a multiple of $L$, with zeros elsewhere, is upsampling by $L$.
- **Difference:** $x[n]-x[n-1]$ emphasises changes and approximates a derivative after division by the sample interval.
- **Running sum:** $\sum_{k=-\infty}^{n}x[k]$ is the accumulator when the sum converges. Multiply by the sample interval to approximate a time integral.

The sequence $x[2n]$ contains the even-indexed samples. Its playback speed depends on the physical time interval assigned to consecutive outputs.

### Systems and Their Properties

A system maps an input signal to an output: $y = \mathcal{T}\{x\}$. Four properties matter constantly.

- **Linearity:** $\mathcal{T}\{a x_1 + b x_2\}=a\mathcal{T}\{x_1\}+b\mathcal{T}\{x_2\}$.
- **Time invariance:** delaying the input delays the output by the same amount. If $y[n]=\mathcal{T}\{x[n]\}$, then $\mathcal{T}\{x[n-n_0]\}=y[n-n_0]$.
- **Causality:** $y[n]$ depends only on samples at or before $n$. A noncausal system can use future samples and is possible for an offline record, but not for a live stream without adding delay.
- **Stability:** in the bounded-input, bounded-output (BIBO) sense, every bounded input produces a bounded output.

For a linear time-invariant (LTI) filter, one impulse response can predict the output. We first need to check which properties a given rule satisfies.

**1. Linearity.** *Can we mix the inputs before filtering?*

Compare the two orders of operations for the rule
$$
\mathcal{T}\{x\}[n]=2x[n]-x[n-1].
$$

Start both records at $n=0$ and take all samples outside the records to be zero. The final entry in each sequence is the value at $n=3$, one sample after the inputs end.

::: {.compact-table}
| Signal | Input | Output |
|---|---|---|
| $x_1$ | $[1,2,0,0]$ | $[2,3,-2,0]$ |
| $x_2$ | $[0,1,3,0]$ | $[0,2,5,-3]$ |
| $3x_1-2x_2$ | $[3,4,-6,0]$ | $[6,5,-16,6]$ |
:::

At $n=2$ the mixed input is $-6$ and its previous value is $4$. The two routes give
$$
\begin{aligned}
\text{Mix first}\quad &2(-6)-4=-16,\\
\text{Filter first}\quad &3(-2)-2(5)=-16.
\end{aligned}
$$

The result at $n=3$ is $6$ by both routes. The input has fallen to zero, but the filter still uses the preceding sample. Both routes give the full sequence $[6,5,-16,6]$.

To prove linearity for all weights $a,b$, let $u=a x_1+b x_2$. Substitute $u$ into the rule and collect terms from each input.
$$
\begin{aligned}
\mathcal T\{u\}[n]
  &=a(2x_1[n]-x_1[n-1])\\
  &\quad+b(2x_2[n]-x_2[n-1]).
\end{aligned}
$$

Agreement on one pair alone cannot prove this. Add one to every output to form $\mathcal S\{x\}[n]=\mathcal T\{x\}[n]+1$. The modified system is affine. At sample zero, even this system passes our numerical test.
$$
\begin{aligned}
\text{Mix first}\quad &6+1=7,\\
\text{Filter first}\quad &3(2+1)-2(0+1)=7.
\end{aligned}
$$

The weights sum to one, so the separate offsets contribute $3-2=1$ at every index. Change both weights to one and the offsets add to two, while mixing first still gives only one offset. A single mismatch disproves linearity. An even quicker test is to feed in zero. The output of $\mathcal S$ stays at one. Test different amplitudes and histories too, since clipping and adaptive coefficients can change the result.

**2. Time invariance.** *Does the output shift with the input?*

Delay $x_1$ by one sample. With zero extension, the two records now run through index 4.
$$
\begin{aligned}
\text{Input}\quad &[0,1,2,0,0],\\
\text{Output}\quad &[0,2,3,-2,0].
\end{aligned}
$$

The output has shifted by exactly one sample. The coefficients do not depend on the clock, so any shift works with this boundary model. A block filter that reflects samples at the start of each array can change the artificial past when the record shifts. Test that boundary rule separately.

**3. Causality.** *Can a future input change the present output?*

Change only the last sample. At index 1 a centred mean uses all three samples, while the two-tap rule uses just the first two.

::: {.compact-table}
| Input | Two taps | Centred mean |
|---|---:|---:|
| $[1,2,3]$ | $2(2)-1=3$ | $(1+2+3)/3=2$ |
| $[1,2,99]$ | $2(2)-1=3$ | $(1+2+99)/3=34$ |
:::

The change affects the present value of the centred mean. To compute it live you must wait one sample, even if you assign the result to the earlier timestamp.

**4. Stability.** *Can a bounded input produce an unbounded output?*

The same two-tap rule gives $|y[n]|\le3A$ whenever $|x[n]|\le A$, because its absolute coefficient sum is three. An accumulator starting at zero and fed $x[n]=1$ from $n=0$ gives $y[n]=n+1$, so it fails BIBO stability. The distinction matters for sensors: removing high-frequency noise with a stable filter is different from integrating a small constant bias into a displacement estimate that grows without bound.

Now replace the rule by $y[n]=x^2[n]$. With scalar inputs 1 and 2, the separate outputs sum to $1+4=5$, whereas the output of their sum is 9. Squaring fails superposition even though it remains causal and time-invariant. The rule $y[n]=n x[n]$ passes superposition but fails time invariance: a unit impulse at zero produces zero, while delaying that input to index three produces an output of 3 there. These examples separate properties that are often mistakenly bundled together.

Causality and stability are independent. The centred average above is noncausal but stable because $|x[n]|\le A$ implies $|y[n]|\le A$. The accumulator is causal but unstable. A finite record never literally reaches infinity; increasing record lengths exposes the lack of any duration-independent output bound.

For a filter that weights past inputs by coefficients $h[k]$, each term $h[k]x[n-k]$ has magnitude at most $|h[k]|\|x\|_\infty$, where $\|x\|_\infty$ is the supremum of the input magnitudes. If the absolute coefficients have a finite sum, the triangle inequality gives
$$
|y[n]|\le \|x\|_\infty\sum_k|h[k]|.
$$

This bound measures worst-case amplitude gain, rather than the gain at zero frequency (direct current, or DC). The FIR $h=[1,-2,1]$ has zero DC gain but an absolute-coefficient sum of 4. At a chosen output instant, an input history with signs $[1,-1,1]$ produces output 4 while every input sample has magnitude one. A DC test alone would completely miss this internal-range requirement. For real FIR coefficients, selecting input signs to align with its coefficients makes the bound attainable at an instant; for a general IIR, a long sign-aligned history can approach it when the absolute sum converges.

### The Unit Impulse and the Impulse Response

The discrete-time unit impulse is
$$
\delta[n] =
\begin{cases}
1, & n=0,\\
0, & n\ne 0.
\end{cases}
$$

Every sequence can be decomposed into shifted, scaled impulses:
$$
x[n] = \sum_{k=-\infty}^{\infty}x[k]\delta[n-k].
$$

Fix $n=2$. All the terms vanish except the one with $k=2$, which contributes $x[2]\delta[0]=x[2]$. At any other index $n$, the same argument selects $k=n$.

Now feed just the impulse at index $k$ into an LTI system whose response to $\delta[n]$ is $h[n]$. Time invariance shifts its response to $h[n-k]$. Linearity scales that response by $x[k]$ and lets us add the contributions. Where the superposition converges, we obtain the convolution
$$
y[n] = x[n]*h[n]
     = \sum_{k=-\infty}^{\infty} x[k]h[n-k].
$$

The **impulse response** $h[n]$ thus determines the output. If it ends after finitely many samples the filter is FIR. If it continues indefinitely the filter is IIR.

For a causal filter, $h[n]=0$ for $n<0$, and the convolution can be evaluated online as
$$
y[n] = \sum_{k=0}^{\infty} h[k]x[n-k].
$$

If $h[n]$ is absolutely summable,
$$
\sum_{n=-\infty}^{\infty}|h[n]| < \infty,
$$

the filter is BIBO stable. A finite list of finite coefficients always passes this test. For a response that continues indefinitely, we have to check how fast its tail dies away. We will do this for a [feedback recurrence](#causality-stability-and-poles-in-the-time-domain).

### Convolution as a Sliding Weighted Sum

Each coefficient of a causal FIR filter is called a **tap**. With $M$ taps, the first weights the current sample, and the last weights the sample $M-1$ places back. Expanding the sum gives
$$
\begin{aligned}
y[n] &= h[0]x[n]+h[1]x[n-1]\\
     &\quad +\cdots+h[M-1]x[n-M+1].
\end{aligned}
$$

**Three-tap example.** *Which sample multiplies each weight?*

Suppose the input is $[2,4,8,6]$, with zeros outside the record. Give the current sample and the sample two places back a quarter of the weight each. Give the intervening sample half.

At $n=2$ the newest sample is $8$. Read the samples backwards from that point to match the taps in order.
$$
y[2]=\frac14\cdot8+\frac12\cdot4+\frac14\cdot2.
$$

The three contributions are 2, 2 and 0.5. Adding them gives $y[2]=4.5$.

Slide the three weights forward by one sample at a time. The last two rows show why the output continues after the input ends.

::: {.compact-table}
| $n$ | Samples, newest first | $y[n]$ |
|---:|---|---:|
| 0 | $[2,0,0]$ | 0.5 |
| 1 | $[4,2,0]$ | 2 |
| 2 | $[8,4,2]$ | 4.5 |
| 3 | $[6,8,4]$ | 6.5 |
| 4 | $[0,6,8]$ | 5 |
| 5 | $[0,0,6]$ | 1.5 |
:::

The last two outputs are the filter tail. At $n=4$ the older samples give $6/2+8/4=5$. At $n=5$ only $6/4=1.5$ remains. The weights sum to one, so the complete output sums to the input total of $20$. Stopping the stream at $n=3$ gives only $13.5$, leaving $6.5$ in the tail.

For each unit of input, the three taps contribute a total of one across three output times. More generally, summing the full convolution counts each input once for every tap, so
$$
\sum_n y[n]=\left(\sum_n x[n]\right)\left(\sum_k h[k]\right).
$$

To collect the tail in this example, feed in two zeros after the record ends. When comparing libraries, check whether you have the full convolution, its causal prefix or a centred crop. The start time and the samples included can differ even with identical coefficients.

**Moving average.** Change the taps to equal weights. The resulting moving average with $M$ taps,
$$
h[k]=\frac{1}{M},\qquad 0\le k<M,
$$

reduces rapid variation by combining neighbouring samples. A four-sample average is centred 1½ samples behind its newest input. We will see [how that time shift appears in the phase](#why-the-moving-average-is-not-an-ideal-filter) and which frequencies pass through the average.

Convolution is commutative and associative for finite sequences or absolutely convergent sums:
$$
x*h=h*x,\qquad (x*h)*g=x*(h*g).
$$

This lets you combine cascaded LTI filters into one equivalent impulse response. In implementation, however, direct convolution may be a poor choice for long filters: FFT-based overlap-save or polyphase structures, which group coefficients by sample-index residues, can reduce the cost.

### Correlation and Matched Similarity

Suppose the template $x$ occurs in a recording $y$. How late does it arrive? In electrical engineering we write $j$ for the imaginary unit, $j^2=-1$, to leave $i$ available for current. For a complex value $a+jb$ with real $a,b$, the conjugate is $a-jb$. Conjugating every entry of a column vector $\mathbf{x}$ and transposing it gives the row $\mathbf{x}^{\mathrm H}=(\mathbf{x}^*)^{\top}$. We conjugate the **first** argument of an inner product, so $\langle x,y\rangle=\mathbf{x}^{\mathrm H}\mathbf{y}$.

Cross-correlation takes this product with shifted data. At lag $\ell$ we calculate
$$
r_{xy}[\ell] = \sum_n x^*[n]y[n+\ell],
$$

where the star denotes conjugation. Take $x=[1,j]$ and $y=[0,1,j]$, with zeros outside each record. Conjugating the template gives weights $1,-j$. Slide these along the recording.
$$
\begin{aligned}
r_{xy}[0]&=1\cdot0-j\cdot1=-j,\\
r_{xy}[1]&=1\cdot1-j\cdot j=2.
\end{aligned}
$$

At lag one, the recording matches the template exactly. Each aligned product is a squared magnitude, so the score equals the template energy. Without conjugation we would get $1+j^2=0$ at the very position we want to detect. Setting $x=y$ gives autocorrelation.

To compute the same scores with a causal filter, reverse the conjugated template of length $M$, giving $h[n]=x^*[M-1-n]$. Convolution then takes the samples in reverse time order, cancelling that reversal. The filter reports lag $\ell$ once the last sample of the comparison arrives, at index $\ell+M-1$. Here $h=[-j,1]$, so the peak at lag one appears at output index $1+2-1=2$.

In a recording with unknown phase, look for a large score magnitude. Noise, competing copies and the number of lags searched all affect whether a peak justifies reporting a detection.

### Difference Equations

Many digital filters are described by a linear constant-coefficient difference equation:
$$
\begin{aligned}
y[n]+a_1y[n-1]+\cdots+a_Ny[n-N]\\
{}=b_0x[n]+b_1x[n-1]+\cdots+b_Mx[n-M].
\end{aligned}
$$

Here $M$ and $N$ are the largest input and output delays. The $b_k$ coefficients form the feed-forward path and the $a_k$ coefficients form feedback. If all feedback coefficients are zero, the filter is FIR. If feedback is present, the impulse response generally continues indefinitely and the filter is IIR.

The equation is a computational specification only after initial conditions are defined. For a stream, the previous input and output states come from the preceding block. For a finite record, setting all states to zero creates a startup transient; setting them to a steady-state value can reduce the transient for particular inputs. A block implementation that silently resets state at every block is not equivalent to one continuous stream.

### Causality, Stability, and Poles in the Time Domain

An IIR recurrence can look harmless and still be unstable. The first-order system
$$
y[n]=0.99y[n-1]+x[n]
$$

is stable but has DC gain $1/(1-0.99)=100$. Multiplying the input by $0.01$ gives a unity-gain smoother; replacing $0.99$ with $1.01$ causes the homogeneous response to grow as $1.01^n$. The recurrence predicts decay or growth directly. Later, the z-transform identifies these factors as poles at $z=0.99$ or $z=1.01$.

In a finite-precision implementation, a pole theoretically inside the unit circle can still behave badly if coefficient quantisation moves it outside, if internal states overflow, or if denormal values cause unacceptable performance. Stability analysis must cover both the mathematical transfer function and the chosen realisation.

## Fourier Representations and Frequency Response

Once the time-domain model is in place, Fourier representations provide a second coordinate system. The same operations can then be understood as changes in amplitude, phase, and frequency.

### Complex Exponentials Are Eigenfunctions of LTI Systems

How does a filter change a single tone? A sinusoid at $f$ hertz advances by $\Omega=2\pi f$ radians per second. Sampling every $T_s=1/f_s$ seconds makes its phase increment per sample
$$
\omega=\Omega T_s=\frac{2\pi f}{f_s}.
$$

At 2 kHz with an 8 kHz sample rate, $\omega=\pi/2$ radians per sample. By Euler's identity $e^{j\theta}=\cos\theta+j\sin\theta$, where $j^2=-1$. The sequence $e^{j\omega n}$ therefore cycles through $1,j,-1,-j$. Its real part is the sampled cosine.

A delay of $k$ samples multiplies this sequence by $e^{-j\omega k}$. For an absolutely summable impulse response $h$ and an input present for all integer $n$, we can factor the common oscillation out of the convolution sum.
$$
\begin{aligned}
y[n]&=\sum_k h[k]e^{j\omega(n-k)}\\
&=e^{j\omega n}\sum_k h[k]e^{-j\omega k}\\
&=H(e^{j\omega})e^{j\omega n}.
\end{aligned}
$$

The remaining sum defines the frequency response $H(e^{j\omega})$. Its magnitude multiplies the input amplitude and its argument adds to the phase wherever the gain is nonzero. The sequence is an eigenfunction because the output is a scalar multiple of the input. Switching a tone on at a finite time can add a transient. A real cosine combines two oppositely rotating exponentials with equal weights, and real coefficients give the conjugate responses needed for a real output.

### The Discrete-Time Fourier Transform

For an absolutely summable sequence $x[n]$, the discrete-time Fourier transform (DTFT) is
$$
X(e^{j\omega})=\sum_{n=-\infty}^{\infty}x[n]e^{-j\omega n},
$$

with inverse
$$
x[n]=\frac{1}{2\pi}\int_{-\pi}^{\pi}
X(e^{j\omega})e^{j\omega n}\,d\omega.
$$

Under that summability condition the DTFT is continuous in $\omega$ but periodic with period $2\pi$. Normalised frequency $\omega$ is radians per sample. If the sample rate is $f_s$, physical frequency is $f=\frac{\omega f_s}{2\pi}$, and the interval $[-\pi,\pi)$ corresponds to $[-\frac{f_s}{2},\frac{f_s}{2})$.

For an LTI filter, convolution in time, $y[n]=x[n]*h[n]$, becomes multiplication in frequency. With absolutely summable input and response we have
$$
Y(e^{j\omega})=X(e^{j\omega})H(e^{j\omega}).
$$

The convolution theorem is the mathematical basis for filtering in the frequency domain. It also explains why a frequency-domain filter is not merely “delete bins”: if $X$ is a finite-record DFT, multiplying by a smooth frequency response corresponds to circular convolution in the finite-dimensional model unless overlap-save or overlap-add is used correctly.

### Fourier Series and the Continuous-Time Transform

For a piecewise smooth periodic waveform with period $T_0$ seconds, let $\Omega_0=2\pi/T_0$ radians per second. The Fourier series combines harmonics of this frequency. Integrating over one period picks out each coefficient. At points of continuity we have
$$
\begin{aligned}
x(t)&=\sum_{k=-\infty}^{\infty}c_ke^{jk\Omega_0t},\\
c_k&=\frac{1}{T_0}\int_0^{T_0}x(t)e^{-jk\Omega_0t}\,dt.
\end{aligned}
$$

The continuous-time Fourier transform (CTFT) uses a continuum of frequencies in hertz. For example, when both signal and transform are absolutely integrable, at continuity points the transform pair is
$$
\begin{aligned}
X(f)&=\int_{-\infty}^{\infty}x(t)e^{-j2\pi ft}\,dt,\\
x(t)&=\int_{-\infty}^{\infty}X(f)e^{j2\pi ft}\,df.
\end{aligned}
$$

Check which axis is periodic before assigning physical units or interpreting a repeated pattern in a plot. The four representations use different domains.

| Form | Time | Frequency |
|---|---|---|
| Fourier series | Continuous, periodic | Discrete harmonics |
| CTFT | Continuous, generally aperiodic | Continuous, generally aperiodic |
| DTFT | Discrete, generally aperiodic | Continuous, period $2\pi$ |
| DFT | Finite sample record | Finite bins, repeated periodically |

### Time and Frequency Shifts

The DTFT shift property follows by setting $m=n-n_0$ in the sum. The factor $e^{-j\omega(m+n_0)}$ separates into the original kernel and a phase factor, giving
$$
x[n-n_0]\quad\Longleftrightarrow\quad
e^{-j\omega n_0}X(e^{j\omega}).
$$

The magnitude stays fixed. The phase of the delay factor is $-\omega n_0$ up to whole turns. A plot restricted to $[-\pi,\pi)$ jumps by $2\pi$ at a wrap. **Unwrapping** adds or subtracts whole turns to follow a continuous branch of phase $\phi(\omega)$ where the response is nonzero. Its negative slope is the **group delay**. For this pure delay we obtain
$$
\begin{aligned}
\tau_g(\omega)&=-\frac{d\phi(\omega)}{d\omega}\\
&=-\frac{d(-\omega n_0)}{d\omega}=n_0.
\end{aligned}
$$

We divide radians by radians per sample, so the result is in samples. Divide by $f_s$ for seconds. At a response zero, phase and group delay are undefined.

For a non-integer delay $D$, the factor $e^{-j\omega D}$ changes after a $2\pi$ shift. Specify it on a principal interval such as $[-\pi,\pi)$ and repeat that interval periodically. A finite causal filter can only approximate this delay over a specified band.

Modulation and convolution form a dual pair. Multiplication by $e^{j\omega_0 n}$ replaces $\omega$ in the transform sum by $\omega-\omega_0$. Multiplication by a real cosine creates two shifted copies at half weight. Convolution with a filter's impulse response multiplies the input spectrum by the filter's frequency response. These properties let you predict a filter's output before simulating it.

### Differentiation and Integration

The backward difference filter has
$$
H(e^{j\omega})=1-e^{-j\omega}
 =2j e^{-j\frac{\omega}{2}}\sin\left(\frac{\omega}{2}\right).
$$

At low frequencies its magnitude is approximately $|\omega|$, and its phase approaches that of $j\omega$. Dividing the difference by $T_s$ gives a derivative in input units per second at low frequencies. The filter rejects DC and gives high frequencies greater relative weight. The accumulator has a pole at $z=1$, so it integrates but is not BIBO stable: a bounded nonzero-mean input can produce an unbounded ramp.

In numerical work, differentiation amplifies measurement noise and integration accumulates bias. Low-pass smoothing can limit high-frequency noise before differentiation. In contrast, leakage control, drift removal, or a physical reference may be needed before integration. Choosing a discrete approximation without considering the noise spectrum is a common source of false dynamics.

### Why the Moving Average Is Not an Ideal Filter

For a length-$M$ moving average,
$$
H(e^{j\omega})=\frac{1}{M}\sum_{k=0}^{M-1}e^{-j\omega k}
 =e^{-j\frac{\omega(M-1)}{2}}
\frac{\sin\left(\frac{M\omega}{2}\right)}{M\sin\left(\frac{\omega}{2}\right)}.
$$

Between response zeros the real sine ratio has constant sign, so the exponential contributes phase slope $-\frac{M-1}{2}$ and group delay $\frac{M-1}{2}$ samples. With four taps this gives the 1½ samples predicted from the centre of the average. At a zero the phase and group delay are undefined.

At DC the sine ratio looks like $0/0$. The original sum gives $M/M=1$. At $\omega=2\pi/M$ for $M>1$, only the numerator vanishes. A four-point average therefore rejects the 2 kHz cosine sampled at 8 kHz. A frequency halfway to that first zero still passes with gain $\sin(\pi/2)/(4\sin(\pi/8))\approx0.653$.

The magnitude has a main lobe and sidelobes. It attenuates high frequencies but also passes some stopband frequencies through sidelobes. Increasing $M$ narrows the main lobe and increases delay. This one formula is a useful antidote to the phrase “averaging removes noise”: averaging suppresses components according to a known response, and the response has trade-offs.

## Sampling, Reconstruction, and Acquisition Limits

Sampling is where the physical signal chain meets discrete-time mathematics. This section treats aliasing, reconstruction, quantisation, and timing error as acquisition constraints, not as details to repair later.

### Sampling Is Multiplication by an Impulse Train

A continuous-time impulse must select a value under an integral. The **Dirac impulse** $\delta(t)$ is a generalised function with unit area. Its defining sifting property for a suitable continuous waveform is
$$
\int_{-\infty}^{\infty}x(t)\delta(t-t_0)\,dt=x(t_0).
$$

In discrete time, one entry of a sum has value one. Here it is the area of an impulse that equals one. Place one such impulse every $T_s=1/f_s$ seconds and multiply the train by $x(t)$. Each impulse picks up the waveform value at its own position, giving
$$
\begin{aligned}
x_s(t)&=x(t)\sum_{n=-\infty}^{\infty}\delta(t-nT_s)\\
      &=\sum_{n=-\infty}^{\infty}x(nT_s)\delta(t-nT_s).
\end{aligned}
$$

The discrete sequence is $x[n]=x(nT_s)$. A physical ADC is not an ideal impulse-train multiplier: it includes a sample-and-hold, finite aperture, analogue front-end, clock jitter, and quantisation. The ideal model isolates the fundamental question: can the original band-limited signal be reconstructed from its samples?

### What Sampling Does in Frequency

Use the [Fourier-series coefficient formula](#fourier-series-and-the-continuous-time-transform) on one period centred on the impulse at zero. The complex exponential equals one there for every integer harmonic $k$, so sifting gives
$$
c_k=\frac{1}{T_s}\int_{-T_s/2}^{T_s/2}
\delta(t)e^{-j2\pi k f_s t}\,dt=\frac{1}{T_s}.
$$

Each harmonic multiplies $x(t)$ by a complex exponential and shifts its spectrum by $kf_s$. Adding those shifted copies with their common coefficient gives
$$
X_s(f)=\frac{1}{T_s}\sum_{k=-\infty}^{\infty}X(f-kf_s).
$$

If the replicas do not overlap, an analogue low-pass reconstruction filter can select the central copy. If they overlap, the sum in the overlap is irreversible: different continuous-time frequencies have produced the same samples. This is aliasing.

The same fact appears for a sampled sinusoid. Since
$$
\cos(2\pi f_0 nT_s)=\cos\left(2\pi\frac{f_0}{f_s}n\right),
$$

frequencies that differ by integer multiples of $f_s$ produce identical discrete-time sequences. Also, $f_0$ and $-f_0$ produce the same real cosine. Discrete-time frequency is periodic modulo $2\pi$ radians per sample.

It helps to separate the frequency of interest from the sampling frequency. Suppose the analogue signal contains a wanted 3 kHz tone and an unwanted 7 kHz tone. At $f_s=10$ kHz, the Nyquist frequency is 5 kHz. The 3 kHz tone is inside the nominal baseband, but the 7 kHz tone is outside it and folds to $|7-10|=3$ kHz. The ADC output can therefore contain two contributions at the same digital frequency. A digital low-pass filter cannot retain the wanted 3 kHz tone while removing the aliased 7 kHz tone, because after sampling they are the same sequence up to amplitude and phase.

The same example shows why “sample at twice the signal frequency” is not a useful specification when the signal contains more than one component. If the requirement is to measure everything through 3 kHz, $f_s=10$ kHz leaves a 2 kHz transition region between the passband edge and Nyquist. A concrete analogue anti-alias requirement might be: passband $0$--$3$ kHz with gain ripple no more than $0.1$ dB, and attenuation at least $80$ dB from $5$ kHz through the analogue front-end bandwidth. The 7 kHz interferer then reaches the ADC at least 80 dB lower, while the 3 kHz measurement remains within its gain tolerance. The exact edges and attenuation belong to the measurement's error budget; “add an anti-alias filter” is not enough without numbers.

### The Sampling Theorem, Precisely Enough

For a waveform strictly band-limited to $|f|<B$, sampling at $f_s>2B$ separates the copies. An ideal low-pass filter can pass the central copy with gain $T_s$ to undo the replication scale. Taking the cutoff at $f_s/2$ gives the interpolation kernel
$$
\operatorname{sinc}(u)=\frac{\sin(\pi u)}{\pi u}\quad(u\ne 0),
$$

with $\operatorname{sinc}(0)=1$ by continuity. Each shifted kernel equals one at its own sample and zero at all other sampling instants. Exact reconstruction between samples follows from retaining the entire central spectrum, giving
$$
x(t)=\sum_{n=-\infty}^{\infty}x[n]
\operatorname{sinc}\left(\frac{t-nT_s}{T_s}\right).
$$

The inequality is strict in practical systems because real filters have finite transition bands and real signals are not perfectly band-limited. “Nyquist frequency” means $\frac{f_s}{2}$, the boundary of the principal frequency interval for a real baseband sampled system; “Nyquist rate” conventionally means twice the highest occupied frequency for a low-pass signal. They are not the same phrase. A bandpass signal can admit lower sampling rates under additional support constraints, so do not turn the low-pass rule into a universal statement about occupied bandwidth.

**Bandpass sampling.** Suppose a real signal occupies only $[f_L,f_H]$ and its negative-frequency mirror. We can use a lower sample rate if we know which band to recover and keep the two copies apart. Fit the positive band into one Nyquist zone of width $f_s/2$. For zone number $m\ge 2$, the two edges must satisfy
$$
(m-1)\frac{f_s}{2}\le f_L<f_H\le m\frac{f_s}{2}.
$$

Solving for the clock and requiring the interval to be nonempty gives
$$
\begin{aligned}
\frac{2f_H}{m}&\le f_s\le\frac{2f_L}{m-1},\\
2&\le m\le\left\lfloor\frac{f_H}{f_H-f_L}\right\rfloor.
\end{aligned}
$$

Equality leaves no margin for transition bands, drift or energy at a band edge. Choose an interior rate. For the band 70--90 kHz, the following two choices both work. All frequencies in the table are in kHz. Read each image from the original low edge to the original high edge.

::: {.compact-table}
| Zone and clock | Ideal rates | Image |
|---|---:|---:|
| 3 at 64 | 60 to 70 | 6 to 26 |
| 4 at 46 | 45 to $46\tfrac23$ | 22 to 2 |
:::

**Zone 3.** Subtract 64 kHz from both edges. The image occupies 6--26 kHz and keeps its frequency order. Its mirror lies below zero. Both fit inside the 32 kHz Nyquist boundaries. Without the original band constraint, a baseband reconstruction would interpret the same samples as a 6--26 kHz waveform.

**Zone 4.** Subtract twice the 46 kHz clock. The band goes from $-22$ to $-2$ kHz. Its positive mirror runs from 22 down to 2 kHz in the original order, so an 80 kHz cosine appears at 12 kHz. Even-numbered zones reverse the order. Account for this inversion when labelling tones or demodulating. The gaps are 2 kHz on each side of DC and 1 kHz at each Nyquist boundary.

A clock above twice the occupied bandwidth, here 40 kHz, is necessary for a positive guard but does not guarantee one. Two different overlaps can defeat the design.

- At 44 kHz, subtracting 88 kHz gives $-18$ to $+2$ kHz. The band crosses **DC** and overlaps its mirror.
- At 50 kHz, subtracting 50 kHz gives 20--40 kHz. The band straddles the **25 kHz Nyquist boundary**, so the reflected part overlaps the unreflected part.

A digital filter cannot undo either collision. Multiply every frequency by 1,000 to apply the zone 4 design to a 70--90 MHz receiver with a 46 MHz clock. The same geometry leaves 2 MHz on each side of DC and 1 MHz at each Nyquist edge, but the hardware still has to acquire a 90 MHz waveform. Specify analogue bandwidth, settling, aperture and clock jitter at the original frequencies.

A low-pass filter below 23 MHz would reject the wanted radio band. An analogue **bandpass** preselector must instead reject other bands that fold onto the wanted image. Its transitions consume the guards, and distortion in the ADC driver after that filter can create new interfering components.

### Aliasing Is a Design Failure Once It Happens

Consider a 7 kHz tone sampled at 10 kHz. Its aliases appear at frequencies equivalent modulo 10 kHz; in the baseband it appears at $|7-10|=3$ kHz. A later digital low-pass filter can remove a 3 kHz tone only by also removing genuine 3 kHz content. The filter cannot determine whether the sample sequence came from a 3 kHz or 7 kHz analogue sinusoid.

You can see the irreversibility directly from the samples. The R version
uses the base `cos` and vectorised arithmetic:

::: {.code-group}

**Python:**

```python
import numpy as np

n = np.arange(12)
x_7k = np.cos(2 * np.pi * 7_000 / 10_000 * n)
x_3k = np.cos(2 * np.pi * 3_000 / 10_000 * n)
print(np.max(np.abs(x_7k - x_3k)))  # approximately 0
```

**R:**

```r
n <- 0:11
x_7k <- cos(2 * pi * 7000 / 10000 * n)
x_3k <- cos(2 * pi * 3000 / 10000 * n)
print(max(abs(x_7k - x_3k)))  # approximately 0
```

:::

The two analogue explanations produce the same real-valued sequence. Once the ADC has emitted those numbers, no digital filter can choose the correct explanation.

![The unit-amplitude 3 kHz and 7 kHz cosines pass through the same samples at 10 kHz. Folding about 5 kHz makes these alternative inputs indistinguishable. Reject the unwanted candidate before sampling.](figures/sampling_aliasing.png)

The anti-aliasing filter must therefore be analogue, or must occur before the sampling operation at an earlier, faster sampling rate. In a practical acquisition chain:

1. define the highest signal frequency you care about;
2. select $f_s$ with room for a transition band;
3. design the analogue anti-aliasing filter to meet the required attenuation at every analogue frequency that aliases into the retained digital band;
4. account for the sensor, amplifier, filter, ADC aperture, clock, and quantisation together;
5. verify the actual spectrum with a test signal and a calibrated measurement path.

Oversampling makes the analogue filter easier: a larger gap between the signal band and Nyquist frequency permits a gentler transition. It does not make aliasing impossible; it moves the engineering boundary.

Turn the attenuation requirement into an amplitude budget. If the wanted 3 kHz component is 10 mV root mean square (RMS) and the 7 kHz blocker is 1 V RMS, requiring its alias to be at most 1% of the wanted amplitude means reducing it to at most 0.1 mV RMS. The necessary attenuation is $20\log_{10}\left(\frac{1}{10^{-4}}\right)=80$ dB. A 60 dB filter leaves 1 mV RMS, a 10% contaminant. If both components are coherent after folding, their phases can produce constructive or destructive amplitude error; adding their powers as though they were independent noise is wrong.

For a measurement retaining only 0--3 kHz at a 10 kHz rate, the first out-of-band frequencies that fold directly into that retained interval begin at 7 kHz. Attenuation from 5 kHz onward is a conservative requirement when the entire principal interval must be clean. A design can instead exploit an unused 3--5 kHz guard band, provided it models all aliases and discards that digital guard band later. In either case, the analogue front end must avoid overload before filtering: a clipped amplifier creates in-band products that an otherwise adequate anti-alias filter cannot remove.

### Reconstruction and the Zero-Order Hold

An ideal sinc interpolator is noncausal and infinitely long. A digital-to-analogue converter (DAC) commonly holds each sample until the next update. Each step lasts $T_s$ seconds, so the rectangular pulse has area $T_s$ and its centre is half a sample late. Its Fourier transform is
$$
H_{\mathrm{ZOH}}(f)=T_s\,\operatorname{sinc}(fT_s)e^{-j\pi fT_s}.
$$

Relative to the DC gain $T_s$, the phase factor gives the half-sample delay. The sinc factor reduces high-frequency amplitudes. At 3 kHz with $f_s=10$ kHz, the magnitude factor is $\operatorname{sinc}(0.3)\approx0.858$, about $-1.33$ dB. An analogue reconstruction filter suppresses the images around multiples of $f_s$. That filter or a digital equaliser can also compensate the droop within a chosen band, subject to noise and image amplification. Equalising the hold cannot separate the 3 kHz and 7 kHz tones that already collided at the ADC.

When DSP documentation says “the output is a 1 kHz sine”, ask whether it means the discrete sequence has a normalised digital frequency, the DAC output has a 1 kHz analogue component, or the entire reconstruction chain has been characterised. Those are related but not identical statements.

### Quantisation and Signal-to-Quantisation-Noise Ratio

An ideal $B$-bit uniform quantiser maps an amplitude range into $2^B$ levels with step size $\Delta$. The error $e[n]=x_q[n]-x[n]$ is bounded approximately by $\pm\frac{\Delta}{2}$ when the input is not overloaded. Under common assumptions—error uncorrelated with the signal and approximately uniform—the error power is $\frac{\Delta^2}{12}$.

To find the ideal signal-to-noise ratio (SNR), take the limiting full-scale peak $A=2^{B-1}\Delta$ with no clipping. A sine has RMS amplitude $A/\sqrt{2}$, so the power ratio expressed in decibels is
$$
\begin{aligned}
\mathrm{SNR}_{\mathrm{q}}
&=10\log_{10}\left(\frac{A^2/2}{\Delta^2/12}\right)\\
&=10\log_{10}\left(\tfrac32\,2^{2B}\right)\\
&\approx (6.02B+1.76)\,\mathrm{dB}.
\end{aligned}
$$

This is a reference, not a guarantee. Missing codes, nonlinearity, thermal noise, clock jitter, reference noise, and analogue distortion reduce real effective number of bits (ENOB). A low-amplitude signal also uses fewer quantisation levels and therefore has worse signal-to-quantisation-noise ratio relative to its own amplitude.

**Small quantiser example.** Take a 3-bit mid-rise quantiser on $[-1,1)$. Eight codes give a step of $\Delta=2/8=0.25$. The positive reconstruction levels are $0.125,0.375,0.625,0.875$. Their negatives give the other four levels.

```{=latex}
\begin{samepage}
```

Each code represents the midpoint of a cell. For example, $-0.62$ falls between $-0.75$ and $-0.50$, so it reconstructs as $-0.625$. Subtract the input from the reconstruction in each row to check the error sign.

| Input $x$ | Reconstruction $x_q$ | Error $x_q-x$ |
|---:|---:|---:|
| $-0.90$ | $-0.875$ | $+0.025$ |
| $-0.62$ | $-0.625$ | $-0.005$ |
| $-0.10$ | $-0.125$ | $-0.025$ |
| $+0.12$ | $+0.125$ | $+0.005$ |

All four errors have magnitude below $\Delta/2=0.125$. At the boundary $0.75$, rounding to the lower or upper midpoint gives $0.625$ or $0.875$, hence an error of $-0.125$ or $+0.125$. Specify a tie rule and an overload rule. For example, saturating an input of $1.1$ at $0.875$ gives an error of $-0.225$. That exceeds half a step and depends directly on the input.

```{=latex}
\end{samepage}
```

Now consider a 12-bit ADC spanning $-1$ to $+1$ V. Under the uniform-error model the step and RMS noise are
$$
\begin{aligned}
\Delta&=\frac{2\,\mathrm{V}}{4096}\approx488.3\,\mu\mathrm{V},\\
\sigma_q&=\frac{\Delta}{\sqrt{12}}\approx141.0\,\mu\mathrm{V}.
\end{aligned}
$$

To compare two input levels, divide each sine's peak by $\sqrt{2}$ and use the same noise denominator in both ratios.
$$
\begin{aligned}
20\log_{10}\frac{0.7071\,\mathrm{V}}{141.0\,\mu\mathrm{V}}&\approx74.0\,\mathrm{dB},\\
20\log_{10}\frac{7.071\,\mathrm{mV}}{141.0\,\mu\mathrm{V}}&\approx34.0\,\mathrm{dB}.
\end{aligned}
$$

Reducing the peak from 1 V to 10 mV costs 40 dB. Amplifying the small signal before conversion can use more codes, but the amplifier's noise, gain uncertainty, and overload margin then enter the budget. Digital gain afterwards scales the signal and the already acquired errors together.

If uncorrelated front-end noise contributes 100 $\mu$V RMS, combining it with the ideal quantisation noise gives $\sqrt{141^2+100^2}=172.9$ $\mu$V RMS. This root-sum-square addition applies to independent or uncorrelated random errors. It does not justify combining deterministic spurs, calibration bias, or coherent interference in the same way. Integrating a measured noise density over the actual analogue bandwidth is preferable to borrowing a quoted RMS noise measured in an unspecified bandwidth.

ENOB derived from signal-to-noise-and-distortion ratio (SINAD) uses $\frac{\mathrm{SINAD}-1.76}{6.02}$ for the full-scale-sine reference. A measured 68 dB SINAD corresponds to about 11.0 effective bits under that convention. SINAD includes distortion power as well as noise; SNR measurements often exclude harmonics. Quoting ENOB without the input frequency, amplitude, bandwidth, and harmonic treatment conceals the conditions of the measurement. An ADC may achieve a higher ENOB at low frequency than near its analogue bandwidth limit.

For a reduced-level sine test, a full-scale-referred ENOB convention adds the level correction to SINAD before calculating bits. State that correction if you use it. Averaging reduces uncorrelated noise but cannot remove a repeatable harmonic, missing-code distortion or clipping.

**Dither.** A constant voltage between thresholds always maps to one code. A sine smaller than one least significant bit (LSB) can produce repeating errors rich in harmonics. Adding deliberate randomness before quantisation varies the threshold crossings. The error depends on whether we can remove that randomness afterwards.

- **Subtractive.** Add a known independent uniform value spanning one step and subtract that same value after quantisation. With ideal rounding and no overload, the remaining error is uniform and independent of the input, with variance $\Delta^2/12$. The [subtractive dither result in §4.1](https://hajim.rochester.edu/ece/sites/zduan/teaching/ece472/reading/Lipshitz_1992.pdf) assumes exact subtraction. Software can reproduce a shared sequence. An ADC seldom has an exact digital record of the analogue perturbation.
- **Non-subtractive.** Add two independent uniform values on $[-\Delta/2,\Delta/2]$. Their sum has a triangular probability density function (TPDF) on $[-\Delta,\Delta]$, with variance $\Delta^2/6$. Leave it in the output.

For this triangular dither and an ideal rounding quantiser without overload, [Lipshitz, Wannamaker and Vanderkooy, §5.4](https://hajim.rochester.edu/ece/sites/zduan/teaching/ece472/reading/Lipshitz_1992.pdf) give the total error statistics relative to the original input. The mean is zero and the variance is $\Delta^2/4$. The price in noise power relative to the uniform-error model is
$$
10\log_{10}\left(\frac{\Delta^2/4}{\Delta^2/12}\right)
\approx4.77\,\mathrm{dB}.
$$

The first two moments are independent of input level. The whole error distribution need not be. Reserve headroom for dither because clipping invalidates these guarantees. Averaging dithered samples can reveal a mean below one LSB, but each sample remains quantised. Report the bandwidth and uncertainty of the average.

### Clock Jitter and Aperture Effects

Sampling time errors matter more at high frequency and high slew rate. If the intended sample time is $t_n=nT_s$ but the actual time is $t_n+\varepsilon_n$, then to first order
$$
x(t_n+\varepsilon_n)\approx x(t_n)+\varepsilon_n x'(t_n).
$$

For a sine with peak amplitude $A$ and frequency $f_{\mathrm{in}}$ hertz, the slope has RMS value $2\pi f_{\mathrm{in}}A/\sqrt{2}$ over full cycles. Suppose the sampling phases represent that cycle and the zero-mean timing error is independent of phase, with RMS value $\sigma_t$ seconds. Multiplying the RMS slope by $\sigma_t$ estimates the RMS voltage error. Dividing by the signal RMS $A/\sqrt{2}$ cancels the amplitude. In decibels the signal-to-noise ratio is therefore
$$
\mathrm{SNR}_{\mathrm{jitter}}\approx -20\log_{10}(2\pi f_{\mathrm{in}}\sigma_t)\,\mathrm{dB},
$$

provided $2\pi f_{\mathrm{in}}\sigma_t\ll1$. The argument of the logarithm is dimensionless. With $\sigma_t=1$ ps, or $10^{-12}$ s, the error-to-signal ratios are
$$
\begin{aligned}
2\pi(3\times10^3)(10^{-12})&\approx1.88\times10^{-8},\\
2\pi(70\times10^6)(10^{-12})&\approx4.40\times10^{-4}.
\end{aligned}
$$

At 3 kHz the jitter limit is about 154.5 dB, so other errors usually dominate. At 70 MHz it falls to 67.1 dB, equivalent to about 10.9 bits if jitter alone limited SINAD. To reach 90 dB at that frequency, solve for the maximum RMS jitter.
$$
\begin{aligned}
\sigma_t&\le\frac{10^{-90/20}}{2\pi(70\times10^6\,\mathrm{Hz})}\\
&\approx7.19\times10^{-14}\,\mathrm{s}\approx72\,\mathrm{fs}.
\end{aligned}
$$

Independent clock and aperture contributions of 800 fs and 600 fs RMS give $\sqrt{800^2+600^2}=1{,}000$ fs RMS, well over budget. Add independent error powers before converting to decibels. Correlated errors require a covariance model, and periodic jitter can produce sidebands.

A fixed aperture delay shifts the effective sample time and may be calibrated; random variation of that time is aperture jitter. Aperture duration describes the interval over which the circuit acquires the voltage and can cause a deterministic bandwidth response. [Analog Devices' aperture tutorial](https://www.analog.com/media/en/training-seminars/tutorials/mt-007.pdf) distinguishes these timing quantities. They require separate error-budget entries even when a data sheet groups them under sampling specifications.

These errors interact with the analogue filter. If an unwanted sine is 1 V peak and the allowed aliased contribution is 100 microvolts peak, the filter needs at least 80 dB attenuation at that sine's original frequency. If several interferers alias into the same bin with stable phase, their amplitudes can add; independent broadband contributions add in power. A quoted attenuation at Nyquist alone does not certify rejection at every frequency that folds into the retained measurement band. Test the entire analogue input range relevant to the sensor and interference environment.

The same 1 ps uncertainty gives about 104 dB at 1 MHz and 64 dB at 100 MHz. Raising the target at 100 MHz to 80 dB requires
$$
\sigma_t\le\frac{10^{-80/20}}{2\pi(10^8\,\mathrm{Hz})}
\approx1.59\times10^{-13}\,\mathrm{s}=159\,\mathrm{fs}.
$$

Use the relevant jitter bandwidth and the original analogue input frequency. Undersampling can make the displayed alias frequency small, yet the timing error still acts on the full analogue slope before folding.

A finite averaging aperture is a different effect. In an ideal rectangular-aperture model of width $\tau_a$, the sampled value is an average over that interval, with amplitude response $\operatorname{sinc}(f\tau_a)$ and a timing phase determined by whether the aperture is centred or begins at the stated sample time. At 100 MHz, a 1 ns aperture gives $\operatorname{sinc}(0.1)=0.9836$, about -0.143 dB. A deterministic aperture droop can be calibrated within a usable band; random jitter cannot be undone from the sample sequence alone. Real track-and-hold circuits are not necessarily rectangular averagers, so use this model to distinguish effects and measure the actual response.

Sample-rate error changes the frequency axis even when individual sample jitter is tiny. A 20 parts-per-million clock error produces a 0.2 Hz error when labelling a 10 kHz tone. Over a minute, two such independently clocked streams can drift by milliseconds. A precision measurement needs a calibrated timebase; a long-running multidevice stream may need asynchronous rate conversion or explicit timestamp-based alignment.

## The DFT, FFT, and Fast Convolution

The DTFT is continuous in frequency; real programs operate on finite records. This chapter develops the finite transform, its geometry and calibration, the FFT algorithm, and the boundary rules needed for fast convolution.

### Orthogonality of the DFT Basis

Let $W_N=e^{-j2\pi/N}$. The synthesis vector for bin $k$ has entries $b_k[n]=W_N^{-kn}$. To test two such vectors we conjugate the first. For indices $k,r$ between $0$ and $N-1$, this gives
$$
\langle b_k,b_r\rangle=\sum_{n=0}^{N-1}b_k^*[n]b_r[n]
=\sum_{n=0}^{N-1}e^{j\frac{2\pi(r-k)n}{N}}.
$$

Check one term before summing. For $N=4$, $k=0$ and $r=1$, the product at $n=1$ is $1^* W_4^{-1}=j$. Reversing the sign gives $-j$ but leaves the sum zero. If $r=k$, the sum is $N$. If $r\ne k$, it is a finite geometric series whose numerator is $1-e^{j2\pi(r-k)}=0$ while the denominator is nonzero, so the sum is zero. The DFT coefficient $X[k]=\langle b_k,x\rangle$ measures alignment. Divide by the squared length $\langle b_k,b_k\rangle=N$ to obtain the weight of $b_k$ in the reconstruction.

This explains exact bin alignment. A bin-centred complex exponential occupies one synthesis basis direction; a real sinusoid occupies a conjugate pair, except at DC and Nyquist. It is orthogonal to the remaining directions over the record. An off-bin sinusoid does not fit that grid, so its coefficients are distributed across it. Leakage is a geometry problem before it is a window problem.

### The DFT

For a length-$N$ sequence, the DFT is
$$
X[k]=\sum_{n=0}^{N-1}x[n]e^{-j\frac{2\pi kn}{N}},
\qquad k=0,\ldots,N-1,
$$

with inverse
$$
x[n]=\frac{1}{N}\sum_{k=0}^{N-1}X[k]e^{j\frac{2\pi kn}{N}}.
$$

The DFT treats the input as one period of a periodic sequence, so index zero follows index $N-1$. Leakage occurs when the observed waveform does not continue consistently across this assumed period. Do not diagnose it merely by testing $x[N-1]=x[0]$: an exactly on-bin sinusoid normally has unequal adjacent endpoint samples and still has no rectangular-window leakage. Its next sample at index $N$ agrees with sample zero, which is the relevant periodic continuation. An off-bin sinusoid instead cannot be represented by one periodic basis component and spreads across bins. Abruptly joining incompatible waveform continuations is useful intuition for that spread, rather than a necessary endpoint-equality test.

The bin spacing is $\Delta f=\frac{f_s}{N}$. This is the spacing between evaluated frequencies, not automatically the smallest frequency difference the data can resolve. Resolution depends on record duration $T=\frac{N}{f_s}$, window shape, signal-to-noise ratio, and the separation and relative amplitudes of the components. Zero-padding increases the density of plotted samples in the interpolated spectrum; it does not increase the information or the fundamental main-lobe width.

### A Complete Four-Point DFT

Take $x=[1,2,3,4]$ and use the unnormalised forward convention above. The four basis angles are $0$, $\frac{\pi}{2}$, $\pi$, and $\frac{3\pi}{2}$. The coefficients are
$$
\begin{aligned}
X[0]&=1+2+3+4=10,\\
X[1]&=1+2e^{-j\pi/2}+3e^{-j\pi}+4e^{-j3\pi/2}\\
    &=1-2j-3+4j=-2+2j,\\
X[2]&=1-2+3-4=-2,\\
X[3]&=1+2e^{-j3\pi/2}+3e^{-j3\pi}+4e^{-j9\pi/2}\\
    &=1+2j-3-4j=-2-2j.
\end{aligned}
$$

The DC coefficient is the sum, so the average value is $\frac{X[0]}{N}=2.5$. The other coefficients describe departures from that average in the basis directions; for example $\arg(-2+2j)=3\pi/4$. If the sample rate is $f_s=8$ kHz, bin $k$ is evaluated at $f_k=\frac{kf_s}{N}$: the bins are $0$, $2$ kHz, $4$ kHz, and $6$ kHz. For a real sequence, the last bin is conventionally read as $-2$ kHz because $6$ kHz and $-2$ kHz differ by the sampling rate. Thus the complex pair $X[1]$ and $X[3]$ describes a 2 kHz oscillatory component with a phase determined by the coefficient angle, while $X[2]$ is the Nyquist component.

The inverse transform makes the scaling visible. For example,
$$
\begin{aligned}
4x[0]&=X[0]+X[2]+X[1]+X[3]\\
    &=10-2+(-2+2j)+(-2-2j)\\
    &=4,\\
x[0]&=4/4=1,
\end{aligned}
$$

and the same $\frac{1}{4}$ factor combines all four coefficients to recover each other sample. The forward transform has no $\frac{1}{N}$ factor, so the inverse must have it. A library that places the factor elsewhere can be equally valid, but the product of the forward and inverse scaling conventions must still reconstruct the samples.

This small result also exhibits conjugate symmetry: $X[3]=X[1]^*$, and $X[0]$ and $X[2]$ are real because they are their own conjugate partners. Parseval provides an independent numerical check:
$$
\sum_{n=0}^{3}|x[n]|^2=1+4+9+16=30,
$$

whereas
$$
\frac14\sum_{k=0}^{3}|X[k]|^2
=\frac14(100+8+4+8)=30.
$$

If a hand-written FFT returns coefficients whose squared magnitudes fail this identity, inspect the sign, indexing, and scale before interpreting any peaks. The identity is not just a theorem for ideal real arithmetic; it is a useful test oracle.

Four quantities that are often conflated are visible even in this four-point example. At 8 kHz, four samples span $T=\frac{4}{f_s}=0.5$ ms and give $\Delta f=\frac{1}{T}=2$ kHz. Padding the same four samples with twelve zeros to make a 16-point FFT gives a 500 Hz plotting grid, but the observation is still 0.5 ms and two tones separated by less than the original record's effective main-lobe width have not become distinguishable. The unnormalised coefficients at the original frequency grid are consistent with the shorter record; for a tone-amplitude estimate, divide by the number of actual non-padded samples and by any window coherent gain, not automatically by 16. For a PSD, use the window power denominator based on the samples that contain data, while using the padded FFT only to evaluate the density on a finer frequency grid.

Windowing adds a different calibration issue. For an interior real tone, its positive-frequency windowed coefficient includes the desired contribution $\frac{A}{2}\sum w$ and a contribution from its negative-frequency image; an offset or other tones contribute their own shifted window transforms. When those extra contributions vanish or are negligible, $\frac{2|X_w[k_0]|}{\sum w}$ recovers or approximates peak amplitude. Bin alignment on a padded grid alone does not ensure this. DC and Nyquist require different factors. The window's mean-square factor, not its coherent gain, belongs in a noise PSD normalisation. Record duration determines the information and nominal bin spacing; zero-padding determines the density of evaluated points; coherent gain calibrates a suitably separated deterministic on-bin amplitude; mean-square window energy calibrates noise power. They solve different problems.

The four-point result also shows why a coefficient is not itself an amplitude in physical units. $X[1]=-2+2j$ has magnitude $2\sqrt{2}$, but it is a projection accumulated over four samples. The corresponding average complex sinusoid coefficient is $\frac{X[1]}{N}$, and a real sinusoid's positive-frequency peak amplitude uses an additional factor of two because its energy is split between positive and negative frequencies. If the samples are in volts, the discrete coefficient is also in volts under this convention; the $\frac{1}{N}$ factor changes its numerical normalisation, not its physical dimension. If the sample interval is included in a continuous-time Fourier-integral approximation, an additional factor of $T_s$ introduces volt-seconds. State which quantity is being calibrated before attaching engineering units to a plot.

A useful sanity check is to change only one knob at a time. Doubling $f_s$ while holding $N$ fixed doubles the observed bandwidth and doubles $\Delta f$ because the record becomes half as long. Doubling the duration while holding $f_s$ fixed doubles $N$ and halves $\Delta f$. Doubling the FFT length by appending zeros changes neither of those physical facts. Applying a Hann window changes coherent gain and noise bandwidth but not the sample times. These distinctions prevent a visually denser zero-padded curve from being reported as a higher-resolution measurement.

### Conjugate Symmetry and One-Sided Spectra

For real $x[n]$, reading indices modulo $N$,
$$
X[N-k]=X[k]^*.
$$

The negative-frequency half is redundant. For even $N$, the DC bin $k=0$ and Nyquist bin $k=\frac{N}{2}$ are self-conjugate and real-valued. A one-sided amplitude spectrum normally doubles the magnitude of interior positive-frequency bins but not DC or Nyquist. The exact factor depends on whether the transform is peak amplitude, RMS amplitude, power, or a density per hertz.

For a real signal with a sinusoid of peak amplitude $A$ exactly on a positive-frequency bin, a common one-sided peak-amplitude estimate is
$$
A_{\mathrm{estimate}}=\frac{2|X[k]|}{N},
$$

with the doubling exception for DC and Nyquist. Windowing requires coherent-gain correction and negligible image and offset contributions for an interior tone; an off-bin tone also needs a treatment of scalloping and leakage if you want an amplitude estimate.

Consider the voltage $x[n]=0.2+0.8\cos(2\pi\,50n/1000)$ for $0\le n<1000$ at 1,000 Hz. With a rectangular window, $X[0]=200$ V and $X[50]=X[950]=400$ V. The DC bin stands alone. Combine the two tone bins before converting peak to RMS.
$$
\begin{aligned}
A_{\mathrm{DC}}&=\frac{200}{1000}\,\mathrm{V}=0.2\,\mathrm{V},\\
A_{\mathrm{peak}}&=\frac{2(400)}{1000}\,\mathrm{V}=0.8\,\mathrm{V},\\
A_{\mathrm{RMS}}&=\frac{0.8}{\sqrt{2}}\,\mathrm{V}\approx0.5657\,\mathrm{V},\\
A_{\mathrm{RMS}}^2&=\frac{0.8^2}{2}\,\mathrm{V}^2=0.32\,\mathrm{V}^2.
\end{aligned}
$$

The cosine averages to zero over the record, so the cross term with the offset vanishes. Total mean square is $(0.2^2+0.32)\,\mathrm{V}^2=0.36\,\mathrm{V}^2$. Removing the mean leaves a variance of $0.32\,\mathrm{V}^2$. Check how the PSD treats DC before comparing it with either number.

For even $N$, a Nyquist cosine $A\cos(\pi n)=A(-1)^n$ has one self-conjugate coefficient $X[\frac{N}{2}]=NA$. Its sampled RMS is $|A|$, not $\frac{|A|}{\sqrt2}$, because its squared samples are always $A^2$. The Nyquist sine $A\sin(\pi n)$ is identically zero, exposing the phase ambiguity at the sampling boundary. For odd $N$, the last `rfft` bin has a distinct negative-frequency partner and must be doubled like the other positive-frequency bins.

**One tone spread across three bins.** Now multiply the samples by the periodic Hann window $w[n]=(1-\cos(2\pi n/N))/2$. Write $X_w$ for the DFT of the weighted samples. The window has sums $\sum w=500$ and $\sum w^2=375$. The first sets the amplitude scale for an isolated tone. The second sets the density scale for power. For these interior bins the one-sided calculations are
$$
\begin{aligned}
A[k]&=\frac{2|X_w[k]|}{500},\\
\hat S[k]&=\frac{2|X_w[k]|^2}{1000\cdot375}.
\end{aligned}
$$

Multiply each density by the 1 Hz spacing to find its contribution to mean square. The table shows rounded densities.

::: {.compact-table}
| Hz | $A$ (V) | PSD (V²/Hz) |
|---:|---:|---:|
| 49 | 0.4 | 0.05333 |
| 50 | 0.8 | 0.21333 |
| 51 | 0.4 | 0.05333 |
:::

The centre coefficient has magnitude 200 V and each neighbour has magnitude 100 V. Read the calibrated peak amplitude of 0.8 V at the centre. The neighbours are parts of the same window response. For power, sum the densities and multiply by the spacing. Using the rounded values we obtain
$$
\begin{aligned}
P&=\Delta f\sum_{k=49}^{51}\hat S[k]\\
 &\approx1\,\mathrm{Hz}\times0.31999\,\mathrm{V}^2/\mathrm{Hz}\\
 &\approx0.32\,\mathrm{V}^2.
\end{aligned}
$$

Keeping only the centre loses one third.

The rectangular centre density is $0.32$ V$^2$/Hz. The Hann peak is lower because power occupies a wider lobe, although tone amplitude and power are unchanged. Window equivalent noise bandwidth is
$$
B_w=f_s\frac{\sum_nw^2[n]}{|\sum_nw[n]|^2}.
$$

It is 1 Hz for this rectangular record and 1.5 Hz for the periodic Hann. For the separated 50 Hz tone, multiplying its Hann centre PSD by $B_w$ gives its RMS-squared amplitude; overlapping offset or image contributions invalidate that shortcut. Multiplying every PSD bin by $B_w$ and summing does not conserve total power: overlapping lobes would be counted repeatedly. A density integrates with frequency-grid spacing; an amplitude-calibrated squared spectrum uses a different normalisation.

Apply the Hann window before padding. The FFT length sets the grid, but the window sums set the scales. NumPy returns nonnegative bins directly. R keeps bins zero through $\lfloor N_{\mathrm{FFT}}/2\rfloor$ of the full transform.

**Does a grid point guarantee the right amplitude?** At length 4,000 the 50 Hz tone occupies bin 200. At length 4,001 its coordinate is 200.05, so the nearest bin gives about 0.79992 V. Return to length 4,000 and vary the tone frequency $f_0$ while keeping the same offset, phase and amplitude. Each of these tones lands exactly on a grid point.

::: {.compact-table}
| Tone (Hz) | Bin | Estimate (V) |
|---:|---:|---:|
| 50 | 200 | 0.8 |
| 52 | 208 | 0.8 |
| 50.25 | 201 | 0.799999498 |
| 1 | 4 | 0.6 |
:::

To explain the last two readings, define the window transform in hertz by
$$
W(f)=\sum_n w[n]e^{-j2\pi fn/f_s}.
$$

Write the cosine as two complex exponentials with amplitude 0.4 V each. At $f_0$ the positive-frequency component sees $W(0)$. The DC offset is $f_0$ away and the negative-frequency image is $2f_0$ away. In volts the coefficient at the selected bin is therefore
$$
\begin{aligned}
E&=0.2W(f_0)+0.4W(2f_0),\\
X_w[k]&=0.4W(0)+E.
\end{aligned}
$$

At 50 and 52 Hz the two unwanted terms vanish. At 50.25 Hz they leave a small complex residual. At 1 Hz the offset lies in the adjacent Hann bin, with $W(1)=-250$ and $W(2)=0$. This gives
$$
\begin{aligned}
E&=0.2(-250)+0=-50,\\
A[4]&=2|200-50|/500=0.6\,\mathrm{V}.
\end{aligned}
$$

The code predicts the reading by adding the complex terms before taking the magnitude. By the triangle inequality, the absolute amplitude error cannot exceed $2|E|/\sum w$. The check tests exact recovery only when this bound is negligible.

**Recovering the tone with a model.** If the frequency is known, fit the unwindowed samples to a constant plus cosine and sine. With $\theta_n=2\pi f_0 n/f_s$, the model is
$$
x[n]=c+a\cos\theta_n+b\sin\theta_n.
$$

At 1 Hz, the samples at indices 0 and 500 give $c+a=1$ and $c-a=-0.6$. Their half-sum gives $c=0.2$, their half-difference gives $a=0.8$, and the sample at 250 gives $c+b=0.2$, so $b=0$. The recovered peak is $\sqrt{a^2+b^2}=0.8$ V.

These coefficients reproduce all four noiseless records exactly, including the 50.25 Hz case. The three independent columns give a unique least-squares fit with zero residual. A wrong frequency or a missing tone can bias the fit. At DC or Nyquist the sine column vanishes.

**Endpoint check.** Add a 0.6 V alternating component to the 50 Hz case. Its Nyquist amplitude is 0.6 V at length 4,000. At 4,001 the last pair contributes $0.11758\,\mathrm{V}^2$. Missing one loses $0.05879\,\mathrm{V}^2$. Both grids give a weighted mean square of $0.72\,\mathrm{V}^2$.

::: {.code-group}

**Python:**

```python
import numpy as np
from scipy import signal

fs = 1000.0
N = 1000
n = np.arange(N)
tone_hz = 50
tone_amplitude = 0.8
x = 0.2 + tone_amplitude * np.cos(2 * np.pi * tone_hz * n / fs)
w = signal.windows.hann(N, sym=False)
nfft = 4000

def one_sided(x, w, fs, nfft):
    # Window the record first. Padding only changes the frequency grid.
    Xw = np.fft.rfft(w * x, n=nfft)
    f = np.fft.rfftfreq(nfft, d=1 / fs)

    # DC stands alone. Only an even FFT also has a Nyquist bin.
    fold = np.full(len(Xw), 2.0)
    fold[0] = 1.0
    if nfft % 2 == 0:
        fold[-1] = 1.0

    peak_amplitude = fold * np.abs(Xw) / w.sum()
    psd = fold * np.abs(Xw)**2 / (fs * np.sum(w**2))
    return f, peak_amplitude, psd

# Test the offset and image terms at the chosen grid point.
f, peak_amplitude, psd = one_sided(x, w, fs, nfft)
nearest = np.argmin(abs(f - tone_hz))
print("Nearest frequency (Hz) and amplitude (V):", f[nearest],
      peak_amplitude[nearest])
if np.isclose(f[nearest], tone_hz, atol=1e-12, rtol=0) and 0 < tone_hz < fs / 2:
    offset_term = 0.2 * np.sum(w * np.exp(-2j * np.pi * tone_hz * n / fs))
    image_term = (tone_amplitude / 2) * np.sum(
        w * np.exp(-4j * np.pi * tone_hz * n / fs))
    contamination = 2 * abs(offset_term + image_term) / w.sum()
    predicted = 2 * abs(
        (tone_amplitude / 2) * w.sum() + offset_term + image_term
    ) / w.sum()
    print("Predicted amplitude and error bound (V):", predicted, contamination)
    assert np.isclose(peak_amplitude[nearest], predicted, atol=1e-12, rtol=0)
    if contamination < 1e-12:
        assert np.isclose(peak_amplitude[nearest], tone_amplitude, atol=1e-12, rtol=0)
else:
    print("Exact interior-tone calibration is not established on this grid.")

# Keep a fixed 50 Hz fixture for both grids, including the alternating voltage.
nyquist_amplitude = 0.6
test = 0.2 + 0.8 * np.cos(2 * np.pi * 50 * n / fs) + nyquist_amplitude * (-1)**n
for size in (nfft, nfft + 1):
    f, peak_amplitude, psd = one_sided(test, w, fs, size)
    df = fs / size
    power = psd.sum() * df
    print("FFT length, last bin (Hz), last and total power (V²):",
          size, f[-1], psd[-1] * df, power)

    weighted_mean_square = np.sum((w * test)**2) / np.sum(w**2)
    assert np.isclose(power, weighted_mean_square, atol=1e-12, rtol=0)
    if size % 2 == 0:
        assert np.isclose(peak_amplitude[-1], nyquist_amplitude,
                          atol=1e-12, rtol=0)
```

**R:**

```r
fs <- 1000.0
N <- 1000
n <- 0:(N - 1)
tone_hz <- 50
tone_amplitude <- 0.8
x <- 0.2 + tone_amplitude * cos(2 * pi * tone_hz * n / fs)
w <- 0.5 * (1 - cos(2 * pi * n / N))  # periodic Hann
nfft <- 4000

one_sided <- function(x, w, fs, nfft) {
  # Window the record first. Padding only changes the frequency grid.
  padded <- c(w * x, rep(0, nfft - length(x)))
  bins <- 0:(nfft %/% 2)
  Xw <- fft(padded)[bins + 1]
  f <- bins * fs / nfft

  # DC stands alone. Only an even FFT also has a Nyquist bin.
  fold <- rep(2.0, length(Xw))
  fold[1] <- 1.0
  if (nfft %% 2 == 0) {
    fold[length(fold)] <- 1.0
  }

  peak_amplitude <- fold * Mod(Xw) / sum(w)
  psd <- fold * Mod(Xw)^2 / (fs * sum(w^2))
  list(f = f, peak_amplitude = peak_amplitude, psd = psd)
}

# Test the offset and image terms at the chosen grid point.
tone <- one_sided(x, w, fs, nfft)
nearest <- which.min(abs(tone$f - tone_hz))
cat("Nearest frequency (Hz) and amplitude (V):", tone$f[nearest],
    tone$peak_amplitude[nearest], "\n")
if (abs(tone$f[nearest] - tone_hz) < 1e-12 && tone_hz > 0 && tone_hz < fs / 2) {
  offset_term <- 0.2 * sum(w * exp(-2i * pi * tone_hz * n / fs))
  image_term <- (tone_amplitude / 2) * sum(w * exp(-4i * pi * tone_hz * n / fs))
  contamination <- 2 * Mod(offset_term + image_term) / sum(w)
  predicted <- 2 * Mod(
    (tone_amplitude / 2) * sum(w) + offset_term + image_term
  ) / sum(w)
  cat("Predicted amplitude and error bound (V):", predicted, contamination, "\n")
  stopifnot(abs(tone$peak_amplitude[nearest] - predicted) < 1e-12)
  if (contamination < 1e-12) {
    stopifnot(abs(tone$peak_amplitude[nearest] - tone_amplitude) < 1e-12)
  }
} else {
  cat("Exact interior-tone calibration is not established on this grid.\n")
}

# Keep a fixed 50 Hz fixture for both grids, including the alternating voltage.
nyquist_amplitude <- 0.6
test <- 0.2 + 0.8 * cos(2 * pi * 50 * n / fs) + nyquist_amplitude * (-1)^n
for (size in c(nfft, nfft + 1)) {
  spectrum <- one_sided(test, w, fs, size)
  last <- length(spectrum$f)
  df <- fs / size
  power <- sum(spectrum$psd) * df
  cat("FFT length, last bin (Hz), last and total power (V²):",
      size, spectrum$f[last], spectrum$psd[last] * df, power, "\n")

  weighted_mean_square <- sum((w * test)^2) / sum(w^2)
  stopifnot(abs(power - weighted_mean_square) < 1e-12)
  if (size %% 2 == 0) {
    stopifnot(abs(spectrum$peak_amplitude[last] - nyquist_amplitude) < 1e-12)
  }
}
```

:::

The exact discrete identity uses $\sum_k\hat S[k]\Delta f$. Trapezoidal integration halves endpoint contributions and can differ substantially for DC or Nyquist energy. It is useful for approximating a continuous band integral on a smooth curve, but it is not the exact discrete Parseval check. Report whether a band power uses whole bins, interpolated boundaries, or a line-spectrum model. The [SciPy periodogram documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.periodogram.html) distinguishes density and squared-spectrum scaling explicitly.

### Parseval's Theorem

With the DFT convention above,
$$
\sum_{n=0}^{N-1}|x[n]|^2
=\frac{1}{N}\sum_{k=0}^{N-1}|X[k]|^2.
$$

This is a conservation law for energy under the transform, subject to the chosen normalisation. It is one of the best validation checks for custom FFT code, window corrections, and power calculations. If a spectrum's integrated power does not agree with time-domain mean-square power after accounting for the window and normalisation, do not trust the plot.

### Windowing and Leakage

Multiplying a finite record by a window $w[n]$ convolves its DTFT with the window transform $W$. With our inverse scale the periodic convolution is
$$
X_w(e^{j\omega})=\frac{1}{2\pi}\int_{-\pi}^{\pi}X(e^{j\nu})W(e^{j(\omega-\nu)})\,d\nu.
$$

The window's main lobe controls how close two components can be before they merge; sidelobes control how much a strong component masks nearby weak components.

Common windows encode different trade-offs:

- **Rectangular:** narrow main lobe at fixed record length, but high sidelobes. Suitable when the record contains an integer number of cycles and leakage is not a problem.
- **Hann:** good general-purpose reduction of sidelobes with moderate main-lobe widening.
- **Hamming:** lower first sidelobe than rectangular, with a different sidelobe decay pattern.
- **Blackman:** stronger sidelobe suppression at the cost of wider peaks.
- **Kaiser:** adjustable parameter that makes the trade-off explicit.

Use a window because you can state what trade-off you want, not because a plotting recipe says to. For amplitude measurement, correct for coherent gain. For power spectral density, use the window's mean-square normalisation and the sampling rate.

Coherent gain and scalloping loss are separate. Coherent gain is $G=N^{-1}\sum_nw[n]$, the response to a tone evaluated at its own frequency. Scalloping is the reduced response when that tone lies between the frequencies you evaluate. For an isolated complex tone offset by $\delta$ bins, the nearest-bin amplitude after coherent-gain correction is multiplied by
$$
L_w(\delta)=\frac{\left|\sum_{n=0}^{N-1}w[n]e^{j\frac{2\pi\delta n}{N}}\right|}{\sum_nw[n]}.
$$

For a rectangular window and a half-bin offset, this tends to $\frac{2}{\pi}=0.6366$, or $-3.92$ dB. A periodic Hann window has $G=0.5$, but correcting that factor still leaves a half-bin response of approximately $0.8488$, or $-1.42$ dB. Thus an isolated 1 V peak real tone well away from DC and Nyquist at 50.5 Hz in a one-second record can give a nearest-bin estimate around 0.849 V with Hann, despite correct coherent-gain scaling. Near the endpoints or with nearby tones, the positive- and negative-frequency lobes interact, so those simple isolated-tone figures are approximations.

Zero-padding by an even factor puts the exact half-bin frequency on the denser grid and can remove the grid mismatch in this clean example. It does not narrow the window lobe or separate two unresolved tones. Frequency fitting, correctly calibrated interpolation, or a flat-top window may be better for amplitude metrology. A flat-top window reduces scalloping over a bin at the expense of a broader main lobe and higher noise bandwidth. Integrating a tone's full leakage lobe is another option, but that estimates power using the power normalisation and includes any neighbouring noise. Dividing one off-bin maximum by coherent gain alone is not a complete amplitude measurement.

### Spectral Leakage Worked Example

Record 1,000 samples at 1 kHz. The unpadded bin spacing is 1 Hz. For the upper and lower-left panels of Figure 2, add a unit 50 Hz cosine and a 50.5 Hz cosine of peak amplitude 0.75. With $t$ in seconds the waveform is
$$
\begin{aligned}
x(t)&=\cos(2\pi\,50t)\\
    &\quad+0.75\cos(2\pi\,50.5t).
\end{aligned}
$$

Follow the dotted wrap from the last stored sample $x[N-1]$ (solid point) to $x[0]$ (open point). To test the assumed period, calculate the *next* value of the original waveform, at one second. The first cosine completes 50 cycles while the second completes 50½.
$$
\begin{aligned}
x[N]&=1-0.75=0.25,\\
x[0]&=1+0.75=1.75.
\end{aligned}
$$

The periodic extension repeats the starting value in place of that continuation. In a rectangular window the off-bin cosine contributes a Dirichlet-kernel lobe spread across bins. The 1 Hz spacing tells us where we sample the spectrum. The window determines the lobe width.

The correct response depends on the question. If you need to estimate a known sinusoid's amplitude and frequency, fit a sinusoidal model or use an estimator designed for that task. If you need a robust view of broadband noise, use a windowed PSD estimate. If you need to inspect transients, a single long FFT hides their timing and a short-time method is more appropriate.

![The top and lower-left panels use a 50 Hz cosine of amplitude 1 plus a 50.5 Hz cosine of amplitude 0.75. The lower-right panel isolates a unit 50.5 Hz cosine. Both spectra correct for coherent gain and use 0 dB for amplitude 1. The Hann window lowers sidelobes and widens the main lobe.](figures/dft_windowing.png)

```{=latex}
\clearpage
```

### Why the Naive DFT Is Expensive

The direct DFT evaluates $N$ sums, each with $N$ terms, for $O(N^2)$ complex operations. For $N=1,048,576$, that is on the order of a trillion pairwise contributions. The FFT computes the same mathematical DFT in roughly $O(N\log_2N)$ operations by reusing subexpressions.

### Radix-2 Decimation in Time

For even $N$, split the input into even and odd samples:
$$
\begin{aligned}
X[k]&=\sum_{m=0}^{N/2-1}x[2m]e^{-j2\pi k(2m)/N}\\
&\quad+\sum_{m=0}^{N/2-1}x[2m+1]e^{-j2\pi k(2m+1)/N}.
\end{aligned}
$$

Define $E[k]$ and $O[k]$ as the length-$N/2$ transforms of the even and odd subsequences. The odd terms carry the extra phase $W_N^k=e^{-j2\pi k/N}$. Raising $k$ by $N/2$ leaves both shorter transforms unchanged and reverses the sign of that phase factor. For $0\le k<N/2$ the two outputs are
$$
\begin{aligned}
X[k]&=E[k]+W_N^kO[k],\\
X[k+N/2]&=E[k]-W_N^kO[k].
\end{aligned}
$$

The pair of additions is the butterfly. For $[1,2,3,4]$, the shorter transforms are $E=[4,-2]$ and $O=[6,-2]$. At $k=1$ the multiplier is $-j$, giving $-2+2j$ and $-2-2j$, the same pair obtained by direct summation. When $N$ is a power of two, recursing until transforms of length one gives $\log_2N$ stages, each doing $N$-scale work. This is the Cooley–Tukey decomposition published in 1965; related decompositions were known earlier, but the algorithm made the speedup operationally important.

The FFT is not an approximation to the DFT. Apart from roundoff and implementation details, it produces the same DFT values. A larger FFT does not magically improve the underlying record's resolution; it only changes how efficiently and densely you evaluate the transform.

### Practical FFT Details

Libraries choose conventions for sign, normalisation, array ordering, and treatment of real input. Check them. In NumPy, `fft` returns the unnormalised forward transform and `ifft` applies the $\frac{1}{N}$ scaling; `rfft` exploits Hermitian symmetry for real input. `fftfreq` returns signed bin frequencies, while `rfftfreq` returns the nonnegative frequencies corresponding to `rfft`.

For this short example we fix an even length of 2,000 samples. Only then does the final one-sided bin sit at Nyquist. For a variable record length, use the parity check in the earlier `one_sided` helper. Both implementations should find the tone at 123 Hz.

::: {.code-group}

**Python:**

```python
import numpy as np

fs = 2_000.0
duration = 1.0
t = np.arange(0.0, duration, 1.0 / fs)
x = 0.7 * np.sin(2 * np.pi * 123.0 * t)

window = 0.5 * (1 - np.cos(2 * np.pi * np.arange(len(x)) / len(x)))
X = np.fft.rfft(x * window)
f = np.fft.rfftfreq(len(x), d=1.0 / fs)

# Magnitude, corrected for the window's coherent gain.
coherent_gain = window.mean()
amplitude = 2 * np.abs(X) / (len(x) * coherent_gain)
amplitude[[0, -1]] /= 2  # DC and Nyquist are not doubled.
peak_frequency = f[np.argmax(amplitude)]
print(f"peak ~= {peak_frequency:.1f} Hz")
```

**R:**

```r
fs <- 2000.0
duration <- 1.0
t <- seq(0.0, duration - 1.0 / fs, by = 1.0 / fs)
x <- 0.7 * sin(2 * pi * 123.0 * t)

window <- 0.5 * (1 - cos(2 * pi * (0:(length(x) - 1)) / length(x)))
X <- fft(x * window)[1:(length(x) / 2 + 1)]
f <- (0:(length(x) / 2)) * fs / length(x)

# Magnitude, corrected for the window's coherent gain.
coherent_gain <- mean(window)
amplitude <- 2 * Mod(X) / (length(x) * coherent_gain)
amplitude[c(1, length(amplitude))] <-
  amplitude[c(1, length(amplitude))] / 2
peak_frequency <- f[which.max(amplitude)]
cat(sprintf("peak ~= %.1f Hz\n", peak_frequency))
```

:::

The code uses an exactly on-bin sinusoid and a periodic Hann window. If the input frequency is not aligned with a bin, the maximum bin is only a quantised estimate of the peak and remains subject to scalloping after coherent-gain correction. Interpolating nearby bins may improve a frequency estimate for a clean sinusoid, but it is not a general cure for leakage.

### Circular Versus Linear Convolution

The inverse DFT of a product of two length-$N$ DFTs is circular convolution:
$$
y[n]=\sum_{k=0}^{N-1}x[k]h[(n-k)\bmod N].
$$

If you need linear convolution of sequences of lengths $L$ and $M$, zero-pad both to at least $L+M-1$ before multiplying their FFTs. For streaming signals, overlap-add and overlap-save divide the input into blocks, manage the boundary samples, and reuse one filter transform. Forgetting this distinction creates wraparound artefacts that can look like instability or ringing.

Here is the wraparound in a sequence small enough to calculate by hand. Let $x=[1,2,3]$ and $h=[10,1]$. Their linear convolution is
$$
y_{\mathrm{lin}}=[10,21,32,3],
$$

because the last input sample contributes $3$ one sample beyond the end of $x$. If we instead use a length-three circular convolution, we embed $h$ as $[10,1,0]$ and obtain
$$
y_{\mathrm{circ}}=[13,21,32].
$$

The first value is $13$ rather than $10$ because the linear-convolution value $3$ at index 3 wraps modulo 3 into index 0. That extra term is not a resonant response or a filter transient; it is the boundary condition imposed by the length-three DFT.

The fix is to use $N\ge L+M-1=4$. With zero-padded sequences $x_z=[1,2,3,0]$ and $h_z=[10,1,0,0]$, multiplication of their four-point DFTs followed by the inverse DFT gives
$$
\operatorname{IFFT}_4\{\operatorname{DFT}_4(x_z)\operatorname{DFT}_4(h_z)\}
=[10,21,32,3].
$$

The zeros create enough unused positions that no nonzero linear-convolution output wraps into the useful interval. In overlap-save, the same fact is managed by discarding the first $M-1$ circular outputs of each block; in overlap-add, each block's tail is added to the next block. The algorithm is correct only when the padding or discarded-sample rule matches the assumed convolution boundary.

### FFT Numerical Error and Performance

Floating-point FFTs accumulate roundoff. The error is normally small relative to the transform, but very large dynamic ranges can bury weak components. Use double precision when the noise floor matters, avoid repeated forward/inverse transforms when a single operation will do, and validate with Parseval and known tones.

Performance depends on factorisation, memory layout, cache, single-instruction, multiple-data (SIMD) operations, threading, and whether real-input routines can be used. Powers of two are convenient but not mandatory; modern libraries handle mixed-radix lengths well. Padding to a convenient length can improve speed or visual interpolation. It changes the transform grid, but it does not change the observation duration; amplitude and PSD scaling must still refer to the actual data and window energy rather than treating the appended zeros as new measurements.

### Parseval, Inner Products, and Matched Filters

The four-point energy check compared a record with itself. To compare two length-$N$ records, expand each in the synthesis vectors $b_k$. Each expansion contributes a factor $1/N$. Orthogonality eliminates all terms with unequal indices and contributes $N$ for each remaining pair. Using the same order of arguments as in correlation, we obtain
$$
\begin{aligned}
\langle x,y\rangle
&=\sum_{n=0}^{N-1}x^*[n]y[n]\\
&=\frac{1}{N}\sum_{k=0}^{N-1}X^*[k]Y[k].
\end{aligned}
$$

The $\frac{1}{N}$ is required because the forward transform has no scale and the inverse carries $\frac{1}{N}$. If both transforms use the unitary factor $\frac{1}{\sqrt{N}}$, the same identity has no factor. This distinction matters in matched-filter code: omitting the factor changes a correlation score and any threshold derived from it, even when the peak location looks correct.

For coloured noise, let $\mathbf{R}$ be its Hermitian positive definite covariance matrix. Components measured with high noise variance should count less. For instance, independent coordinates with variances 1 and 4 receive weights 1 and $1/4$. The weighted inner product is
$$
\langle x,y\rangle_{\mathbf{R}}=\mathbf{x}^{\mathrm H}\mathbf{R}^{-1}\mathbf{y}.
$$

With identity covariance it must agree with the ordinary score.

Take one-sample records $x=[1]$ and $y=[j]$. Their one-point transforms are unchanged, so all three checks give
$$
\begin{aligned}
x^*[0]y[0]&=1\cdot j=j,\\
X^*[0]Y[0]/1&=1\cdot j=j,\\
\mathbf{x}^{\mathrm H}\mathbf{I}^{-1}\mathbf{y}&=1\cdot1\cdot j=j.
\end{aligned}
$$

Conjugating the second argument instead gives $-j$. Real inputs hide the reversal because their time-domain products are real. Checking only magnitudes or the energy of one complex record also misses the phase error. Use distinct complex inputs and compare the signed complex score.

Whitening means filtering or linearly transforming data so that the noise covariance is approximately the identity: after transformation, different coordinates have equal variance and no correlation in the model. In the frequency domain, an approximate implementation divides by the square root of the noise PSD, with care where that PSD is small. It is a change of metric for detection, not a claim that the physical noise has disappeared.

### Toeplitz and Circulant Operators

Linear convolution by a fixed finite sequence can be written as multiplication by a Toeplitz matrix, meaning that each descending diagonal contains the same coefficient. The matrix is banded for a short FIR. Circular convolution is multiplication by a circulant matrix, whose rows are cyclic shifts of one another, and the DFT diagonalises every circulant matrix:
$$
C=F^{-1}\Lambda F.
$$

Here $F$ is the forward DFT matrix and $\Lambda$ is diagonal with the DFT of the zero-padded filter on its diagonal. The three operations are a transform, one multiplication per bin and an inverse transform. This is the linear-algebra reason FFT convolution works. The input and filter must be embedded into a large enough circulant system to reproduce the desired Toeplitz multiplication. Padding is not a cosmetic implementation detail; it changes which operator you are applying.

## The Z-Transform, Poles, Zeros, and Stability

The Fourier transform describes steady-state frequency behaviour. The $z$-transform adds growth and decay, making causality, transients, stability, and invertibility explicit.

### Definition and Region of Convergence

The bilateral $z$-transform of $x[n]$ is
$$
X(z)=\sum_{n=-\infty}^{\infty}x[n]z^{-n}.
$$

The region of convergence (ROC) is the set of complex $z$ values where the sum converges absolutely. The same algebraic rational expression can represent different sequences if the ROC differs. Write the unit step as $u[n]=1$ for $n\ge0$ and zero otherwise. For a nonzero constant $a$, the fraction
$$
\frac{1}{1-az^{-1}}
$$

has two possible time-domain interpretations.

::: {.compact-table}
| Support | Sequence | ROC |
|---|---|---|
| Right | $a^n u[n]$ | $\lvert z\rvert>\lvert a\rvert$ |
| Left | $-a^n u[-n-1]$ | $\lvert z\rvert<\lvert a\rvert$ |
:::

The $z$-transform adds growth or decay to the Fourier analysis through $z=re^{j\omega}$. The DTFT is the $z$-transform evaluated on the unit circle, $z=e^{j\omega}$, when the ROC includes that circle.

Check both regions directly. For the right-sided sequence, the geometric series
$$
\sum_{n=0}^{\infty}a^nz^{-n}=\sum_{n=0}^{\infty}\left(\frac{a}{z}\right)^n
$$

converges when $|z|>|a|$. The samples live at $n=0,1,2,\ldots$, so this is a causal, right-sided sequence: the ROC extends outward from the pole and includes $z=\infty$. For the left-sided sequence, write $n=-m$ with $m=1,2,\ldots$:
$$
-\sum_{m=1}^{\infty}a^{-m}z^m=-\sum_{m=1}^{\infty}\left(\frac{z}{a}\right)^m,
$$

which converges when $|z|<|a|$. Its samples live at $n=-1,-2,\ldots$, so the ROC extends inward towards $z=0$ and includes the origin. The algebraic fraction is the same, but the time direction is not. A rational expression without its ROC is therefore incomplete information.

For a two-sided rational sequence, the ROC is usually an annulus between pole radii. For example, combining a right-sided term with a pole at radius $0.5$ and a left-sided term with a pole at radius $1.5$ gives an ROC of exactly $0.5<|z|<1.5$. It excludes the poles themselves because the corresponding geometric terms diverge there. The unit circle is inside this annulus, so the sequence can have a well-defined DTFT even though it is neither causal nor purely right-sided. In contrast, a causal system with outermost pole radius $0.9$ has ROC $|z|>0.9$, which includes the unit circle and is BIBO stable; a causal pole at radius $1.02$ gives an ROC outside $1.02$, excludes the unit circle, and has an impulse response that grows.

This is also why “the poles are inside the unit circle” is shorthand that assumes causality. Stability itself means that the unit circle lies in the ROC. Causality selects the outside ROC; anti-causality selects the inside ROC. The same pole locations can describe a stable left-sided sequence or an unstable right-sided sequence depending on that selection.

Make the annulus example explicit with
$$
h[n]=(0.5)^n u[n]-(1.5)^n u[-n-1].
$$

Its transform is $H(z)=\frac{1}{1-0.5z^{-1}}+\frac{1}{1-1.5z^{-1}}$, with ROC exactly $0.5<|z|<1.5$. Its right-sided absolute sum is 2, and its left-sided absolute sum is $\sum_{m=1}^\infty(1.5)^{-m}=2$, so it is BIBO stable despite having a pole outside the unit circle. It is noncausal: earlier output values can depend on future input values. Selecting the outside ROC $|z|>1.5$ for the same fraction instead gives two right-sided modes, one growing as $1.5^n$, and an unstable causal system. The fraction and pole plot alone do not distinguish them.

Initial conditions add another distinction. The transfer function describes the zero-state response; a recurrence with stored nonzero state also has a zero-input response. For $y[n]=0.9y[n-1]+x[n]$ and $y[-1]=2$, that extra response is $2(0.9)^{n+1}$ for $n\ge0$. Writing $Y=HX$ without this term erases the stored energy. A unilateral $z$-transform, summing from zero onward, brings initial-state terms into the transformed recurrence explicitly. Use the bilateral transform for support and ROC reasoning and the unilateral form or state equations when solving a startup problem.

### Transfer Functions, Poles, and Zeros

For an LTI system with zero initial conditions,
$$
H(z)=\frac{Y(z)}{X(z)}=\frac{\sum_{k=0}^{M}b_kz^{-k}}
{1+\sum_{k=1}^{N}a_kz^{-k}}.
$$

Write the ratio as polynomials in $z$ and cancel common factors. Zeros are roots of the remaining numerator and poles are roots of the remaining denominator. Evaluating $H(z)$ on the unit circle gives the frequency response if that circle lies in the ROC. A zero near a unit-circle angle suppresses that frequency. A pole near the unit circle boosts the response and lengthens the transient. The pole-zero plot is therefore a geometric summary of a filter's frequency selectivity and time behaviour.

The geometry is literal. If a rational transfer function is written in factored form, then on $z=e^{j\omega}$ its magnitude is proportional to the product of distances from the point on the unit circle to the zeros, divided by the product of distances to the poles:
$$
|H(e^{j\omega})|\propto
\frac{\prod_i|e^{j\omega}-z_i|}{\prod_i|e^{j\omega}-p_i|}.
$$

At the angle of a zero on the unit circle, the numerator distance is zero and the response has an exact notch. A zero at that angle but away from the circle reduces the distance without forcing cancellation. Near a pole's angle, a small denominator distance can produce a peak, limited by its radius and any numerator cancellation. The angle locates the mode; the radius determines persistence. The exact peak can shift from the pole angle because other poles and zeros also contribute. A pole near zero decays rapidly; a pole near one retains a mode for many samples.

For a real-coefficient filter, non-real poles and zeros occur in conjugate pairs. A point at angle $\omega_0$ therefore has a partner at $-\omega_0$, producing a pair of equal-magnitude features at positive and negative frequency. This is the pole-zero counterpart of conjugate symmetry in the DFT. Moving around the unit circle asks “how much does the system respond at this sinusoidal frequency?” Moving radially asks “what growth or decay rate is present in the transient?”

For a causal rational filter, the ROC is outside the outermost pole. BIBO stability requires the unit circle to lie in the ROC, which for the causal case means all poles are strictly inside it. A pole exactly on the unit circle is a boundary case: it may produce a bounded response for some inputs but is not BIBO stable.

### Difference Equations From $H(z)$

Starting with
$$
H(z)=\frac{b_0+b_1z^{-1}+b_2z^{-2}}
{1+a_1z^{-1}+a_2z^{-2}},
$$

we substitute $H(z)=Y(z)/X(z)$ for the zero-state response and cross-multiply. Each factor $z^{-1}$ delays the corresponding sequence by one sample, giving
$$
\begin{aligned}
&y[n]+a_1y[n-1]+a_2y[n-2]\\
&\quad=b_0x[n]+b_1x[n-1]+b_2x[n-2].
\end{aligned}
$$

The sign convention is worth checking: libraries often store denominator coefficients `[1, a1, a2]` but implement the feedback subtraction implied by moving the delayed output terms to the right-hand side. A sign error can turn a stable low-pass into an unstable oscillator.

**Concrete example.** Consider the first-order smoother $y[n]=0.9y[n-1]+x[n]$ with zero initial state and a unit-step input. Its output is
$$
y[n]=10(1-0.9^{n+1}).
$$

To reach 90% of the final value, require $0.9^{n+1}\le0.1$. Since $\ln(0.9)<0$, dividing the logarithms reverses the inequality. We need $n+1\ge\ln(0.1)/\ln(0.9)\approx21.85$, so the first qualifying index is 21. The discrete-time time constant is approximately $-\frac{1}{\ln(0.9)}=9.5$ samples. At a 1 kHz sample rate that is about 9.5 ms. The pole location is therefore not just a stability label: it predicts both the level and the time the filter takes to settle.

### Resonators and a Pole Pair

A complex-conjugate pole pair at radius $r$ and angle $\omega_0$ produces a real resonator. As $r$ approaches 1, the resonance becomes narrower and the ring-down lasts longer. The approximate quality factor grows as the pole approaches the unit circle, but high selectivity raises sensitivity to coefficient quantisation and frequency drift.

This is the same trade-off seen in analogue circuits. The $z$-plane does not eliminate physics; it gives a convenient coordinate system for discrete-time dynamics.

Put numbers on the trade-off. Let a second-order resonator have poles at
$$
p_{1,2}=r e^{\pm j\omega_0},\qquad \omega_0=0.2\pi,
$$

and let the sample rate be 1 kHz. The pole frequency is then $f_0=\frac{\omega_0f_s}{2\pi}=100$ Hz. With the constant numerator used below and $r=0.9$, the magnitude maximum is approximately 98.78 Hz, not exactly the pole frequency. Its denominator is
$$
1-2r\cos(0.2\pi)z^{-1}+r^2z^{-2},
$$

or, in the time domain,
$$
\begin{aligned}
y[n]&=2r\cos(0.2\pi)y[n-1]\\
    &\quad-r^2y[n-2]+x[n].
\end{aligned}
$$

With a unit impulse and zero state, the response is an oscillation at approximately 100 Hz whose envelope decays like $r^n$. For $r=0.9$, the envelope time constant is
$$
n_{1/e}=-\frac{1}{\ln(0.9)}\approx9.5\text{ samples},
$$

and it falls by 60 dB after $\frac{\ln(10^{-3})}{\ln(0.9)}\approx66$ samples, or 66 ms. For $r=0.99$, the corresponding values are about 99.5 samples and 688 samples, or 688 ms. Both systems are stable, but the second can audibly or measurably ring for nearly a second after a short impulse.

Near resonance, a useful approximation for the full-width half-power bandwidth is
$$
\mathrm{BW}_{3\mathrm{dB}}\approx\frac{(1-r)f_s}{\pi}
$$

when $r$ is close to one, the conjugate peak is well separated, and the numerator varies slowly around $\omega_0$. That gives roughly 31.8 Hz for $r=0.9$ and 3.18 Hz for $r=0.99$, with approximate quality factors $Q\approx3.1$ and $Q\approx31$. The approximation is for intuition; evaluate the actual response for a design. Raising $r$ improves selectivity but makes coefficient quantisation, frequency drift, overload, and startup state more consequential. A practical resonator must specify both its desired bandwidth and its allowed ring-down, not just its centre frequency.

### Minimum Phase and Invertibility

A causal stable rational system with all finite zeros strictly inside the unit circle and a nonzero direct term $h[0]$ has a causal stable inverse and is minimum phase in that strict sense. The direct-term condition excludes a hidden pure delay. Among causal stable systems with a given magnitude response, the minimum-phase version has the smallest group delay in a useful sense. Moving a zero outside the unit circle to its reciprocal conjugate preserves the *shape* of the magnitude response on the unit circle, but reciprocal replacement alone changes the magnitude by a constant factor. Renormalise the gain if the absolute passband level must also be preserved; do not treat “same magnitude response” as automatic without that gain adjustment.

For example, $H(z)=1-0.5z^{-1}$ has inverse $\frac{1}{1-0.5z^{-1}}$, a causal stable recurrence. Its minimum magnitude is 0.5, so exact inversion amplifies some components by at most two. Changing 0.5 to 0.999 leaves the inverse stable but permits a gain of 1000 near DC: mathematical invertibility does not promise usable noise performance. In contrast, $1-2z^{-1}$ has a causal inverse whose impulse response grows as $2^n$. You can choose a stable anti-causal inverse offline, but that choice needs future samples and a boundary model.

Now include a transport delay: $H(z)=z^{-3}(1-0.5z^{-1})$. The nondelay factor is minimum phase, but $\frac{1}{H(z)}=\frac{z^3}{1-0.5z^{-1}}$ advances by three samples and is not causal. A causal inverse can recover the input **with** three samples of retained delay, or an offline inverse can advance a stored record while handling its ends. Some references call such a system minimum phase “up to a delay”; state that convention explicitly whenever you claim a causal inverse. Zeros on the unit circle are also excluded because they become inverse poles on the stability boundary.

Exact inversion is safe only when the inverse is stable and the signal does not contain frequencies where the original response is near zero. Deconvolution that divides by tiny spectral values amplifies noise. Regularisation is often the correct answer: replace a fragile inverse with a controlled estimate.

## Designing Digital Filters

A filter design is an approximation problem with requirements for magnitude, phase, delay, transients, and resource use. Start with those requirements, then choose FIR or IIR and a design method.

### FIR Linear Phase

Let $M$ denote FIR order, so there are $M+1$ taps. A real FIR filter with symmetric coefficients,
$$
h[n]=h[M-n],\qquad 0\le n\le M,
$$

has a frequency response whose phase is linear apart from sign changes. Pairing taps at $n$ and $M-n$ factors out $e^{-j\omega M/2}$ and leaves a real cosine sum. Between zeros its phase slope is $-M/2$, so its group delay is exactly $M/2$ samples. At a response zero the phase is undefined. Antisymmetric coefficients provide other linear-phase responses useful for differentiators and Hilbert transformers. Linear phase means all frequencies experience the same delay; it does not mean zero delay.

The exact, zero-phase ideal low-pass filter has a two-sided sinc impulse response and therefore cannot run in real time without an approximation and delay. Offline forward-backward filtering can cancel phase, but it squares the magnitude response and introduces edge-handling choices. “Zero phase” is a property of an offline procedure, not a free causal filter design.

### Start With a Specification

“Remove the noise” is not a filter specification. A usable specification states the signal band, unwanted band, acceptable gain error, attenuation, phase or delay requirement, sample rate, available computation, and whether the system is causal.

For a low-pass filter, write down at least:

- passband edge $f_p$;
- stopband edge $f_{\mathrm{stop}}$ in hertz,
- maximum peak-to-peak passband ripple $R_p$ in dB and a separate gain tolerance,
- minimum stopband attenuation $A_s$ in dB;
- allowed group delay and transient length;
- sample rate $f_s$ and expected coefficient representation.

The transition width $f_{\mathrm{stop}}-f_p$ controls the order. A narrower transition needs more taps for an FIR or a higher order for an IIR. Increasing stopband attenuation also costs order. If the specification does not mention the transition band, the design problem is underspecified.

Here is a compact specification-to-verification example. Suppose a 48 kHz measurement path must preserve content through $f_p=4$ kHz and reject interference from $f_{\mathrm{stop}}=6$ kHz upward. Set the acceptance criteria to peak-to-peak passband ripple no greater than $R_p=0.10$ dB over $0$--$4$ kHz, stopband attenuation at least $A_s=80$ dB over $6$--$24$ kHz, and group delay no greater than 2.0 ms with variation no greater than 0.05 ms across the passband. The 2 kHz transition band is part of the requirement, as are the delay limits. A candidate that meets the magnitude numbers but has 5 ms of delay fails this measurement path; a candidate with flat magnitude but a stopband floor of $-65$ dB also fails.

Verification should evaluate the actual coefficients, not only the design request. On a dense frequency grid, compute $20\log_{10}|H(e^{j\omega})|$ and check the maximum and minimum passband values, the worst stopband value, and the unwrapped phase derivative in the passband. Also test frequencies exactly at both edges and a finer grid around every local extremum, because a coarse grid can skip a narrow ripple peak. Then measure an impulse and a step: the impulse exposes coefficient ordering and unexpected long tails, while the step exposes startup and overshoot. Finally run a full-scale sine at 3 kHz and a 7 kHz sine through the deployed numeric structure; the first checks calibrated passband gain and the second checks the implemented attenuation, including quantisation and saturation. Acceptance criteria must apply to the production coefficient format and causal boundary policy.

For example, a linear-phase FIR candidate with delay $80$ samples has delay $\frac{80}{48{,}000}=1.667$ ms, so it has room under the 2.0 ms limit. Its passband phase should be approximately $-\omega\,80$ radians, giving nearly constant group delay. An IIR candidate may use fewer operations and have lower nominal delay, but it must be checked for frequency-dependent group delay and for whether its startup transient violates the measurement's settling rule. The specification does not select the filter family by itself; it defines what a candidate has to prove.

Magnitude and phase are separate requirements. A filter can have an excellent magnitude response and unacceptable waveform distortion. Conversely, an all-pole IIR may meet a magnitude specification at a fraction of the FIR cost while adding frequency-dependent delay. The correct choice follows the signal's meaning: a detection system may care about matched response and timing, a measurement system may need calibrated amplitude and phase, and a monitoring display may accept substantial delay.

Complete the 4 kHz/6 kHz example with a candidate you can actually accept. Use 181 taps, a 5 kHz midpoint cutoff, and a Kaiser window with $\beta=9$. The 90-sample delay is 1.875 ms, below the 2 ms limit. Define the passband level tolerance as $-0.05$ to $+0.05$ dB in addition to the 0.10 dB peak-to-peak ripple requirement; ripple alone would accept a perfectly flat response at the wrong gain. For startup, require a unit step with zero prehistory to settle within $10^{-12}$ of unity after 180 samples.

For a unit step starting at index zero, the output at index $n$ sums the taps
through $n$ or the last tap, whichever comes first. The cumulative sums
therefore give the whole startup response. At index 180 and every later
index, the absolute error must be at most $10^{-12}$. Full support begins
at index $N-1$ for $N$ taps, when every tap has seen the step. The two
indices coincide for 181 taps. In R, index $n$ occupies position $n+1$.

Both versions check symmetry before using the exact nominal delay of
$(N-1)/2$ samples. At 48 kHz the 2 ms limit is 96 samples. Python also
measures the delay across the passband. The separate comparison with the
nominal value allows for numerical roundoff in this measurement without
relaxing the delay limit. R uses the analytic delay, constant throughout
the passband for this symmetric filter.

The R implementation constructs the taps directly. Start with the ideal low-pass impulse response, centre it on sample 90, taper it with the Kaiser window and divide by the tap sum for unit DC gain. The [windowed-sinc design](#windowed-sinc-fir-design) below explains the formula. Python requests the same construction from the filter design routine.

::: {.code-group}

**Python:**

```python
import numpy as np
from scipy import signal

fs_hz = 48_000
numtaps = 181
cutoff_hz = 5_000
beta = 9.0
pass_hz, stop_hz = 4_000, 6_000
limit_ms = 2.0
deadline = 180  # fixed sample index
tolerance = 1e-12  # normalised output units

h_design = signal.firwin(
    numtaps, cutoff_hz, window=("kaiser", beta), fs=fs_hz, scale=True
)
# Include both specified edges and Nyquist explicitly.
grid_hz = np.linspace(0, fs_hz / 2, 262_145)
grid_hz = np.unique(np.r_[grid_hz, pass_hz, stop_hz])
_, response = signal.freqz(h_design, worN=grid_hz, fs=fs_hz)
db = 20 * np.log10(np.maximum(np.abs(response), np.finfo(float).tiny))
pass_db = db[grid_hz <= pass_hz]
stop_db = db[grid_hz >= stop_hz]
ripple_db = np.ptp(pass_db)
attenuation_db = -stop_db.max()

support = numtaps - 1
nominal_samples = support / 2
delay_ms = 1_000 * nominal_samples / fs_hz
delay_hz = np.linspace(0, pass_hz, 8_193)
_, measured = signal.group_delay(
    (h_design, [1.0]), w=delay_hz, fs=fs_hz
)
variation_ms = 1_000 * np.ptp(measured) / fs_hz

# After the last tap, the step stays at the sum of all taps.
step = np.cumsum(h_design)
error = np.abs(step - 1.0)
support_error = error[support]
deadline_error = error[min(deadline, support):].max()

print("Passband minimum (dB):", pass_db.min())
print("Passband maximum (dB):", pass_db.max())
print("Ripple (dB):", ripple_db)
print("Attenuation (dB):", attenuation_db)
print("Nominal delay (ms):", delay_ms)
print("Delay variation (ms):", variation_ms)
print("Full support (sample index):", support)
print("Error at full support:", support_error)
print("Deadline (sample index):", deadline)
print("Maximum error from deadline:", deadline_error)
print("Settled by deadline:", deadline_error <= tolerance)

# Check the specification after reporting the measurements.
assert pass_db.min() >= -0.05 and pass_db.max() <= 0.05
assert ripple_db <= 0.10 and attenuation_db >= 80.0
np.testing.assert_allclose(h_design, h_design[::-1], atol=1e-15, rtol=0)
np.testing.assert_allclose(h_design.sum(), 1.0, atol=1e-14, rtol=0)
assert nominal_samples <= limit_ms * fs_hz / 1_000
np.testing.assert_allclose(measured, nominal_samples, atol=1e-10, rtol=0)
assert variation_ms <= 0.05
assert support_error <= tolerance
assert deadline_error <= tolerance
```

**R:**

```r
fs_hz <- 48000
numtaps <- 181
cutoff_hz <- 5000
beta <- 9
pass_hz <- 4000
stop_hz <- 6000
limit_ms <- 2
deadline <- 180  # fixed sample index
tolerance <- 1e-12  # normalised output units

support <- numtaps - 1
n <- 0:support
m <- n - support / 2
sinc <- function(z) ifelse(abs(z) < 1e-14, 1, sin(pi * z) / (pi * z))
fc <- cutoff_hz / fs_hz
radius <- 2 * m / support
kaiser <- besselI(beta * sqrt(1 - radius^2), 0) / besselI(beta, 0)
h_design <- 2 * fc * sinc(2 * fc * m) * kaiser
h_design <- h_design / sum(h_design)

# Include both specified edges and Nyquist explicitly.
grid_hz <- seq(0, fs_hz / 2, length.out = 32769)
grid_hz <- sort(unique(c(grid_hz, pass_hz, stop_hz)))
response <- vapply(grid_hz, function(freq) {
  sum(h_design * exp(-2i * pi * freq * n / fs_hz))
}, complex(1))
db <- 20 * log10(pmax(Mod(response), .Machine$double.xmin))
pass_db <- db[grid_hz <= pass_hz]
stop_db <- db[grid_hz >= stop_hz]
ripple_db <- diff(range(pass_db))
attenuation_db <- -max(stop_db)

nominal_samples <- support / 2
delay_ms <- 1000 * nominal_samples / fs_hz
# R position 1 represents sample zero.
step <- cumsum(h_design)
error <- abs(step - 1)
support_error <- error[support + 1]
first <- min(deadline, support) + 1
deadline_error <- max(error[first:numtaps])

cat("Passband minimum (dB):", min(pass_db), "\n")
cat("Passband maximum (dB):", max(pass_db), "\n")
cat("Ripple (dB):", ripple_db, "\n")
cat("Attenuation (dB):", attenuation_db, "\n")
cat("Nominal delay (ms):", delay_ms, "\n")
cat("Full support (sample index):", support, "\n")
cat("Error at full support:", support_error, "\n")
cat("Deadline (sample index):", deadline, "\n")
cat("Maximum error from deadline:", deadline_error, "\n")
cat("Settled by deadline:", deadline_error <= tolerance, "\n")

# Check the specification after reporting the measurements.
stopifnot(min(pass_db) >= -0.05, max(pass_db) <= 0.05)
stopifnot(ripple_db <= 0.10, attenuation_db >= 80)
stopifnot(max(abs(h_design - rev(h_design))) < 1e-14)
stopifnot(abs(sum(h_design) - 1) < 1e-14)
stopifnot(nominal_samples <= limit_ms * fs_hz / 1000)
stopifnot(support_error <= tolerance)
stopifnot(deadline_error <= tolerance)
```

:::

The rounded measured passband extrema are approximately $-0.000177$ and $+0.000184$ dB; peak-to-peak ripple is 0.00036 dB, worst stopband attenuation is about 92.2 dB, and group delay is 1.875 ms throughout the passband within numerical precision. Every stated magnitude and delay criterion passes. A dense grid is a numerical acceptance check, not a symbolic bound between grid points; refine local extrema if a candidate approaches a limit. This candidate has enough margin that small grid refinement does not decide acceptance. Do not infer an optimal tap count from this result: the window design buys comfortable margin at a known computational cost.

Change only `numtaps` to 193. The delay becomes 96 samples, exactly 2 ms,
but full support moves to index 192. The maximum absolute error from index
180 onward is about $4.89\times10^{-5}$, so the final check fails even though
the full-support error is within tolerance. The deadline error includes the
largest excursion after index 180, since a single early crossing of the final
level would not establish settling. For a shorter filter the step has already
reached its constant value by the deadline, so the code uses the last
cumulative sum for all later outputs.

To test the implementation rather than just its coefficients, filter 3 kHz and 7 kHz sinusoids separately, discard the first 180 outputs for the 181-tap filter, and fit sine and cosine components at each known frequency. Their fitted gains should match direct evaluation of $H$ to the selected numeric tolerance. The 7 kHz test avoids mistaking startup energy for stopband leakage, while a test at 6 kHz exercises the actual specified edge. For the 181-tap FIR, an impulse returns the coefficients and the last nonzero output is at index 180. That predicts both the startup horizon and how many zeros a finite-record implementation must append to emit the full tail. A live application normally returns one output per input and preserves the tail in state until later samples arrive.

This acceptance applies to the stated floating-point FIR. If production rounds coefficients, recompute the same measurements and test the actual arithmetic. Its absolute coefficient sum is about 1.942, so $|x[n]|\le1$ guarantees only $|y[n]|\le1.942$, despite unity DC gain. Reserve headroom or lower the input bound if the destination saturates at one. A gain-normalised filter can still overshoot, and a final saturation step would invalidate the linear response assumptions used by the acceptance code.

### FIR Versus IIR

An FIR filter computes a weighted finite sum. It is inherently stable for finite coefficients, can have exact linear phase, and is straightforward to restart or parallelise. Its cost is often a long impulse response, especially when the transition band is narrow at a high sample rate. A causal symmetric FIR has a delay of about half its length.

An IIR filter reuses previous outputs. It can achieve sharp magnitude transitions with far fewer multiplications and lower delay, but its feedback makes stability, quantisation sensitivity, startup state, and phase more complicated. High-order IIR filters should almost never be implemented as one polynomial numerator and denominator in floating point, and especially not in a narrow fixed-point format. Use cascaded second-order sections (biquads) and test the actual implementation.

Neither class dominates. A multirate system may use a linear-phase FIR as an anti-alias filter because the rate reduction makes its cost manageable. A low-latency embedded monitor may choose a biquad cascade. An offline scientific pipeline may use forward-backward IIR filtering, accepting its noncausality and changed magnitude response.

### Windowed-Sinc FIR Design

The ideal discrete-time low-pass frequency response with cutoff $\omega_c$ has impulse response
$$
h_{\mathrm{ideal}}[n]
=\begin{cases}
\dfrac{\omega_c}{\pi}, & n=0,\\[6pt]
\dfrac{\sin(\omega_c n)}{\pi n}, & n\ne0.
\end{cases}
$$

It is two-sided and infinite. For even order $M$, a length-$M+1$ causal FIR shifts a symmetric section by $\frac{M}{2}$ and multiplies it by a window:
$$
h[n]=h_{\mathrm{ideal}}\left[n-\frac{M}{2}\right]w[n],\qquad 0\le n\le M.
$$

Truncation causes Gibbs-like ripples. The window controls the compromise between transition width and sidelobe height. A Kaiser window is useful when you want a continuously adjustable parameter rather than a fixed named window. This method is transparent and often good enough; it does not produce the minimax-optimal filter for arbitrary weighted bands.

The corresponding base R calculation uses the same transparent
windowed-sinc construction and a zero-padded FFT for the response grid:

::: {.code-group}

**Python:**

```python
import numpy as np
from scipy import signal

fs = 48_000.0
numtaps = 161
cutoff = 8_000.0

h = signal.firwin(
    numtaps=numtaps,
    cutoff=cutoff,
    window="hann",
    fs=fs,
)
w, H = signal.freqz(h, worN=16_384, fs=fs)
passband = np.abs(H[w <= 7_000])
stopband = np.abs(H[w >= 10_000])
print("passband ripple (dB):", 20 * np.log10(passband.max() / passband.min()))
print("stopband attenuation (dB):", -20 * np.log10(stopband.max()))
```

**R:**

```r
fs <- 48000.0
numtaps <- 161
cutoff <- 8000.0
n <- 0:(numtaps - 1)
m <- n - (numtaps - 1) / 2
sinc <- function(z) ifelse(abs(z) < 1e-14, 1, sin(pi * z) / (pi * z))
h <- 2 * cutoff / fs * sinc(2 * cutoff / fs * m) *
  (0.5 - 0.5 * cos(2 * pi * n / (numtaps - 1)))
h <- h / sum(h)
nfft <- 32768
H <- fft(c(h, rep(0, nfft - numtaps)))[1:(nfft / 2 + 1)]
w <- (0:(nfft / 2)) * fs / nfft
passband <- Mod(H[w <= 7000])
stopband <- Mod(H[w >= 10000])
cat("passband ripple (dB):", 20 * log10(max(passband) / min(passband)), "\n")
cat("stopband attenuation (dB):", -20 * log10(max(stopband)), "\n")
```

:::

Both grids give about 0.0155 dB ripple through 7 kHz and 76.64 dB rejection above 10 kHz. A requirement for 80 dB there would fail. The measured edges in this example are deliberately different from the design cutoff. A filter whose nominal cutoff is 8 kHz is not a brick wall at 8 kHz. Always measure the response against the actual passband and stopband limits.

### Equiripple and Least-Squares FIR Design

The Parks–McClellan, or Remez, design treats the filter as a weighted approximation problem. In a typical low-pass design it minimises the maximum weighted error over passband and stopband. The resulting error alternates between positive and negative extrema of equal weighted magnitude. This equiripple property is a minimax certificate and usually gives a shorter filter than a simple windowed design for the same worst-case specification.

Least-squares design instead minimises an integrated squared error. It may give a smaller average error while allowing larger local peaks. The choice is a loss-function choice, not a matter of one algorithm being universally better. Weight bands according to the consequences of error. A stopband containing a dangerous interferer may need a much higher weight than a passband where a small ripple is harmless.

### Phase, Group Delay, and Transients

For a frequency response $H(e^{j\omega})=|H(e^{j\omega})|e^{j\phi(\omega)}$, group delay is
$$
\tau_g(\omega)=-\frac{d\phi(\omega)}{d\omega}.
$$

It is measured in samples when $\omega$ is radians per sample, and in seconds after division by $f_s$. Constant group delay preserves waveform alignment across frequencies. Rapidly varying delay can smear transients even when the magnitude response looks acceptable.

An FIR's step response reveals overshoot and settling behaviour. A filter with a narrow transition and high stopband attenuation often rings around sharp edges because a finite filter cannot be both sharply band-limited and compact in time. That ringing is not necessarily an implementation bug; it is the time-domain cost of the frequency-domain specification. The question is whether the ringing is acceptable for the signal and decision being made.

### Analogue Prototypes and IIR Designs {#analog-prototypes-and-iir-designs}

Classical IIR designs begin with an analogue low-pass prototype and map it to a digital filter. Butterworth filters are maximally flat at DC: their magnitude has zero derivatives of the permitted orders at zero frequency, but the response still rolls off towards the cutoff and is not flat throughout the passband. Chebyshev type I trades passband ripple for a sharper transition. Type II puts ripple in the stopband. Elliptic filters ripple in both and achieve the smallest order for given magnitude constraints, at the cost of more complicated phase and pole-zero geometry.

With analogue complex frequency $s$ and sample interval $T_s$, the bilinear transform is
$$
s=\frac{2}{T_s}\frac{1-z^{-1}}{1+z^{-1}},
$$

which maps the stable left half of the $s$-plane inside the unit circle. Substitute $s=j\Omega$ and $z=e^{j\omega}$. Factoring $e^{-j\omega/2}$ out of the numerator and denominator leaves the ratio $j\tan(\omega/2)$. The mapping from digital angle to analogue prototype frequency is therefore nonlinear, with
$$
\Omega=\frac{2}{T_s}\tan\left(\frac{\omega}{2}\right).
$$

To place a digital edge at $\omega_p$, prewarp the analogue prototype edge to $\Omega_p=\frac{2}{T_s}\tan\left(\frac{\omega_p}{2}\right)$. If you skip prewarping at a high fraction of the sample rate, the realised cutoff can be materially displaced.

For a numerical check, use $f_s=48$ kHz and a desired digital passband edge of 4 kHz. Then $T_s=\frac{1}{48{,}000}$ s and $\omega_p=2\pi\left(\frac{4{,}000}{48{,}000}\right)=\frac{\pi}{6}$. The prewarped analogue frequency is
$$
\begin{aligned}
\Omega_p&=2f_s\tan\left(\frac{\omega_p}{2}\right)\\
 &=96{,}000\tan\left(\frac{\pi}{12}\right)\\
 &\approx25{,}723\ \mathrm{rad/s},
\end{aligned}
$$

which is $\frac{\Omega_p}{2\pi}\approx4{,}094$ Hz in ordinary analogue frequency units. If the 6 kHz stopband edge is also used in an order calculation, its prewarped value is $96{,}000\tan(\frac{\pi}{8})\approx39{,}765$ rad/s, or about 6,329 Hz. The analogue prototype therefore sees approximately 4,094 and 6,329 Hz. Applying the inverse mapping to the unrounded values returns exactly 4 and 6 kHz in ideal arithmetic. Measure again after coefficient quantisation.

Impulse invariance maps analogue impulse-response samples into the digital filter. It preserves time-domain samples but replicates the analogue spectrum, so high-frequency analogue content aliases. It is attractive for low-pass designs well below Nyquist and unsafe when the analogue prototype has meaningful energy near or above half the sampling rate.

### Notches and Resonators Directly in the $z$-Plane

To make a notch at $\omega_0$, place zeros at $e^{\pm j\omega_0}$. To control the notch width, place poles at $r e^{\pm j\omega_0}$ with $r<1$:
$$
H(z)=K\frac{1-2\cos(\omega_0)z^{-1}+z^{-2}}
{1-2r\cos(\omega_0)z^{-1}+r^2z^{-2}}.
$$

The zeros force exact cancellation at the target frequency in exact arithmetic. The nearby poles restore gain around the notch and determine selectivity. In finite precision, the zero angle and coefficient values are quantised, so the measured notch depth may be much shallower than the mathematical one. Normalise $K$ at the frequency where unity gain matters; do not assume the unscaled numerator has the desired passband gain.

## Implementing Filters: State, Precision, and Real-Time Constraints

A transfer function is not yet a production implementation. Realisations, state management, coefficient formats, and deadlines determine whether the mathematical filter survives contact with a stream and a processor.

### Direct Forms and Biquad Cascades

A transfer function can be implemented in several algebraically equivalent ways. Direct Form I keeps separate input and output delay lines. Direct Form II combines them to reduce storage but may increase internal dynamic range. Transposed forms often have better numerical behaviour and map well to multiply-accumulate hardware.

For a high-order IIR, factor the denominator and numerator into first- and second-order sections:
$$
H(z)=g\prod_{m=1}^{K}
\frac{b_{0,m}+b_{1,m}z^{-1}+b_{2,m}z^{-2}}
{1+a_{1,m}z^{-1}+a_{2,m}z^{-2}}.
$$

The biquad is the natural unit because complex poles and zeros occur in conjugate pairs for real filters. It limits the sensitivity of each section and makes section-by-section scaling possible.

### State Is Part of the Filter

For a streaming filter, the internal delay elements are state. Processing an array in one call and processing the same array in chunks should produce the same output if the state is carried between chunks. Resetting the state at every callback changes the system and often produces clicks, blocks of transient response, or incorrect low-frequency levels.

Python uses a sixth-order Butterworth low-pass; R uses a self-contained
first-order low-pass to keep the example dependency-free. These filters have
different responses, but demonstrate the same state hand-off. A production
R implementation can replace the recurrence with a biquad cascade without
changing the streaming pattern.

::: {.code-group}

**Python:**

```python
import numpy as np
from scipy import signal

fs = 48_000.0
sos = signal.butter(6, 2_000.0, btype="low", fs=fs, output="sos")
rng = np.random.default_rng(7)
x = rng.normal(size=100_000)

y_initial = signal.sosfilt_zi(sos) * x[0]
y_batch, _ = signal.sosfilt(sos, x, zi=y_initial.copy())
y_stream = np.empty_like(x)
state = y_initial.copy()

start = 0
block_sizes = (257, 1024, 89, 4096, 313)
block_index = 0
while start < len(x):
    block_size = block_sizes[block_index % len(block_sizes)]
    stop = min(start + block_size, len(x))
    y_stream[start:stop], state = signal.sosfilt(
        sos, x[start:stop], zi=state
    )
    start = stop
    block_index += 1

print("max batch/stream difference:", np.max(np.abs(y_batch - y_stream)))
np.testing.assert_allclose(y_stream, y_batch, atol=1e-12, rtol=1e-12)
```

**R:**

```r
fs <- 48000.0
alpha <- exp(-2 * pi * 2000.0 / fs)
set.seed(7)
x <- rnorm(100000)

filter_block <- function(x, state) {
  y <- numeric(length(x))
  for (i in seq_along(x)) {
    state <- (1 - alpha) * x[i] + alpha * state
    y[i] <- state
  }
  list(y = y, state = state)
}

initial_state <- x[1]
batch <- filter_block(x, initial_state)
y_stream <- numeric(length(x))
state <- initial_state
start <- 1
block_sizes <- c(257, 1024, 89, 4096, 313)
block_index <- 1
while (start <= length(x)) {
  stop <- min(start + block_sizes[(block_index - 1) %% length(block_sizes) + 1] - 1,
              length(x))
  result <- filter_block(x[start:stop], state)
  y_stream[start:stop] <- result$y
  state <- result$state
  start <- stop + 1
  block_index <- block_index + 1
}

cat("max batch/stream difference:", max(abs(batch$y - y_stream)), "\n")
stopifnot(max(abs(y_stream - batch$y)) < 1e-12)
```

:::

Both paths now use the same initial state, so the comparison tests block partitioning rather than accidentally comparing a steady-state-start batch path with a zero-state batch path. The state initialisation approximates steady state for a nonzero first sample. For a signal that is known to start at zero, zero state may be correct. There is no universally correct startup state; it encodes a model of what happened before the record began.

For the simpler recurrence $y[n]=0.9y[n-1]+x[n]$, an impulse input and zero state produce $[1,0.9,0.81,0.729,\ldots]$. After the first sample, a realisation that stores the previous output must preserve $y[0]=1$; a transposed realisation that stores the next feedback contribution preserves $0.9$. State values depend on the structure even when the input/output recurrence agrees. Resetting either state to zero makes the next output zero and deletes the filter's ring-down. The discontinuity is an algorithm change, not merely a small numerical difference.

For a normalised biquad, a transposed Direct Form II update can be written as
$$
\begin{aligned}
y&=b_0x+s_1,\\
s_1'&=b_1x-a_1y+s_2,\\
s_2'&=b_2x-a_2y.
\end{aligned}
$$

The right-hand sides use the old states, and the primes become the states for the next sample. Updating $s_2$ first and then using that new value in $s_1'$ implements a different recurrence. In a cascade, every section needs its own pair of states for every channel. Switching coefficient sets while retaining old states can create a transient because the states encode the old structure's history; resetting them creates a different transient. Crossfading complete filter paths or transforming state between compatible structures can help, but the transition itself is time-varying and deserves its own measurement.

The callback also has state beyond the filter. A decimator carries its sample-selection phase, a resampler carries fractional phase and pending input, and an overlap-save convolution carries input history and partially filled blocks. A 48-to-16 kHz decimator started at input index zero retains filtered indices $0,3,6,\ldots$. If a first block has five samples, the next block begins at global index five; its first retained sample is local index one, global index six. Restarting the local selection at zero retains index five and changes the output clock. Preserve that phase even when the filter states are correct.

Empty blocks should leave state unchanged. A final short block should follow the same indexing rules as a full block. Decide whether end-of-stream flushes a finite filter tail, and distinguish emitted samples from zero padding supplied only to flush state. Keep a monotonic input/output sample counter so timestamp and output-length assertions can check these cases. Sharing one state array across unrelated channels is another common error: it creates a physical coupling absent from the specified system.

### Finite Precision and Internal Dynamic Range

A filter can have a bounded external output and still overflow internally. Feedback sections may contain states much larger than the input or output, especially near resonance. Saturating arithmetic avoids wraparound's catastrophic sign changes but introduces nonlinear distortion. Scaling every section to keep its state inside range is safer than multiplying the entire cascade by one final gain.

Coefficient quantisation changes pole and zero locations. The sensitivity is high when poles are close together or close to the unit circle. Use a pole-zero calculation after quantisation, excite the filter with an impulse and a full-scale signal, and measure the maximum internal state—not just the final output. On a fixed-point device, test all plausible input amplitudes and worst-case coefficient combinations.

A zero-input limit cycle is a persistent nonzero output caused by quantised feedback states. It is a direct demonstration that the finite-precision implementation is not the same linear system as the real-coefficient equation. Dither, dead-band logic, higher precision, or a different structure may be needed.

### Offline Zero-Phase Filtering

Forward-backward filtering applies a causal real-coefficient filter to the record and then applies it backward. The phase contributions cancel in the interior, but the magnitude response is applied twice. If the one-pass response is $H(e^{j\omega})$, the idealised forward-backward magnitude is $|H(e^{j\omega})|^2$. The procedure is noncausal and edge handling determines how much of the record is contaminated by padding or startup assumptions.

Use it only when future samples are genuinely available and when the changed magnitude response is accounted for. It is not an acceptable substitute for specifying the latency of a real-time filter.

### Real-Time Constraints Are Deadlines

A real-time DSP process does not merely need a low average runtime. It must finish each block before the next block's deadline. If the audio callback receives 128 samples at 48 kHz, the nominal deadline is 2.667 ms, minus scheduling and I/O margin. One occasional 20 ms execution is a glitch even if the mean runtime is tiny.

Budget separately:

- **latency:** time from an input event to the corresponding output;
- **throughput:** sustained samples or frames per second;
- **memory:** coefficient, state, buffers, and temporary workspace;
- **jitter:** variation in execution or sampling time;
- **energy:** important for battery and thermally constrained devices;
- **precision:** enough bits for the required dynamic range and noise floor.

An FFT with good throughput can still violate latency if its block is too long. A sample-by-sample IIR can have tiny algorithmic latency but poor cache behaviour or an unstable fixed-point state. Profile the deployed structure and worst-case inputs.

Consider a 48 kHz audio callback with 128-sample blocks. The available time is $128/(48{,}000\,\mathrm{Hz})\approx2.667\,\mathrm{ms}$ when each callback must finish within one block. If input copying takes 0.20 ms, the filter and metering 0.35 ms, and the output transfer 0.25 ms, only about 1.87 ms remains for scheduling variance and other work. A benchmark that reports an average of 0.4 ms but occasionally pauses for 4 ms will still produce an audible dropout. Measure a high percentile or worst-case execution time under realistic cache, interrupt, and channel conditions.

A 4,096-point transform of 4,096 consecutive samples spans 85.3 ms of sample history, but that span is not automatically the callback delay. For example, overlap-save with 3,969 taps reuses 3,968 previous samples and accepts 128 new ones per transform. It must still finish each 128-sample callback within its deadline. Buffering and the filter’s group delay are separate latency contributions; a symmetric 3,969-tap FIR has 1,984 samples of group delay, about 41.3 ms at 48 kHz. The block size, state handoff, and deadline belong in the same acceptance document as the filter's frequency response.

### Fixed-Point Representation

A signed fixed-point value with $I$ integer bits and $F$ fractional bits represents multiples of $2^{-F}$ over a finite range. Multiplying two such values produces a value with $2F$ fractional bits and a wider integer range; an implementation must choose where to round and how to rescale. The discarded low bits become quantisation noise, while discarded high bits become overflow or saturation.

**A Q1.3 product.** Here Q1.3 means four signed bits in total, including three fractional bits. The stored integer $q$ represents $q/8$, so 0.75 and 0.625 have codes 6 and 5. Multiplying the integers doubles the number of fractional bits.
$$
\begin{aligned}
q_{\mathrm{wide}}&=6\cdot5=30,\\
p&=30/64=0.46875.
\end{aligned}
$$

To return to the original scale, divide the wide code by eight and round to the nearest integer. The signed error is the reconstructed product minus the exact product.
$$
\begin{aligned}
q_{\mathrm{out}}&=\operatorname{round}(30/8)=4,\\
p_{\mathrm{out}}&=4/8=0.5,\\
p_{\mathrm{out}}-p&=0.5-0.46875=+0.03125.
\end{aligned}
$$

One LSB here is $1/8$, so the error is a quarter of a step. The wide product, rounding rule and overflow policy are all part of the multiplication. Dither cannot recover bits lost to overload.

Use guard bits in accumulators. A sum of $K$ aligned values can require approximately $\lceil\log_2K\rceil$ extra bits in the worst case. Random noise may not achieve the worst-case sum, but a production system should not rely on statistical cancellation when an adversarial or full-scale input is possible.

Saturation is usually safer than wraparound for signal amplitudes because it limits the error to a bounded excursion. It is nonlinear: once saturation occurs, superposition and spectral predictions no longer apply. Count and report saturation events rather than silently clipping.

Make the bit format explicit rather than relying on ambiguous Q names. Suppose samples and FIR coefficients are signed 16-bit integers representing their values divided by $2^{15}$, so their real range is $[-1,1-2^{-15}]$. The product uses a $2^{-30}$ scale. Sum integer products in a wide accumulator, round once, shift right by 15, and saturate to the output's signed 16-bit range. Rounding each product before adding introduces a different error process and can lose many small contributions. A 64-bit accumulator is convenient for a software reference; a hardware implementation may use fewer bits after establishing a worst-case bound.

For a length-$K$ FIR with coefficient-rounding errors $|\Delta h[k]|\le2^{-16}$ and input bound $A$, the output perturbation obeys $|\Delta y[n]|\le AK2^{-16}$ before final rounding. In frequency, $|\Delta H(e^{j\omega})|\le K2^{-16}$. With 181 taps, the loose bound is about 0.00276, much larger than the $10^{-4}$ maximum magnitude allowed by an 80 dB stopband. This does not prove that rounded coefficients fail; it proves that a generic coefficient-error bound cannot certify this requirement. Measure the quantised response. A wider coefficient format can be necessary even when 16-bit input samples meet the sensor's amplitude-noise budget.

Small quantised feedback examples show why a pole-radius check is insufficient. Take a zero-input recurrence $q[n]=\operatorname{round}(0.9q[n-1])$ on integer state codes with rounding to nearest. Starting at code one gives $\operatorname{round}(0.9)=1$ forever. The real-valued recurrence would decay towards zero, but the quantised version has a limit cycle at one LSB. Starting at code ten gives $10,9,8,7,6,5,4,4,\ldots$ under the usual ties-to-even rule, trapping at four. Truncating towards zero would remove these particular cycles while introducing a different bias. Dead bands, dither, and greater state precision change the behaviour; each is a design choice, not a repair to the pole plot.

In a high-Q biquad, coefficient errors and arithmetic errors act in different places. Rounded coefficients change the intended dynamics; rounded feedback updates continually inject state error that the resonance can amplify. Test both effects separately by using rounded coefficients with high-precision arithmetic, then using the full bit-accurate arithmetic. Include DC, alternating full-scale samples, impulses, near-resonance tones, and zero input after an overload. Section ordering and scaling should bound internal states without sacrificing the final noise floor. Checking only that the final output fits a word misses an overflowing intermediate section.

### Quantisation of Filter Coefficients

Suppose a second-order denominator is
$$
1+a_1z^{-1}+a_2z^{-2}.
$$

Its pole locations are roots of $z^2+a_1z+a_2=0$. Quantising $a_1$ and $a_2$ perturbs those roots. For poles near the unit circle, a one-LSB coefficient change can move the resonance frequency or radius enough to alter bandwidth and decay time. Quantise first, then measure the actual response.

A coefficient set that looks well behaved in floating-point Python may be unusable on a 16-bit device. Export the quantised coefficients, run the same impulse and swept-sine tests through a bit-accurate model, and compare the pole-zero plot and internal-state ranges. The bit-accurate model is part of the design, not merely a test after deployment.

### SIMD, Vectorisation, and Memory Layout

DSP is dominated by regular arithmetic and often benefits from single-instruction, multiple-data (SIMD) operations. The algorithm's mathematical complexity is only one part of performance. Contiguous memory, aligned loads, predictable branches, fused multiply-add, and avoiding unnecessary copies can matter more than a small algebraic simplification.

Array libraries vectorise across samples, channels, or filter sections differently. Check axis conventions before comparing performance. A vectorised operation over a two-dimensional array may allocate a temporary larger than the signal itself. On an embedded target, a hand-written circular-buffer kernel may be appropriate; on a workstation, a library implementation may use a more efficient blocked algorithm.

### Block Processing and Partitioned Convolution

Long FIR filters are often implemented with overlap-save. Let the FFT size be $N$, the filter length be $M$, and the useful input block length be $L=N-M+1$. Prepend the last $M-1$ input samples to each block, transform, multiply by the filter transform, inverse-transform, and discard the first $M-1$ output samples. The discarded samples are the circular-wrap portion; the remaining $L$ samples agree with linear convolution.

Partitioned convolution splits a long impulse response into shorter partitions. Early partitions can use short FFTs to keep latency low, while later partitions use longer FFTs for efficiency. This is common for room impulse responses and long equalisation filters. The partition schedule is an engineering compromise among CPU load, memory, and latency.

### Numerical Summation

An FIR output is a dot product. Adding many values with different magnitudes can lose small contributions in floating point. Pairwise summation or compensated summation improves accuracy when the dynamic range is large. In a typical audio filter, ordinary double precision is sufficient; in a long accumulation, high-order quadrature, or calibrated instrumentation path, the summation error may be comparable to the signal being measured.

Do not use a numerically elaborate summation method without measuring its cost and effect. Do use a known difficult test—alternating large and small terms, long white-noise records, and a reference computed at higher precision—when the error budget makes it relevant.

## Sampling-Rate Conversion and Filter Banks

Changing the sample rate is itself a filtering problem. This chapter derives decimation, interpolation, rational conversion, polyphase efficiency, and the role of alias cancellation in filter banks.

### Decimation and Interpolation

Decimation by $M$ means low-pass filtering followed by retaining every $M$th sample:
$$
y[n]=v[nM],\qquad v=x*h.
$$

To retain the entire output baseband, the filter must sufficiently suppress frequencies that fold into it before samples are discarded. If only a narrower band is needed, a guard band can absorb some aliases, subject to headroom and later removal.

**Concrete example.** For 48 kHz to 16 kHz conversion, $M=3$ and the output Nyquist frequency is 8 kHz. A 10 kHz input tone becomes a 6 kHz output tone if it is not removed first: after retaining samples $n=3m$, its phase is $2\pi\left(\frac{10{,}000}{16{,}000}\right)m$, which is equivalent to a 6 kHz cosine. Full-band output requires attenuation of 10 kHz before decimation. If a linear path retains only 0--3 kHz, the 6 kHz alias can instead occupy a guard band with sufficient headroom, provided that band is removed before mixing or another unprotected rate change. By contrast, 14 kHz folds directly to 2 kHz and must be attenuated before decimation because it contaminates the retained band.

Interpolation by $L$ means inserting $L-1$ zeros between samples, then low-pass filtering to remove the images created by the zero insertion. If $u[n]$ is the zero-stuffed sequence, the interpolation filter often has gain $L$ in the passband so the original sample amplitudes are preserved:
$$
y[n]=(h*u)[n],\qquad H(e^{j0})=L.
$$

For example, inserting two zeros after each unit sample gives a repeating sequence $[1,0,0]$ with mean $1/3$. A filter with DC gain three restores unit mean. Whether a library applies this gain internally must be checked; a factor-of-$L$ error can look like a harmless level change until it enters a calibrated or feedback system.

### Rational Conversion

To convert by $\frac{L}{M}$, upsample by $L$, filter, and decimate by $M$. The intermediate rate is $L f_s$, which can be much higher than either endpoint. Polyphase decomposition avoids calculating the zero-valued upsampled samples and avoids retaining samples that will be thrown away.

Split a prototype FIR into $L$ phases:
$$
h[r+Lp],\qquad r=0,\ldots,L-1.
$$

Here “polyphase” means “organised by the residue, or phase, of an index modulo $L$”. The zero-stuffed signal has nonzero samples only at intermediate-rate indices divisible by $L$. For an intermediate output index $q$, write $q=r\pmod L$. In the convolution
$$
v[q]=\sum_p h[p]u[q-p],
$$

only coefficients with $p=r+Lk$ can meet a nonzero sample of $u$. Therefore
$$
v[q]=\sum_k h[r+Lk]x\left[\frac{q-r}{L}-k\right].
$$

The filter bank stores the $L$ subsequences $h[0],h[L],h[2L],\ldots$, $h[1],h[L+1],\ldots$, and so on. Each output chooses one subsequence from the phase index $r$ and applies it to the original-rate samples. The implementation computes only the phase needed for each output sample. This is not an approximation; it is a reordering of the same convolution sum, with the usual reversal and delay conventions made explicit by the library or implementation.

**Timing example.** Convert a 3 kHz stream to 2 kHz, so $\frac{L}{M}=\frac{2}{3}$. The conceptual intermediate rate is 6 kHz. Input samples occur at $0,0.333,0.667,1.000,1.333,\ldots$ ms. Output samples must occur at $0,0.500,1.000,1.500,2.000,\ldots$ ms. They cannot be obtained by taking every third input sample: that would produce a 1 kHz stream and would use the wrong clock. Instead, after upsampling, filtering, and downsampling, output $m$ reads intermediate index
$$
\begin{aligned}
q&=mM=3m,\\
r&=q\bmod L=(3m)\bmod2.
\end{aligned}
$$

The first phase sequence is therefore $0,1,0,1,\ldots$ for output samples $m=0,1,2,3,\ldots$. Output $m=0$ uses the phase-0 coefficient subsequence at intermediate time $q=0$; output $m=1$ uses phase 1 at $q=3$, three intermediate samples later, or $0.5$ ms; output $m=2$ returns to phase 0 at $q=6$, or $1.0$ ms. The alternating phase is the fractional-delay pattern required to place a 2 kHz output grid between 3 kHz input samples. A different $M$, or a nontrivial greatest-common-divisor reduction, produces a different repeating phase schedule.

For a toy four-tap prototype $h=[1,2,3,4]$ and $L=2$, the stored branches are phase 0, $[h[0],h[2]]=[1,3]$, and phase 1, $[h[1],h[3]]=[2,4]$. Ignoring startup padding and the overall gain, the formula above gives $v[0]=1x[0]+3x[-1]$ at output $m=0$, while $v[3]=2x[1]+4x[0]$ at output $m=1$. The second output uses a different combination because the desired output time falls on the other fractional phase of the upsampled grid. A production prototype would be designed as a low-pass filter, and its coefficients would normally be reversed in the multiply loop; the point of the toy numbers is only to make “phase” an operation on coefficient indices rather than a label on a plot.

This timing view also explains why a resampler needs a low-pass prototype even when its code appears to be “just selecting phases”. Zero insertion creates images, and the downsampling operation would alias intermediate frequencies unless the prototype removes them. The phase branches do not each represent independent frequency bands; they are pieces of one low-pass convolution evaluated at the output instants. At the beginning and end of a finite record, the filter has incomplete support. A library must choose zero padding, reflected extension, or another boundary convention, so the first and last output samples can differ between implementations even when the interior is identical.

For 48 kHz to 44.1 kHz, use $\frac{L}{M}=\frac{147}{160}$. A direct implementation at the 7.056 MHz intermediate rate is wasteful; polyphase conversion performs roughly the necessary work at the input/output rates. In practice, a library such as `scipy.signal.resample_poly` designs or accepts an FIR window and applies the polyphase structure.

Both examples use whole-number rates in hertz and a one-second input. Output times start at zero and run up to, but exclude, the end of the record. Change only `fs_out` to 32,000 Hz to get 32,000 samples instead of 44,100. The Python ratio then reduces to $2/3$, and R places output samples 1.5 input sample intervals apart. The R reference filters before linear interpolation. Its short filter and endpoint extension differ from Python's polyphase filter and padding. Compare the grids separately from the signal values.

::: {.code-group}

**Python:**

```python
from math import gcd

import numpy as np
from scipy import signal

fs_in = 48_000
fs_out = 44_100
x = np.zeros(fs_in)  # one second

common = gcd(fs_in, fs_out)
up = fs_out // common
down = fs_in // common
y = signal.resample_poly(x, up, down, window=("kaiser", 8.6))

# Count output instants in the half-open record, rounding up if necessary.
expected = (len(x) * up + down - 1) // down
print("Ratio, output rate (Hz) and samples:", up / down, fs_out, len(y))
assert len(y) == expected
```

**R:**

```r
fs_in <- 48000
fs_out <- 44100
x <- numeric(fs_in)  # one second

# A short reference low-pass at the lower Nyquist frequency.
numtaps <- 161
n <- 0:(numtaps - 1)
m <- n - (numtaps - 1) / 2
sinc <- function(z) ifelse(abs(z) < 1e-14, 1, sin(pi * z) / (pi * z))
cutoff <- min(fs_in, fs_out) / 2
h <- 2 * cutoff / fs_in * sinc(2 * cutoff / fs_in * m) *
  (0.5 - 0.5 * cos(2 * pi * n / (numtaps - 1)))
h <- h / sum(h)
x_filtered <- as.numeric(filter(x, h, sides = 2))

# Express the output grid in input sample intervals.
expected <- ceiling(length(x) * fs_out / fs_in)
t_in <- seq_along(x) - 1
t_out <- (seq_len(expected) - 1) * fs_in / fs_out
valid <- !is.na(x_filtered)
y <- approx(t_in[valid], x_filtered[valid], xout = t_out, rule = 2)$y
cat("Output rate (Hz) and samples:", fs_out, length(y), "\n")
stopifnot(length(y) == expected, tail(t_out, 1) < length(x))
```

:::

The conversion filter's passband and stopband must be specified relative to the lower of the two relevant Nyquist limits. Inspect the response and a swept-sine or multitone test; do not infer quality from the output length alone.

### Multistage Conversion

Factor a large conversion into stages when intermediate filters become cheaper or easier to design. Half-band filters are useful for powers-of-two conversion because, aside from the centre coefficient, approximately half their coefficients can be zero. Cascaded integrator-comb (CIC) filters are multiplier-free and attractive in hardware, but their passband droop and compensation filter must be included in the design.

A CIC decimator is a cascade of running sums (integrators) followed, after the rate change, by cascaded differences (combs). The combs subtract a delayed version of a signal, so the structure uses additions, subtractions, delays, and no general multipliers. Its frequency response is a power of a sinc-like function: it has nulls that help reject images, but its passband slopes downward. A later finite impulse response compensation filter can flatten that droop. CIC is therefore a hardware-efficient implementation choice, not a free replacement for specifying passband error and stopband attenuation.

The right factorisation depends on the cost model: multiply cost, memory, clock domains, allowable latency, and whether the signal is real or complex. “One giant resampler” and “many small stages” are not universal answers.

For a CIC decimator with rate reduction $R_{\mathrm{dec}}$, $N_c$ integrator/comb pairs, and differential delay $M_c$ measured at the output rate, the equivalent input-rate FIR response is
$$
\begin{aligned}
H_{\mathrm{CIC}}(z)&=\left(\frac{1-z^{-R_{\mathrm{dec}}M_c}}{1-z^{-1}}\right)^{N_c},\\
H_{\mathrm{CIC}}(1)&=(R_{\mathrm{dec}}M_c)^{N_c}.
\end{aligned}
$$

The apparent pole at one cancels in the equivalent FIR. The internal integrators nevertheless accumulate indefinitely for a DC input. In a properly designed fixed-width CIC, integrators and combs use consistent modular arithmetic so wraparound cancels at the final differences; saturating an integrator breaks that cancellation. This is a specific exception to the general preference for saturation in signal arithmetic. Word widths and any stage truncation need an explicit error and overflow analysis. The [MathWorks CIC description](https://www.mathworks.com/help/dsp/ref/cicdecimation.html) gives the equivalent FIR form and implementation parameters.

Take 64 kHz to 8 kHz conversion with $R_{\mathrm{dec}}=8$, $M_c=1$, and $N_c=3$. The DC gain is $8^3=512$, requiring nine extra bits relative to the input for the unnormalised result. After dividing by 512, the magnitude at input frequency $f$ is
$$
\left|\frac{\sin\left(\pi\frac{fR_{\mathrm{dec}}}{f_s}\right)}{R_{\mathrm{dec}}\sin\left(\pi\frac{f}{f_s}\right)}\right|^3.
$$

It is about $-0.663$ dB at 1 kHz and $-6.24$ dB at 3 kHz. A compensation filter intended to retain 3 kHz therefore needs substantial gain near its band edge, increasing the passed noise and headroom requirements. The equivalent FIR length is $3(8-1)+1=22$ samples, with input-rate group delay 10.5 samples, or 164.1 microseconds. The selected decimation phase determines which output timestamps sit on that delayed response.

There is an exact null at 8 kHz, but an unwanted 7 kHz tone receives only about 50.9 dB attenuation and aliases to 1 kHz at the output. A post-decimation compensation filter cannot remove it while retaining genuine 1 kHz content. If the specification requires 80 dB rejection there, this CIC alone fails. Place additional rejection before the offending rate reduction, adjust the multistage factorisation, or select a different filter. Nulls at multiples of the output rate do not certify the whole alias band.

A first-order $R_{\mathrm{dec}}=2$ example makes the arithmetic tangible. With zero prehistory, the equivalent filter is $h=[1,1]$. Input $[1,2,3,4]$ gives filtered samples $[1,3,5,7,4]$ including the flushed tail. Keeping odd indices gives $[3,7]$, or $[1.5,3.5]$ after dividing by two. Implementing an integrator gives $[1,3,6,10]$; retaining its odd samples gives $[3,10]$; a low-rate comb difference gives $[3,7]$. The arithmetic matches the FIR, but keeping even indices instead produces a different startup phase. Document both the gain and the retained index residue.

### Filter Banks

An analysis filter bank splits a signal into subbands; a synthesis bank recombines them. A critically sampled bank discards samples inside each subband, so alias cancellation and phase alignment must be designed into the analysis/synthesis pair. Perfect reconstruction means the cascade reproduces a delayed and scaled version of the input, not necessarily the input at zero delay.

This is the structural idea behind subband coding, wavelet filter banks, quadrature mirror filters, and many audio codecs. The deep lesson is that aliasing introduced inside a subband can cancel at the synthesis output if the bank's algebra is designed for it; this does not make uncontrolled acquisition aliasing recoverable.

A two-channel Haar bank is small enough to check completely. Group the input into adjacent pairs and compute
$$
\begin{aligned}
a[k]&=\frac{x[2k]+x[2k+1]}{\sqrt2},\\
d[k]&=\frac{x[2k]-x[2k+1]}{\sqrt2}.
\end{aligned}
$$

The average-like channel and difference-like channel each have half the original sample rate. Their total number of coefficients equals the input length, so the bank is critically sampled. Synthesis is
$$
\begin{aligned}
\hat x[2k]&=\frac{a[k]+d[k]}{\sqrt2},\\
\hat x[2k+1]&=\frac{a[k]-d[k]}{\sqrt2}.
\end{aligned}
$$

For $x=[2,4,6,8]$, the analysis coefficients are $a=[3\sqrt2,7\sqrt2]$ and $d=[-\sqrt2,-\sqrt2]$; substitution returns exactly $[2,4,6,8]$. Energy is also preserved: input squared energy is $120$, while the subbands contribute $18+98+2+2=120$. The per-pair matrix has orthonormal rows, so this works for every pair, not only these four numbers.

The pair notation uses the odd sample before reporting the even sample's reconstruction. A causal stream waits until both samples arrive, then emits the reconstructed pair with a common one-sample presentation delay. More conventional convolution/downsampling notation can shift or reverse the detail coefficients; the analysis and synthesis conventions must agree. If a callback ends after an unpaired even sample, retain it for the next callback. Padding an odd-length final record requires a documented extension and trim rule.

Dropping $d[k]$ reconstructs each pair as its average: $[3,3,7,7]$ in this example. That modified bank is no longer perfect reconstruction. Applying different gains to the two channels also generally prevents cancellation of the aliases introduced by their individual downsampling. The bank's complete cascade can be LTI up to delay while an individual critically sampled branch is not; shifting the input by one sample changes pair membership. Preserve both branches and their relative timing when verifying reconstruction, and test a one-sample shift to expose a phase mistake.

## Random Signals and Spectral Measurement

For noisy or nonstationary data, a spectrum is an estimate, not a direct property read from an array. Start with the stochastic model, then define the PSD, window calibration, averaging, and uncertainty.

### Processes and Realisations

Imagine repeating the same measurement many times with fresh noise. At each index $n$, the possible outcomes and their probabilities define a random variable $X[n]$. The collection across time is a **random process**. One measured record $x[n]$ is one realisation.

Expectation $\mathbb E$ averages over repetitions according to their probabilities. For example, noise taking values $-1$ and $+1$ with equal probability has mean zero and mean square one. The variance is the mean squared distance from the mean. Its square root, the standard deviation, equals the RMS level for zero-mean noise. Averages over time in one record estimate these ensemble quantities only if the process explores its possible values in a representative way.

The ensemble mean at time $n$ is $\mathbb{E}[X[n]]$. The autocorrelation compares two instants in each repetition and then averages the products,
$$
R_{xx}[n_1,n_2]=\mathbb{E}[X^*[n_1]X[n_2]].
$$

A process is wide-sense stationary (WSS) if it has finite second moments, a constant mean, and autocorrelation depending only on the lag $\ell=n_2-n_1$. With the same first-argument conjugation as before,
$$
R_{xx}[\ell]=\mathbb{E}[X^*[n]X[n+\ell]].
$$

Stationarity is a model assumption, not a property granted by applying an FFT. A machine vibration signal during a speed ramp is not WSS over the whole record, even if a short segment is approximately stationary.

Whiteness means zero correlation at nonzero lag, or a flat power spectrum under the chosen model. Gaussianity means the finite-dimensional distributions are Gaussian. White noise need not be Gaussian; Gaussian noise need not be white. Uncorrelated random variables need not be independent unless additional distributional conditions apply.

### Power Spectral Density

For a WSS process with absolutely summable autocorrelation, the power spectral density (PSD) is the Fourier transform of the autocorrelation:
$$
S_{xx}(e^{j\omega})
=\sum_{\ell=-\infty}^{\infty}R_{xx}[\ell]e^{-j\omega\ell}.
$$

The inverse relation and the zero-lag identity give
$$
R_{xx}[0]=\frac{1}{2\pi}\int_{-\pi}^{\pi}S_{xx}(e^{j\omega})\,d\omega.
$$

For a stable LTI filter operating in steady state, the output PSD is
$$
S_{yy}(e^{j\omega})=|H(e^{j\omega})|^2S_{xx}(e^{j\omega}).
$$

The square of the magnitude appears because power is a second-order quantity. If zero-mean white noise has variance $\sigma_x^2$, its discrete-time PSD is flat at $\sigma_x^2$ under the radians-per-sample convention. In hertz, the density depends on the sample-rate conversion and one-sided/two-sided convention.

**Concrete example.** Suppose a 10 kHz sampler observes white noise with variance $0.01$ in squared sensor units. The two-sided PSD in hertz is flat at $\frac{0.01}{10{,}000}=10^{-6}$ units$^2$/Hz from -5 kHz to 5 kHz. A one-sided representation doubles that to $2\times10^{-6}$ units$^2$/Hz over the positive frequencies, and integrating it from 0 to 5 kHz returns $0.01$. This is why a PSD value cannot be interpreted without its frequency convention and units.

Integration is the operational meaning of a density. If the same one-sided PSD is integrated only from 0 to 1 kHz, the estimated contribution is
$$
\int_0^{1000}2\times10^{-6}\,df=0.002
$$

in squared sensor units, corresponding to an RMS level of $\sqrt{0.002}\approx0.0447$ units. Integrating from 1 to 2 kHz gives the same amount for ideal white noise; a band with twice the width gives twice the expected power. A narrow peak has to be treated carefully: finite records spread it over the estimator's leakage lobe, so integrate a band wide enough to include the lobe or fit the tone rather than reading one density bin as the tone's total power.

### Noise Bandwidth

A filter's equivalent noise bandwidth (ENBW) is the bandwidth of an ideal rectangular filter that would pass the same white-noise power for the same reference gain. For a low-pass filter the reference is usually the DC gain; if the response peaks elsewhere, use that chosen peak consistently instead. Using DC as the reference gives
$$
\mathrm{ENBW}
=\frac{f_s\sum_n|h[n]|^2}{|\sum_n h[n]|^2}
$$

for a finite impulse response with nonzero DC gain, using a two-sided hertz bandwidth normalised to DC gain. For a real low-pass filter, the positive-frequency equivalent bandwidth is half this value. Spectral-window ENBW often uses the full two-sided value in units of FFT bins, so state which convention you are using. This explains why two filters with the same nominal cutoff can pass different amounts of white noise. A narrow-looking frequency response is not enough; integrate $|H|^2$.

### What a Spectrum Estimate Means

An FFT of a finite record is a set of complex coefficients. A spectrum estimate is a statistical or deterministic interpretation of those coefficients with units and normalisation. Decide whether the result is intended to represent peak amplitude, RMS amplitude, power per bin, PSD in units squared per hertz, or amplitude spectral density in units per square-root hertz.

For a windowed record $x_w[n]=w[n]x[n]$, first calculate its DFT. Divide the squared magnitude by the sampling frequency and the window energy to form a two-sided periodogram in squared input units per hertz.
$$
\begin{aligned}
X_w[k]&=\sum_{n=0}^{N-1}x_w[n]e^{-j2\pi kn/N},\\
\hat S_{xx}(f_k)&=\frac{|X_w[k]|^2}{f_s\sum_{n=0}^{N-1}w^2[n]}.
\end{aligned}
$$

The exact endpoint and one-sided factors depend on whether the input is real and whether the frequency grid includes Nyquist. The denominator is not optional: changing the window changes the noise power unless its mean-square energy is included.

For this DFT-based density, the exact discrete power check is a **bin sum**. With an FFT length $N_{\mathrm{FFT}}$, multiply the sum of the density bins by $\Delta f=\frac{f_s}{N_{\mathrm{FFT}}}$. After the negative-frequency bins have been folded into a one-sided representation, count DC and Nyquist once and the interior values as already doubled. Parseval then gives
$$
\Delta f\sum_k\hat S_{xx}(f_k)
=\frac{\sum_n w^2[n]|x[n]|^2}{\sum_nw^2[n]}.
$$

Use the detrended samples on the right if detrending preceded windowing. For a rectangular window without detrending, this equals the record's mean-square value; subtracting the record mean first makes it equal the population-form sample variance. For Welch, it equals the average of the segmentwise window-weighted, detrended mean squares, which need not equal the variance of the entire original record. This distinction explains small mismatches without requiring an arbitrary tolerance to hide a calibration error. [SciPy's periodogram reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.periodogram.html) documents the density and sidedness conventions.

Trapezoidal integration describes a different interpolation convention: it treats PSD values as point samples of a continuous curve and gives the endpoints half weight. Applied to a one-sided DFT periodogram, it therefore undercounts DC and Nyquist relative to the exact bin sum. For $x[n]=1$ with a rectangular window, no padding and no detrending, all mean-square power is at DC; the bin sum gives one and the trapezoid gives one half. For even record length an alternating sequence $x[n]=(-1)^n$ produces the same discrepancy at Nyquist. For a smooth density with negligible endpoint power, trapezoidal integration can be a sensible continuous approximation, but it is not the exact discrete Parseval check. Use bin sums in the numerical examples here. For a partial band, specify whether you select whole bin centres or apportion fractional bin widths at the band edges.

### Periodogram Bias and Variance

Windowing makes the periodogram's expected value a smoothed version of the true PSD: narrow features are broadened by the window's spectral energy. The ordinary periodogram remains noisy as record length increases; it is not a consistent pointwise estimator under common conditions because its variance does not vanish in the desired way.

The variance can be reduced by averaging estimates from shorter, often overlapping segments. The cost is frequency resolution and a loss of independent degrees of freedom when segments overlap. The correct segment length is tied to the stationarity interval and the feature width you need to resolve.

### Welch's Method

Welch's method divides a record into windowed segments, computes a modified periodogram for each, and averages them. Averaging reduces the random fluctuations of the estimate and makes broad noise-floor comparisons much more stable. A 50% overlap is common for Hann windows because it recovers much of the data while maintaining useful averaging, but it is not a theorem that 50% is always optimal.

Use a 20-second record with a tone at 813 Hz and noise with standard deviation 0.1. The R helper makes the segment loop and density normalisation explicit. It assumes complete segments of even length at least four, positive hop and a real input. For odd lengths the last positive bin would also need doubling, as in the earlier FFT calibration.

::: {.code-group}

**Python:**

```python
import numpy as np
from scipy import signal

fs = 10_000.0
rng = np.random.default_rng(42)
t = np.arange(0.0, 20.0, 1.0 / fs)
x = 0.4 * np.sin(2 * np.pi * 813.0 * t) + 0.1 * rng.normal(size=t.size)

f, psd = signal.welch(
    x,
    fs=fs,
    window="hann",
    nperseg=16_384,
    noverlap=8_192,
    detrend="constant",
    scaling="density",
)

tone_band = (f > 800) & (f < 830)
noise_band = (f > 2_000) & (f < 3_000)
print("peak tone frequency:", f[tone_band][np.argmax(psd[tone_band])])
print("noise power in selected bins:", psd[noise_band].sum() * (f[1] - f[0]))
```

**R:**

```r
fs <- 10000.0
set.seed(42)
t <- seq(0.0, 20.0 - 1.0 / fs, by = 1.0 / fs)
x <- 0.4 * sin(2 * pi * 813.0 * t) + 0.1 * rnorm(length(t))

welch_psd <- function(x, fs, nperseg, noverlap) {
  hop <- nperseg - noverlap
  starts <- seq(1, length(x) - nperseg + 1, by = hop)
  window <- 0.5 * (1 - cos(2 * pi * (0:(nperseg - 1)) / nperseg))
  spectra <- lapply(starts, function(start) {
    segment <- x[start:(start + nperseg - 1)]
    segment <- segment - mean(segment)
    X <- fft(segment * window)[1:(nperseg / 2 + 1)]
    density <- Mod(X)^2 / (fs * sum(window^2))
    density[2:(length(density) - 1)] <-
      2 * density[2:(length(density) - 1)]
    density
  })
  list(
    f = (0:(nperseg / 2)) * fs / nperseg,
    psd = Reduce("+", spectra) / length(spectra)
  )
}

estimate <- welch_psd(x, fs, nperseg = 16384, noverlap = 8192)
f <- estimate$f
psd <- estimate$psd
tone_band <- f > 800 & f < 830
noise_band <- f > 2000 & f < 3000
cat("peak tone frequency:", f[tone_band][which.max(psd[tone_band])], "\n")
cat("noise power in selected bins:",
    sum(psd[noise_band]) * (f[2] - f[1]), "\n")
```

:::

Expect the largest selected bin near 813 Hz. The noise variance is $0.1^2=0.01$ over the 5 kHz positive band, so the 1 kHz noise band should contain about $0.01/5=0.002$ squared input units. Random draws and the exact bins selected cause variation. The PSD array contains squared input units per hertz. The printed band power is the integral over the selected bins, in squared input units, subject to leakage and estimator bias. Summing raw PSD bins without multiplying by bin width mixes power-per-hertz with power-per-bin.

Welch's trade-off is numerical at a fixed sample rate. With $f_s=10$ kHz and a 20-second record, $n_{\mathrm{perseg}}=16{,}384$ gives a nominal grid spacing of $\frac{10{,}000}{16{,}384}\approx0.61$ Hz and 23 50%-overlapped segments. Choosing $n_{\mathrm{perseg}}=4{,}096$ gives about 2.44 Hz spacing and 96 segments. Shorter segments provide more averaging and a steadier noise floor, but their wider window lobe makes close tones harder to separate. They can better approximate local stationarity during gradual change, while a transient shorter than either segment can still contaminate an average. Overlapped segments are not fully independent, so four times as many segments does not imply four times the independent information. Pick segment length from the narrowest feature and stationarity interval, then use overlap to spend the remaining record on variance reduction.

### Multitaper and Parametric Alternatives

Multitaper estimates use several orthogonal tapers—sample-weighting windows designed so their energy is concentrated in a chosen frequency band—often discrete prolate spheroidal sequences, to average spectra while controlling leakage. “Orthogonal” means that the tapers have zero inner product over the record, so they provide distinct weighted views rather than copies of the same window. Multitaper methods are useful when you need a better bias-variance trade-off than one window provides, especially for short records. The method introduces a time-bandwidth parameter and a choice of how to combine the tapered estimates.

Parametric autoregressive (AR) methods fit a model whose poles define a smooth spectrum. They can resolve close narrowband features with short records when the model is appropriate, but can invent peaks when the order or model family is wrong. A smooth-looking parametric spectrum is not automatically more truthful than a noisy nonparametric one.

Quantify multitaper's choice using record duration $T$ and half-bandwidth $W$ in hertz. The time-bandwidth product is $TW$, commonly called `NW` in a discrete prolate spheroidal sequence (DPSS) API. Roughly $K=2TW-1$ well-concentrated tapers can be used. A two-second record with $TW=3$ gives $W=1.5$ Hz and about five tapers. The FFT grid is still 0.5 Hz, but the estimate smooths across a bandwidth of order $2W=3$ Hz. Two lines one hertz apart are not guaranteed to appear separately because the evaluated grid is finer than the smoothing bandwidth. Raising $TW$ to five gives about nine tapers and a smoothing width near 5 Hz.

At an interior frequency of a locally smooth Gaussian spectrum, equally weighted, approximately independent tapered periodograms give about $\nu=2K$ degrees of freedom and relative standard deviation $\sqrt{\frac{2}{\nu}}=\frac{1}{\sqrt K}$. Five tapers give about 45%; nine give about 33%. These are per-frequency fluctuations, not an uncertainty for every integrated band. Leakage, line components, taper concentration, adaptive weights, and dependence can alter them. For unequal normalised weights $a_k$, the effective number is approximately $K_{\mathrm{eff}}=\frac{1}{\sum_ka_k^2}$ under the independent-estimate model. Adding poorly concentrated tapers merely to increase $K$ can import strong out-of-band power and worsen bias.

Normalise each tapered density by its own squared-energy sum, not its coherent gain: higher-order DPSS tapers can have a mean near zero. Average auto- and cross-spectral estimates using compatible weights if you later calculate coherence. The [SciPy DPSS reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.windows.dpss.html) specifies the half-bandwidth parameter and provides concentration ratios so you can inspect which tapers remain well localised.

### Coherence and Cross-Spectra

The cross-power spectral density $S_{xy}(f)$ captures frequency-dependent correlation between two signals. Use the same convention as for the time-domain score, averaging products $X^*Y$ with compatible scaling and weights. For nonzero auto-spectra the magnitude-squared coherence is
$$
C_{xy}(f)=\frac{|S_{xy}(f)|^2}{S_{xx}(f)S_{yy}(f)},
\qquad 0\le C_{xy}(f)\le1,
$$

under valid PSD estimates. High coherence says that a linear relationship is stable across the averaged segments; it does not establish causation. Low coherence can mean nonlinear coupling, nonstationarity, independent noise, or inadequate signal-to-noise ratio.

A single Fourier pair gives $|X^*Y|^2/(|X|^2|Y|^2)=1$ wherever both coefficients are nonzero, even for unrelated noise records. What size of estimate would be surprising after averaging?

**Calibrating a threshold.** Start with a null hypothesis, a model for what we would see if there were no relationship. Here the two noise channels are independent. At one interior frequency take $K>1$ independent, equally weighted pairs of Fourier coefficients from the same model. Each coefficient is zero-mean **proper complex Gaussian**. In this scalar case its real and imaginary parts are independent normal variables of equal variance. There is no preferred phase.

Call the measured magnitude-squared coherence $\hat C$. Its upper tail at $c$ is the chance that noise alone gives a reading at least that large. Under these assumptions the [null distribution of squared coherence](https://spectral-connectivity.readthedocs.io/en/latest/_autosummary/spectral_connectivity.statistics.coherence_significance_pvalue.html) is a beta distribution with parameters $1,K-1$. We only need its tail and the threshold $c_\alpha$ obtained by setting that tail equal to the allowed false-alarm probability $\alpha$.
$$
\begin{aligned}
P(\hat C\ge c)&=(1-c)^{K-1},\\
c_\alpha&=1-\alpha^{1/(K-1)}.
\end{aligned}
$$

For a 5% test at a single frequency, compare a reading of 0.3 with the threshold. Equivalently, compare its tail probability $0.7^{K-1}$ with 0.05.

::: {.compact-table}
| Pairs | Threshold | Tail at 0.3 |
|---:|---:|---:|
| 5 | 0.527 | 0.2401 |
| 20 | 0.146 | 0.00114 |
:::

The same reading clears the threshold only with twenty independent pairs. With more independent information, chance alignment of the phases is less likely to persist. The tail describes the behaviour of the estimate under the null. It gives no probability that the null itself is true. Overlapping records and unequal weights can reduce the effective count. Searching multiple bins also increases the chance of at least one false alarm.

There is also a physical attenuation interpretation. If $y=Hx+v$ and $v$ is independent of a noise-free measured $x$, then $C_{xy}=\frac{|H|^2S_{xx}}{|H|^2S_{xx}+S_{vv}}$. Output signal-to-noise ratios of one and nine give coherence 0.5 and 0.9 respectively. Noise in the measured input lowers coherence too and biases a simple transfer estimate. A common drive can make two sensors highly coherent without either causing the other. Inspect cross-spectral phase, timing, excitation, and sensor noise before assigning a physical explanation.

## Estimation, Detection, and Inverse Problems

Filtering can transform a signal, but it can also estimate an unknown quantity, detect a template, identify a system, or undo a measurement response. Those are objective- and noise-model-dependent problems.

### Wiener Filtering

Suppose $d[n]$ is a desired signal and $x[n]$ is an observed input. Stack the current and previous $M$ inputs into a column and weight them with a column of coefficients. The resulting estimate is
$$
\begin{aligned}
\mathbf{u}[n]&=[x[n],x[n-1],\ldots,x[n-M]]^{\top},\\
\hat d[n]&=\mathbf{w}^{\mathrm H}\mathbf{u}[n]=\sum_{k=0}^{M}w_k^*x[n-k].
\end{aligned}
$$

This estimate minimises $\mathbb{E}|d[n]-\hat d[n]|^2$ when the residual is orthogonal to every input tap. Otherwise adding some of that tap to the estimate could reduce the error. Substitute the estimate into $\mathbb{E}[\mathbf{u}(d-\hat d)^*]=0$ to obtain the Wiener–Hopf equations
$$
\mathbf{R}_{uu}\mathbf{w}=\mathbf{p}_{ud},
$$

where $\mathbf{R}_{uu}=\mathbb{E}[\mathbf{u}\mathbf{u}^{\mathrm H}]$ and $\mathbf{p}_{ud}=\mathbb{E}[\mathbf{u}d^*]$. The matrix collects pairwise tap products. Its entry in row $i$, column $k$ averages $u_k^*u_i$. The vector on the right conjugates the desired response because we have conjugated the residual. For a nonsingular correlation matrix the solution is $\mathbf{w}=\mathbf{R}_{uu}^{-1}\mathbf{p}_{ud}$. In practice, estimate these quantities from finite data and solve the system without forming an inverse. Nearly dependent taps can make the solution sensitive to small errors in these estimates, calling for regularisation.

The conjugation is required by this coefficient convention. If $d=ju$ in a one-tap complex problem with $\mathbb{E}|u|^2=1$, then $p_{ud}=\mathbb{E}[u(ju)^*]=-j$, so $w=-j$ and $w^*u=ju$ recovers the desired signal. Using $wu$ would produce $-ju$ instead. A library FIR that stores the literal convolution coefficients needs $w^*$ here. You can instead formulate the estimator as an unconjugated coefficient sum, but then its normal equations must change consistently. The $w^{\mathrm H}u$ convention matches the least-mean-squares (LMS) equations below.

The Wiener filter is optimal only for the stated linear, mean-square objective and the assumed joint statistics. It is not universally optimal for perceptual quality, outlier robustness, or nonstationary signals.

### Matched Filtering

For a known deterministic pulse $s[n]$ in additive white Gaussian noise, the matched filter has impulse response proportional to $s^*[-n]$. Its output samples the correlation of the data with the expected pulse. The peak gives the candidate delay, and the peak-to-noise distribution determines a detection threshold.

In coloured noise, a plain correlation is not generally optimal. Whiten the noise first or use a filter whose frequency response weights the template by the inverse noise PSD. A strong periodic interferer can create multiple correlation peaks; a high peak is evidence only relative to the noise and template model.

**Score the preamble.** Let the expected three-sample preamble be $s=[1,-1,1]^{\top}$. At a candidate alignment we observe $y=[0.9,-1.2,1.1]^{\top}$. Compare the intended score with one that misses the sign reversal.
$$
\begin{aligned}
s^{\top}y&=0.9+1.2+1.1=3.2,\\
\text{All positive}\quad&0.9-1.2+1.1=0.8.
\end{aligned}
$$

Which scores would be unusual in a noise-only window?

**Standardise the score.** Suppose the noise samples are independent real Gaussian variables with mean zero and variance $\sigma^2$. Multiplying sample $i$ by $s_i$ multiplies its variance by $s_i^2$. These variances add, so the noise standard deviation of the correlation is $\sigma\|s\|_2$. Divide by that scale to obtain
$$
z=\frac{s^{\top}y}{\sigma\,\|s\|_2}.
$$

Under noise alone, this score has a standard normal distribution, with mean zero and standard deviation one. Write $\Phi(t)=P(Z\le t)$ for the fraction of such scores up to $t$. The upper tail is $1-\Phi(t)$. To allow probability $p$ above threshold, look up the quantile $\Phi^{-1}(1-p)$, the value with fraction $1-p$ below it.

**Choose the search size.** At a single alignment, a one-sided threshold of 3 gives $1-\Phi(3)\approx0.00135$. If we test 1,000 independent alignments, all must remain below threshold to avoid any false alarm. Taking the complement gives
$$
1-(1-0.00135)^{1000}\approx0.74.
$$

For a global false-alarm limit of 1%, allocate $p=0.01/1000=10^{-5}$ to each alignment. A normal table or inverse cumulative distribution function gives
$$
\Phi^{-1}(0.99999)\approx4.265.
$$

Round up to 4.27. Overlapping lags are dependent, so the independent-trial calculation need not predict their actual false-alarm rate. Use a separate noise record to estimate $\sigma$ and calibrate the score distribution, then reserve a held-out interval for a final check.

The expected matched-filter score also makes detection strength concrete. If $y=\alpha s+v$, then the normalised score has mean $\frac{\alpha\|s\|_2}{\sigma}$ under the signal hypothesis. Doubling the template energy increases this mean by $\sqrt{2}$, not by two, while doubling the amplitude doubles it. A threshold can therefore be translated into a required signal-to-noise ratio, but only after the template normalisation, noise colour, and number of searched hypotheses are explicit.

**Make the decision.** Take $\sigma=0.5$ for the three-sample preamble. Its norm is $\sqrt3$. Compare the observed score with both thresholds, keeping standardised and raw units separate.
$$
z_{\mathrm{obs}}=\frac{3.2}{0.5\sqrt3}\approx3.695.
$$

::: {.compact-table}
| Lags | Limit on $z$ | Raw limit |
|---:|---:|---:|
| 1 | 3 | 2.598 |
| 1,000 | 4.27 | 3.698 |
:::

The raw limits equal the standardised limits multiplied by $0.5\sqrt3$. The observed correlation of 3.2 passes only the first test.

**How often will we find a real pulse?** At the true alignment a unit-amplitude preamble shifts the mean to $\mu=\sqrt3/0.5\approx3.464$ without changing the variance. Subtract the mean to use the standard normal tail again.
$$
\begin{aligned}
P(z>4.27\mid\text{pulse})
  &=1-\Phi(4.27-\mu)\\
  &\approx1-\Phi(0.806)\approx0.21.
\end{aligned}
$$

The detector misses most such pulses at the true alignment. To detect 95% of them, the threshold must lie 1.645 standard deviations below the mean, since $\Phi(-1.645)\approx0.05$. The required mean and corresponding pulse amplitude are
$$
\begin{aligned}
\mu&\approx4.27+1.645=5.915,\\
\alpha&=\frac{\mu\sigma}{\|s\|_2}\approx\frac{5.915(0.5)}{\sqrt3}\approx1.71.
\end{aligned}
$$

You can control search false alarms without assuming independence. For $K$ tested hypotheses, the union bound gives $P(\text{any false alarm})\le Kp$ when each has null exceedance probability at most $p$. Setting $p=\frac{0.01}{1000}$ therefore guarantees an upper bound of 1% under the stated marginal distributions, even for overlapping lags. It can be conservative. Estimating an effective search count is useful for sensitivity, but a count fitted to the very record being tested is not an independent calibration. Search scope includes templates, frequency offsets, channels, and repeated observation intervals, not only lags. Searching 1,000 lags across ten templates means up to 10,000 opportunities.

A one-sided real score assumes known signal polarity. Unknown polarity calls for $|z|$ and a two-tail Gaussian threshold. Unknown complex phase calls for a magnitude statistic with a different null distribution. For zero-mean proper complex Gaussian noise with positive definite covariance $\mathbf{R}$ and zero pseudocovariance $\mathbb{E}[vv^{\top}]=0$, define
$$
T=\frac{|s^{\mathrm H}\mathbf{R}^{-1}y|^2}{s^{\mathrm H}\mathbf{R}^{-1}s}.
$$

Under noise alone, $T$ has mean-one exponential distribution when $\mathbf{R}$ includes the absolute noise scale. Its exceedance probability is $e^{-\eta}$, so a union-bound threshold for $K=1000$ and global probability 0.01 is $\eta=\ln(100{,}000)\approx11.513$. Applying the real threshold 4.27 directly to this squared complex score would give the wrong false-alarm rate. Estimating noise variance from a short record adds uncertainty; even the real normal-score model changes when the denominator is random.

**Whiten both inputs.** Whitening rescales and combines coordinates so that the transformed noise has identity covariance. For the Cholesky factorisation $\mathbf R=LL^{\mathrm H}$, solve $L\tilde y=y$ and $L\tilde s=s$. The transformed inner product is then
$$
\tilde s^{\mathrm H}\tilde y=s^{\mathrm H}\mathbf R^{-1}y.
$$

Whitening only the observation would miss one factor. For example, take $s=[1,1]^{\top}$ with unit signal amplitude and $\mathbf R=\operatorname{diag}(1,100)$. The second coordinate has ten times the noise standard deviation of the first. Divide the second entry of both vectors by ten, giving template $[1,0.1]^{\top}$. Compare the mean score divided by its noise standard deviation.
$$
\begin{aligned}
\text{Ordinary}\quad &\frac{2}{\sqrt{101}}\approx0.199,\\
\text{Whitened}\quad &\sqrt{1+0.1^2}\approx1.005.
\end{aligned}
$$

In the original coordinates the noisy entry now has weight $0.1^2=0.01$. Nearly singular estimated covariance requires regularisation and held-out noise checks. An artificially tiny estimated PSD can otherwise create enormous scores.

### Deconvolution

If an observation is $y=h*x+v$, where $v$ is noise, the frequency-domain inverse estimate
$$
\hat X(e^{j\omega})=\frac{Y(e^{j\omega})}{H(e^{j\omega})}
$$

amplifies the noise by $1/|H|$ and is undefined at zeros of $H$. Even a stable inverse can have excessive gain. A Wiener-style regularised inverse replaces the exact division with a denominator containing an estimate of the signal and noise spectra, for example
$$
\hat X(e^{j\omega})
=\frac{H^*(e^{j\omega})}
{|H(e^{j\omega})|^2+\lambda(\omega)}Y(e^{j\omega}).
$$

For uncorrelated signal and additive noise, the unconstrained Wiener choice is $\lambda=S_{vv}/S_{xx}$ where $S_{xx}>0$. At one frequency suppose $H=0.01$ and $\lambda=0.001$. The corresponding multipliers are
$$
\begin{aligned}
1/H&=100,\\
\frac{H^*}{|H|^2+\lambda}&=\frac{0.01}{0.0001+0.001}\approx9.09.
\end{aligned}
$$

Exact division would amplify the noise a hundredfold. The smaller gain also weakens the desired signal. The signal contribution is then only $9.09(0.01)\approx0.091$ of its true amplitude. The regulariser accepts bias to control variance. Inspect residuals and uncertainty before interpreting a sharper image or waveform.

### Least-Mean-Squares Adaptation

An adaptive FIR filter updates its weights as data arrive. With input vector $u[n]$, desired response $d[n]$, estimate $y[n]=w^{\mathrm H}[n]u[n]$, and error $e[n]=d[n]-y[n]$, the least-mean-squares (LMS) update is
$$
w[n+1]=w[n]+\mu e^*[n]u[n].
$$

The update is a stochastic approximation to the negative gradient of mean-square error. The step size $\mu$ controls convergence speed and misadjustment. A rough stability condition depends on the largest eigenvalue of the input correlation matrix; highly correlated inputs require a smaller step size than white inputs with the same variance.

For intuition, consider the scalar case with input power $P_x=\mathbb{E}|x[n]|^2$. Near the optimum, a plain LMS coefficient error is reduced by a factor roughly $1-\mu P_x$ per sample in the simplest white-input model; the exact factor and stability limit depend on the convention and the correlation matrix. Thus a step size that works when $x$ has RMS level $0.1$ can be far too large when the same signal is rescaled to RMS level $10$. A conservative rule is to keep $\mu\lambda_{\max}(\mathbf{R}_{uu})$ well below $2$, where $\lambda_{\max}$ is the largest eigenvalue of the input correlation matrix. Increasing a very small step initially speeds adaptation. Near the upper limit the mean error can oscillate and decay slowly, and the mean-square error can grow. Misadjustment measures excess steady-state mean-square error relative to the optimal value when that value is positive. A small $\mu$ converges quietly but may fail to track a system that changes during the record. Highly correlated regressors make the eigenvalues spread out: the direction with the largest eigenvalue limits stability while directions with small eigenvalues converge slowly.

Normalised LMS (NLMS) compensates for the instantaneous input energy:
$$
w[n+1]=w[n]+\frac{\mu}{\varepsilon+\|u[n]\|^2}e^*[n]u[n].
$$

Here $\varepsilon>0$ prevents division by zero and $\mu$ is dimensionless. For a one-tap filter with $x[n]=2$, $d[n]=3$, $w[0]=0$, and an $\varepsilon$ negligible compared with $\|u[n]\|^2=4$, choosing $\mu=0.5$ gives $e[0]=3$ and, ignoring that tiny $\varepsilon$ for the arithmetic,
$$
w[1]\approx0+0.5\frac{3\cdot2}{2^2}=0.75.
$$

Normalisation reduces sensitivity to input amplitude, but it does not provide an amplitude-independent bound on the coefficient update. Its norm is $\frac{\mu|e|\|u\|}{\varepsilon+\|u\|^2}$, whose multiplier can reach $\frac{\mu}{2\sqrt\varepsilon}$. If $\varepsilon$ is tiny and the reference is weak while the desired signal remains large, coefficients can jump substantially. Without the floor, that norm grows as $\frac{\mu|e|}{\|u\|}$. Freeze adaptation below a measured reference-energy threshold when such frames provide no useful information. Coloured inputs still create direction-dependent convergence, and values of $\mu$ near 2 are not automatically safe in finite precision or with modelling delay. Select the floor, update rate, and step size together, then measure convergence and residual error.

**Adaptive noise cancellation.** For this scalar example, take signals and coefficients to be real-valued, with both components zero-mean and measured in the same units. Let the desired signal be $d[n]=s[n]+v[n]$, where $s$ is the wanted component and $v$ is interference. Let a reference microphone measure $x[n]=v[n]$, with $s$ uncorrelated with $v$. A scalar adaptive filter produces $y[n]=w[n]x[n]$ and subtracts it from $d[n]$. Its mean-square cost is
$$
J(w)=\mathbb{E}|d-wx|^2
=\sigma_s^2+(1-w)^2\sigma_v^2,
$$

so $w=1$ minimises the cost for nonzero interference power. This relies on a reference free of the wanted signal. Correlation between the reference and the wanted signal can lead to unwanted cancellation.

**Mean coefficient.** Now allow the weight to change. Assume independent draws across time, with $s[n]$ and $v[n]$ independent of one another and of the current weight, which depends on earlier draws. Set $a_n=1-w[n]$. Substituting $e[n]=s[n]+a_nv[n]$ in the scalar update gives
$$
\begin{aligned}
a_{n+1}&=(1-\mu v[n]^2)a_n-\mu s[n]v[n],\\
\mathbb{E}[a_{n+1}]&=(1-\mu\sigma_v^2)\mathbb{E}[a_n].
\end{aligned}
$$

With $w[0]=0$, $\sigma_v^2=4$ and $\mu=0.1$ in reciprocal squared input units, the mean error contracts by $1-0.1(4)=0.6$ per sample. We obtain
$$
\begin{aligned}
\mathbb{E}[w[1]]&=1-0.6=0.4,\\
\mathbb{E}[w[2]]&=1-0.6^2=0.64.
\end{aligned}
$$

Freezing the weight at those two means would leave interference powers $4(0.6)^2=1.44$ and $4(0.36)^2=0.5184$ in squared input units. During adaptation the weight is random. Its variance adds $\sigma_v^2\operatorname{var}(w[n])$ to the frozen prediction on a fresh independent sample.

**Mean-square error in the coefficient.** Let $q_n=\mathbb{E}[a_n^2]$. Square the update before taking expectations. The cross term vanishes because $s[n]$ is independent and has zero mean. For Gaussian interference the fourth moment is $\mathbb{E}[v[n]^4]=3\sigma_v^4$. The new multiplier $c$ and the recursion are
$$
\begin{aligned}
c&=\mathbb{E}[(1-\mu v[n]^2)^2]\\
 &=1-2\mu\sigma_v^2+3\mu^2\sigma_v^4,\\
q_{n+1}&=c q_n+\mu^2\sigma_v^2\sigma_s^2.
\end{aligned}
$$

Start from $q_0=1$ and substitute the same values. The residual interference in the next sample is $a_1v[1]$, so its mean square is
$$
\begin{aligned}
c&=1-2(0.1)(4)+3(0.1)^2(16)=0.68,\\
q_1&=0.68+(0.1)^2(4)\sigma_s^2=0.68+0.04\sigma_s^2,\\
\sigma_v^2 q_1&=2.72+0.16\sigma_s^2.
\end{aligned}
$$

Even with $\sigma_s^2=0$, the residual power exceeds the frozen prediction of 1.44. The mean contracts if $|1-\mu\sigma_v^2|<1$, whereas the second moment needs $c<1$ for decay of its initial contribution. For this Gaussian scalar model the two conditions are
$$
\begin{aligned}
0<\mu&<\frac{2}{\sigma_v^2}=\frac12 &&\text{(mean)},\\
0<\mu&<\frac{2}{3\sigma_v^2}=\frac16 &&\text{(mean square)}.
\end{aligned}
$$

Try $\mu=0.2$. The mean error multiplier falls to 0.2 but $c=1-1.6+1.92=1.32$, so the second moment grows. Returning to 0.1 restores contraction in both calculations. A real reference with temporal correlation needs a fresh stability check.

Leakage adds deliberate coefficient decay to limit drift when the input is silent or the model is unidentifiable:
$$
w[n+1]=(1-\mu\gamma)w[n]+\mu e^*[n]u[n],
$$

where $\gamma$ is small and positive. The penalty biases weights towards zero, so it can prevent a long-lived accidental filter but also prevents exact convergence to a nonzero system if chosen too large. Use leakage when slow drift or finite precision is a real failure mode, and include its bias in the acceptance test. Recursive least squares converges faster for some problems but costs more and is more sensitive to numerical and forgetting-factor choices.

### System Identification

To identify an unknown LTI system, excite it with a signal whose spectrum covers the frequencies of interest, record input and output synchronously, and estimate a model. A single sine identifies one frequency. An impulse is conceptually broad but can have poor signal-to-noise ratio. Pseudorandom sequences and swept sines provide controlled excitation.

The experiment must separate excitation from noise and account for delay, sensor dynamics, clipping, and nonstationarity. Fitting a high-order model to a quiet, narrowband record can produce a model that predicts the record but says little about the system outside it.

### Stable Inversion as Regularised Projection

The [scalar deconvolution example](#deconvolution) traded recovery against noise amplification at one frequency. With several coupled observations, let $\mathbf H$ map a candidate input $\mathbf x$ to predicted measurements. Let $\mathbf L$ measure a property we wish to penalise, such as large changes between samples. For observations $\mathbf y$ and penalty strength $\lambda>0$, minimise
$$
\begin{aligned}
J(\mathbf x)&=\|\mathbf H\mathbf x-\mathbf y\|_2^2\\
 &\quad+\lambda\|\mathbf L\mathbf x\|_2^2.
\end{aligned}
$$

The first term measures the mismatch with the data. The second discourages solutions that fit noise by introducing excessive variation. The minimiser $\hat{\mathbf x}$ satisfies the normal equations
$$
(\mathbf H^{\mathrm H}\mathbf H+\lambda\mathbf L^{\mathrm H}\mathbf L)\hat{\mathbf x}=\mathbf H^{\mathrm H}\mathbf y.
$$

Here the upright superscript $\mathrm H$ denotes conjugate transpose. The solution is unique exactly when $\mathbf H$ and $\mathbf L$ have no common null direction. A nonzero vector annihilated by both could be added without changing either term. If the same column is zero in both matrices, for instance, the corresponding input coordinate is unidentifiable. With no shared null direction, every nonzero perturbation has positive combined squared norm under the two maps. Choose $\lambda$ from a noise model, validation experiment, discrepancy principle or explicit engineering criterion.

## Applications: Time-Varying, Complex, and Spatial Signals

What happens when motion changes a spectrum during a recording, or a sensor creates extra frequencies before sampling? First test whether a single LTI model still applies. Then choose a representation that preserves the timing, phase or spatial information the application needs.

### Nonlinearity, Intermodulation, and Time Variation

The LTI model has a clear boundary. Superposition says that the response to $x_1+x_2$ is the sum of the separate responses, and time invariance says that delaying an input only delays the output. A nonlinear or time-varying operation violates one or both properties, so a single frequency response $H(e^{j\omega})$ no longer predicts the complete output. This matters in ordinary signal chains, not only exotic systems. A hard clipper
$$
y[n]=\max(-A,\min(x[n],A))
$$

is memoryless and time-invariant, but nonlinear. A sinusoid with peak amplitude above $A$ is flattened at its peaks; its output contains the original frequency plus harmonics at $3f_0,5f_0,\ldots$ for a symmetric clipper. The harmonic levels depend on the amount of clipping, so there is no fixed gain at $f_0$ that describes the waveform at every input amplitude. Clipping before an ADC can also create high-frequency components that then alias, making a digital spectrum show distortion at frequencies that were not present in the unclipped source.

Two-tone tests expose a different failure. If
$$
x(t)=\cos(2\pi f_1t)+\cos(2\pi f_2t)
$$

passes through a quadratic nonlinearity $y=x+\alpha x^2$, the square of each cosine produces a constant and a second harmonic. The cross term produces **intermodulation**, mixing the two frequencies. With $c_i=\cos(2\pi f_i t)$, the product identity gives
$$
2c_1c_2=\cos(2\pi(f_1-f_2)t)+\cos(2\pi(f_1+f_2)t).
$$

These products can fall inside a protected band even when both input tones are outside it.

For a voltage input take $f_1=1{,}000$ Hz, $f_2=1{,}200$ Hz and equal peak amplitudes $A=0.4\,\mathrm{V}$. With time $t$ in seconds the input is
$$
x(t)=(0.4\,\mathrm{V})(c_1+c_2).
$$

Set $\alpha=0.1\,\mathrm{V}^{-1}$ so the quadratic contribution is also a voltage. Since $c_i^2=(1+\cos(4\pi f_i t))/2$, the two half-sized constants add, while the two harmonics remain separate.

Multiply each term by the voltage scale
$$
\alpha A^2=(0.1\,\mathrm{V}^{-1})(0.4\,\mathrm{V})^2=0.016\,\mathrm{V}.
$$

The resulting components of $\alpha x^2$ can now be read off by frequency.

| Component | Frequency | Level |
|---|---:|---:|
| Constant | 0 Hz | 0.016 V DC |
| Second harmonics | 2 and 2.4 kHz | 0.008 V peak each |
| Difference and sum | 200 Hz and 2.2 kHz | 0.016 V peak each |

Relative to either input tone, the difference component has level and mean square
$$
\begin{aligned}
L&=20\log_{10}\!\left(\frac{0.016}{0.4}\right)\,\mathrm{dB}\approx-28.0\,\mathrm{dB},\\
P&=\frac{(0.016\,\mathrm{V})^2}{2}=0.000128\,\mathrm{V}^2.
\end{aligned}
$$

A low-pass filter retaining frequencies below 500 Hz removes both original tones but passes the DC offset and the spurious 200 Hz tone. Two out-of-band interferers can therefore corrupt a baseband measurement by mixing in the amplifier before the anti-alias filter.

A cubic term produces closer products. For $y=x+\beta x^3$ with the same two input tones and $\beta=0.05$ V$^{-2}$, the third-order intermodulation tones at $2f_1-f_2=800$ Hz and $2f_2-f_1=1400$ Hz come from the cross terms $3c_1^2c_2$ and $3c_1c_2^2$. Expanding the square contributes a factor of $1/2$ at twice the frequency and expanding the remaining product contributes another $1/2$. At either fundamental the cube of its own cosine contributes $3/4$ and the other tone's squared cosine contributes $3/2$ through the cross term. The two contributions to peak amplitude are
$$
\begin{aligned}
A_{\mathrm{spur}}&=\tfrac34\beta A^3=0.0024\,\mathrm{V},\\
\Delta A_{\mathrm{fundamental}}&=\tfrac94\beta A^3=0.0072\,\mathrm{V}.
\end{aligned}
$$

Each spur is about $-44.4$ dB relative to the 0.4 V input. Halving both input amplitudes halves the linear response but reduces these cubic products by eight, so their level relative to the carrier improves by about 12 dB. This amplitude dependence cannot be described by one LTI gain curve.

At 4 kHz sampling, the quadratic 2.2 kHz product folds to 1.8 kHz and the 2.4 kHz harmonic folds to 1.6 kHz; the 2 kHz component lies at Nyquist and needs its special phase interpretation. To check nonlinear simulation code, first use a higher sample rate, such as 16 kHz here, so the generated products remain distinct. Then deliberately downsample with and without a suitable filter to separate physical nonlinear generation from subsequent aliasing. Oversampling a software nonlinearity can make its newly generated harmonics easier to filter before the output rate reduction. It cannot remove an in-band intermodulation product without also affecting wanted information at that frequency.

A time-varying gain is linear in the signal but not time-invariant. If $y[n]=a[n]x[n]$ and $a[n]$ varies sinusoidally at $f_m$, multiplication shifts a tone at $f_0$ to sidebands at $f_0-f_m$ and $f_0+f_m$. A time-varying filter has the same basic issue: its response depends on when the tone arrives. Use a time-indexed model, a modulation or state-space description, or a local method such as the short-time Fourier transform (STFT) when the change is slow enough. A swept-sine measured through a changing gain is not one stable frequency response; averaging it can hide the very variation being diagnosed.

### The Short-Time Fourier Transform

The short-time Fourier transform (STFT) applies a window around each time position:
$$
X(m,\omega)=\sum_nx[n]w[n-mR_{\mathrm{hop}}]e^{-j\omega(n-mR_{\mathrm{hop}})},
$$

where $R_{\mathrm{hop}}$ is the hop size. The spectrogram is usually $|X(m,\omega)|^2$. A long window gives fine frequency discrimination and poor timing; a short window gives better transient timing and broader frequency lobes. This is a consequence of the time-frequency uncertainty trade-off, not a software limitation.

This uses a frame-local phase origin, consistent with the frame FFTs and reconstruction below. A global-origin definition using $e^{-j\omega n}$ instead equals $e^{-j\omega mR_{\mathrm{hop}}}X(m,\omega)$. The magnitudes coincide, but the phases require that deterministic rotation when exchanging coefficients between conventions.

The window, hop, FFT length, centring convention, and boundary padding all affect the picture. FFT zero-padding can make each frame's displayed frequency curve smoother without improving the window's ability to separate nearby components.

**Concrete example.** At 16 kHz, a 256-sample STFT window spans 16 ms. A 500 Hz tone completes eight cycles in that window, while a 50 Hz tone completes only 0.8 cycles, so the latter is poorly localised in frequency. A 1,024-sample window improves the frequency spacing by a factor of four but spans 64 ms, smearing events that change inside that interval. The window length is therefore a statement about the time scale you are willing to blur.

For the burst in Figure 3, compare the 100 Hz tone separation with the distance from each window's spectral peak to its first null. For a periodic Hann this offset is twice the unpadded bin spacing $f_s/N$.

::: {.compact-table}
| Quantity | Short | Long |
|---|---:|---:|
| Samples | 256 | 1,024 |
| Hop (samples) | 32 | 128 |
| Hop (ms) | 2 | 8 |
| Bin spacing (Hz) | 62.5 | 15.625 |
| First null (Hz from peak) | 125 | 31.25 |
:::

At 100 Hz the second tone lies inside the short window's first null and beyond the long window's. These offsets guide the comparison. Actual separation also depends on amplitude, phase and noise. Both transforms are padded to 2,048 points, so the plotted grid is $16{,}000/2{,}048=7.8125$ Hz in both cases. The smaller hop places more frames across the onset, while the shorter window limits the time mixed within each frame.

![The 500 and 600 Hz tones run from 0.45 to 0.55 s. At 16 kHz the short periodic Hann window (solid curve) follows the edges more closely. The long window (dashed curve) separates the tones. Both use a shared scale from −80 to 0 dB relative to the common peak.](figures/stft_tradeoff.png)

```{=latex}
\clearpage
```

For reconstruction, separate the analysis window from the synthesis window. Let frame $m$ start at $s_m=mR_{\mathrm{hop}}$, and let $w_a[n]$ be an analysis window of length $N$. The analysis coefficients are
$$
X_m[k]=\sum_{n=0}^{N-1}x[s_m+n]w_a[n]e^{-j\frac{2\pi kn}{N}}.
$$

An inverse FFT produces a time-domain frame. Before adding that frame back at offset $s_m$, multiply it by a synthesis window $w_s[n]$. If every frequency bin is retained and the FFT conventions match, the unmodified inverse frame is $x[s_m+n]w_a[n]$. The overlap-add result is therefore
$$
\begin{aligned}
\tilde x[q]&=x[q]D[q],\\
D[q]&=\sum_m w_a[q-s_m]w_s[q-s_m],
\end{aligned}
$$

where terms outside the window support are zero. The sum of window products determines the amplitude of every reconstructed sample.

If $D[q]=C$ is a nonzero constant in the interior, the pair satisfies constant-overlap-add (COLA), and dividing the accumulated result by $C$ gives exact reconstruction there. More generally, nonzero-overlap-add (NOLA) requires only $D[q]\ne0$; then reconstruction uses the pointwise normalisation
$$
\hat x[q]=\frac{\tilde x[q]}{D[q]}.
$$

NOLA can reconstruct an unmodified signal even when the overlap sum varies, but the denominator must be carried through the implementation. A zero in $D[q]$ prevents division for this analysis/synthesis pair, but does not by itself prove analysis lost the sample. With analysis $[1,1]$, synthesis $[1,0]$ and hop two, every sample was analysed; replacing synthesis with $[1,1]$ recovers them. If all analysis windows are zero at a sample, however, its value is absent from every frame and cannot be recovered from those coefficients. “The windows overlap” is not a sufficient condition: the relevant quantity is the sum of analysis-window times synthesis-window at each sample.

**Hann at 50% overlap.** Use the periodic Hann window of even length $N$ and the hop
$$
w[n]=\frac{1}{2}\left(1-\cos\left(\frac{2\pi n}{N}\right)\right),\qquad R_{\mathrm{hop}}=\frac{N}{2}.
$$

For interior samples, the two overlapping windows satisfy
$$
w[n]+w\left[n+\frac{N}{2}\right]=1.
$$

Thus a Hann analysis window with a rectangular synthesis window has a constant product sum of one (away from boundaries). This is the usual COLA intuition behind 50%-overlapped Hann processing. But applying the Hann window again during synthesis changes the product: with $w_a=w_s=w$ and local phase $n=q\bmod R_{\mathrm{hop}}$,
$$
D[q]=w^2[n]+w^2\left[n+\frac{N}{2}\right],
$$

which varies with position in the hop. For $N=8$ and a hop of four samples, the two overlapping frames use the following weights. The weights are rounded here, and the final column uses their exact values.

::: {.compact-table}
| $n$ | Pair $[w[n],w[n+4]]$ | $D[q]$ |
|---:|---|---:|
| 0 | $[0,1]$ | 1 |
| 1 | $[0.1464,0.8536]$ | 0.75 |
| 2 | $[0.5,0.5]$ | 0.5 |
| 3 | $[0.8536,0.1464]$ | 0.75 |
:::

At phase 2 the ordinary sum is one, but the squared sum is $0.5^2+0.5^2=0.5$. Raw overlap-add would halve every fourth sample at that phase, imposing a periodic amplitude modulation. Divide each output by its own squared sum, or choose a synthesis window whose products with the analysis window sum to a constant. The hop alone does not determine the gain.

Frame location is another part of reconstruction. With left-aligned frames, frame $m$ covers samples $s_m,\ldots,s_m+N-1$ and its geometric centre is $s_m+\frac{N-1}{2}$. With a centred convention, a frame labelled by time $\frac{mR_{\mathrm{hop}}}{f_s}$ may start at $mR_{\mathrm{hop}}-\left\lfloor\frac{N}{2}\right\rfloor$, which requires padding before the first real sample and introduces about half a window of lookahead in a live system. An impulse at sample zero consequently appears in a different frame, and possibly at a different displayed time, under the two conventions. At the record boundaries there are fewer contributing windows, so $D[q]$ changes unless the implementation pads the signal. Zero, reflected, and constant extension produce different edge samples; trimming a half-window at each end may be the intended policy. Record the hop, frame origin, padding rule, and whether timestamps refer to starts or centres alongside the spectrogram.

An unmodified complex STFT with compatible windows can return the original samples up to a known delay or scale. Check with an impulse, a constant signal, a sinusoid, a chirp and a signal that reaches both boundaries. A magnitude-squared spectrogram discards phase. Even reversing the polarity leaves it unchanged, so the waveform is no longer unique. Phase retrieval estimates a phase compatible with the overlaps.

Editing the complex coefficients raises another question. Applying a fixed transfer function to every frame and inverting gives an overlap-add filter whose edge behaviour depends on padding. If you instead zero every bin below a threshold, adjacent frames can demand different values for a shared sample. Inversion combines these conflicting contributions into one waveform. Its STFT need not equal the edited array. Reanalyse the result before drawing conclusions about the effect of a denoising mask.

For real-valued reconstruction, retaining only nonnegative-frequency bins is safe only when the implementation restores the conjugate-symmetric negative-frequency bins or uses a one-sided inverse routine with the correct DC and Nyquist conventions. Dropping those bins without the implied mirror changes the time-domain signal and can create a complex result. Likewise, an FFT length larger than the window length adds frequency samples but does not add independent time-domain information; the synthesis frame must still be placed and normalised using the actual window support. These details belong in the round-trip test, not as undocumented defaults hidden in a plotting helper.

An executable round trip makes the window-product denominator and boundary coverage explicit. This uses the same periodic Hann for analysis and synthesis, zero extension before and after the record, and an FFT length equal to window length. The denominator is strictly positive over the original record even though it can be zero at the outermost padded sample.

The R version uses the full complex FFT so the inverse operation is
explicit. `fft(..., inverse = TRUE)` is divided by the frame length because
R leaves the inverse-transform normalisation to the caller.

::: {.code-group}

**Python:**

```python
import numpy as np
from scipy import signal

rng_stft = np.random.default_rng(31)
x_stft = rng_stft.normal(size=4097)
N_stft, hop = 256, 128
win = signal.windows.hann(N_stft, sym=False)
padded = np.pad(x_stft, (N_stft, N_stft))
starts = np.arange(0, len(padded) - N_stft + 1, hop)
frames = np.array([np.fft.rfft(padded[s:s + N_stft] * win)
                   for s in starts])
accum = np.zeros_like(padded)
denom = np.zeros_like(padded)
for s, frame in zip(starts, frames):
    accum[s:s + N_stft] += np.fft.irfft(frame, n=N_stft) * win
    denom[s:s + N_stft] += win**2
keep = slice(N_stft, N_stft + len(x_stft))
assert np.min(denom[keep]) > 0
x_roundtrip = accum[keep] / denom[keep]
np.testing.assert_allclose(x_roundtrip, x_stft, atol=1e-12, rtol=0)
```

**R:**

```r
set.seed(31)
x_stft <- rnorm(4097)
N_stft <- 256
hop <- 128
win <- 0.5 * (1 - cos(2 * pi * (0:(N_stft - 1)) / N_stft))
padded <- c(rep(0, N_stft), x_stft, rep(0, N_stft))
starts <- seq(1, length(padded) - N_stft + 1, by = hop)
accum <- numeric(length(padded))
denom <- numeric(length(padded))

for (start in starts) {
  index <- start:(start + N_stft - 1)
  frame <- fft(padded[index] * win)
  reconstructed <- Re(fft(frame, inverse = TRUE) / N_stft)
  accum[index] <- accum[index] + reconstructed * win
  denom[index] <- denom[index] + win^2
}

keep <- (N_stft + 1):(N_stft + length(x_stft))
stopifnot(min(denom[keep]) > 0)
x_roundtrip <- accum[keep] / denom[keep]
stopifnot(max(abs(x_roundtrip - x_stft)) < 1e-12)
```

:::

For a consistency test, regard analysis as an operator $A$ and this overlap-normalised synthesis as an operator $B$. On supported original samples, $BA=I$. An arbitrary edited coefficient array $C$ need not satisfy $AB C=C$. Synthesis returns $BC$, and analysing that waveform returns $AB C$, a compatible array which can differ from the requested edit. For the usual matched-window least-squares inverse, this is a projection onto the range of the analysis operator. A magnitude mask can therefore change the output waveform's phase relationships indirectly even if it retains the old coefficient phases explicitly. Evaluate the reanalysed output and waveform residual, not only the edited spectrogram.

Fixed bin gains in a windowed frame processor do not automatically produce one global LTI filter. Each frame uses circular convolution, and window products at different offsets can produce a periodically time-varying response at the hop period. Apply a unit impulse at every hop residue and compare the shifted outputs if global time invariance is required. Ordinary FFT overlap-save obtains an LTI FIR by a different construction: it discards every circularly corrupted output rather than assuming spectral editing plus arbitrary windows is enough. The [SciPy NOLA reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.check_NOLA.html) states the nonzero squared-window overlap condition used by its matched-window inverse.

### Analytic Signals and the Hilbert Transform

The analytic signal associated with a real signal $x[n]$ is
$$
z[n]=x[n]+j\,\mathcal{H}\{x[n]\},
$$

where the Hilbert transform shifts positive and negative frequency components by opposite phases and, in the ideal construction, removes negative frequencies from the complex result. For example, at $0<\omega_0<\pi$ the Hilbert transform of $\cos(\omega_0n)$ is $\sin(\omega_0n)$. The resulting $e^{j\omega_0n}$ has unit magnitude and gains $\omega_0$ radians of phase each sample. The envelope is $|z[n]|$ and a wrapped instantaneous phase is $\arg z[n]$.

Where $z[n]$ stays away from zero, unwrap its phase to $\phi[n]$. A phase advance of $\pi/4$ per sample at 8 kHz gives $f_s(\phi[n]-\phi[n-1])/(2\pi)=1{,}000$ Hz. An advance differing by a whole turn gives the same samples. For a narrowband component the unwrapped phase derivative can track its instantaneous frequency. Separate distinct components before assigning them individual frequencies. For a sum of unrelated tones, the envelope can approach zero and the phase can jump; the derivative then has no simple physical interpretation. The analytic signal is a tool with conditions, not a universal way to label every oscillation.

### Example: Chirps and Transients

Use the 16 kHz sample clock and the two Hann windows from the [STFT comparison](#the-short-time-fourier-transform). Over one second, sweep a cosine linearly from 500 to 2,500 Hz. With $t$ in seconds, integrate the desired frequency to obtain the phase in radians.
$$
\begin{aligned}
f(t)&=500+2000t,\\
\phi(t)&=2\pi(500t+1000t^2),\\
x(t)&=\cos\phi(t).
\end{aligned}
$$

Halfway through the sweep the frequency is 1,500 Hz. During a 16 ms window it changes by $2000(0.016)=32$ Hz. During a 64 ms window it changes by 128 Hz. The longer window that separated two stationary tones now mixes a wider range of instantaneous frequencies. A constant-frequency interpretation of that frame would be misleading.

Add a 2 ms transient at the midpoint. It occupies just 32 samples and can affect every frame whose window covers those samples. The shorter window narrows the affected time interval. Compare both views before treating the width of a bright patch as a physical duration.

For a detection problem, a matched filter or time-domain template may be more interpretable than a spectrogram. For a slowly varying harmonic process, an STFT or sinusoidal tracker may be appropriate. Method selection follows the signal model.

### Why Complex Signals Appear

Complex-valued sequences are not a claim that a sensor measures imaginary voltage. They are a compact representation of two real channels, or of amplitude and phase relative to a reference oscillator. In a quadrature receiver, one convention uses $2\cos(\omega_0n)$ for I and $-2\sin(\omega_0n)$ for Q, followed by low-pass filters. The oscillators are in quadrature; the resulting signals need not be. The complex baseband sequence
$$
z[n]=I[n]+jQ[n]
$$

retains signed frequency information: a positive-frequency component and a negative-frequency component rotate in opposite directions in the complex plane. A real low-pass signal cannot distinguish those directions because its spectrum is conjugate symmetric; I/Q sampling can.

The representation only works if the I and Q paths are calibrated. Gain mismatch, phase error and timing skew can create an unwanted image on the opposite side of baseband. Local-oscillator leakage can also introduce a DC offset after mixing. A complex signal can therefore make a receiver's failure modes more visible, not make them disappear.

### Modulation as Frequency Translation

Multiplying by a complex exponential shifts a spectrum:
$$
x[n]e^{j\omega_0 n}
\quad\Longleftrightarrow\quad
X(e^{j(\omega-\omega_0)}).
$$

Multiplying a real signal by a cosine creates two shifted copies, one at $+\omega_0$ and one at $-\omega_0$. Multiplying by a complex exponential creates one directional shift. A receiver mixes a bandpass signal down to a lower intermediate frequency or to baseband, filters the desired band, and may decimate after the band has been isolated.

The order matters. If the input is sampled at 100 MHz and contains a wanted 10 MHz-wide band around 20 MHz, multiplication by $e^{-j2\pi(20/100)n}$ shifts 15–25 MHz to $-5$ through $+5$ MHz. To decimate by eight, the new Nyquist frequency is $100/(2\cdot8)=6.25$ MHz. This leaves 1.25 MHz for a transition on each side, so the low-pass filter still has to reject neighbouring channels before decimation. Decimating first may alias the neighbouring channels into the wanted band.

### Amplitude, Phase, and Frequency Modulation

In amplitude modulation, information changes the envelope of a carrier. In phase modulation, it changes the carrier's phase; in frequency modulation, the instantaneous frequency changes. These descriptions are related through differentiation and integration of phase, but the demodulator's noise and filter requirements differ.

For a complex envelope $a[n]e^{j\phi[n]}$, amplitude is $a[n]$ and phase is $\phi[n]$. Multiple spectral components alone do not defeat an envelope detector. For $(1+0.5\cos(2\pi\,20t))\cos(2\pi\,200t)$, sampled for one second at 1,024 Hz, the analytic magnitude recovers $1+0.5\cos(2\pi\,20t)$; ideal downconversion with the convention above yields that envelope in I and zero Q. The carrier and sidebands remain separated from their negative-frequency images. Unrelated tones can instead beat, and overlapping shifted spectra or an envelope crossing zero can make the magnitude misleading as a physical modulation envelope. Phase demodulation requires unwrapping or a differential phase operation, and large phase jumps can be indistinguishable from rapid frequency changes without a bandwidth constraint.

For detection, use the earlier [matched-filter example](#matched-filtering) as the complete treatment: estimate the noise distribution from a clean reference or held-out interval, and account for the larger false-alarm probability caused by searching many lags or templates. A threshold chosen by looking at the data being tested produces an optimistic result.

### IQ Imbalance and Image Rejection

An ideal complex mixer uses local oscillators 90 degrees apart and equal path gains; its I and Q outputs need not be 90 degrees apart. Let the gain and phase errors be small. The resulting complex signal can be approximated as
$$
z_{\mathrm{meas}}[n]\approx \alpha z[n]+\beta z^*[n].
$$

The conjugated term is the image. For a unit complex tone at positive frequency, the desired and mirrored amplitudes are $|\alpha|$ and $|\beta|$. If they are 1 and 0.01, image rejection is $20\log_{10}(1/0.01)=40$ dB. At DC the two terms coincide, so that single test cannot distinguish them. Calibration can estimate $\alpha$ and $\beta$ using a known complex tone and compensate them, but the compensation itself must be stable across frequency and temperature. Inspect image rejection with a tone whose positive- and negative-frequency locations are unambiguous.

### Two-Dimensional Convolution

For an image $x[m,n]$ and kernel $h[i,k]$, two-dimensional convolution is
$$
y[m,n]=\sum_i\sum_kh[i,k]x[m-i,n-k].
$$

Separable kernels factor as $h[i,k]=a[i]b[k]$, allowing one horizontal and one vertical pass rather than a full two-dimensional operation. An axis-aligned Gaussian on rectangular support is separable, and many edge operators are designed as separable or near-separable kernels. For example, take $a=b=[1/2,1/2]$. With rows $[2,4]$ and $[6,8]$ in the current patch, the horizontal averages are 3 and 7. Their vertical average is 5, equal to a direct four-pixel sum with weights $1/4$. A constant patch keeps its level because the weights sum to one. At an edge, zero padding can break that check.

Boundary policy is part of the filter: zero padding creates dark or low-valued borders, reflection preserves local continuity better for some images, and circular boundaries are appropriate only when periodicity is intended. FFT image filtering implicitly uses circular boundaries unless padding is handled.

### The 2-D Fourier Transform

The two-dimensional DFT decomposes an image into spatial frequencies. Low spatial frequencies describe broad illumination and smooth structure; high frequencies describe edges and fine texture. A circularly symmetric low-pass mask smooths but can ring near sharp edges because of the same finite-support trade-off as one-dimensional filters.

The separability and convolution theorem extend to dimensions, but so do the traps: the transform origin, `fftshift`, normalisation, frequency units per pixel, and boundary assumptions must be explicit. A visually pleasing filtered image is not evidence that the operation preserved photometric quantities.

### Sampling in Space

Image aliasing appears as moiré, jagged edges, and false textures when spatial frequencies exceed the pixel grid's representable band. Anti-aliasing during resizing requires low-pass filtering before decimation in each dimension. Sharpening before downsampling can make aliasing worse; filtering after downsampling cannot generally recover the lost distinction.

A horizontal texture $x[m,n]=\cos(2\pi\,0.7n)$ sampled on integer pixel positions is identical to $\cos(2\pi\,0.3n)$. Its apparent 0.3 cycles/pixel pattern is an alias, not evidence of the original texture scale. When reducing image width by two, the pre-resize passband must end below 0.25 cycles per original pixel to leave a transition before the new Nyquist limit. A texture at 0.3 cycles per original pixel otherwise becomes 0.6 cycles per output pixel and folds to 0.4. After resizing, relabel frequencies in output-pixel units; retaining the old units silently changes the claimed physical scale. For a rectangular two-dimensional lattice, the principal frequency region is a rectangle in the two frequency coordinates, not a circle. Isotropic optical support must fit inside it if all orientations are to remain unaliased.

The same ambiguity creates grating lobes in a sensor array. At wavelength $\lambda$, adjacent sensors separated by $d$ observe a plane wave with phase difference $2\pi\frac{d}{\lambda}\sin\theta$, using broadside angle $\theta$. Different directions become indistinguishable when those phase differences differ by $2\pi$. With $d=\lambda$, arrivals at $+30$ and $-30$ degrees have phase steps $+\pi$ and $-\pi$ and identical sampled steering vectors. Keeping $d<\frac{\lambda}{2}$ avoids that ambiguity across the full visible angular range; equality has an endpoint ambiguity at endfire. At 8 kHz in air with sound speed 343 m/s, half a wavelength is 21.4 mm. An array with 40 mm spacing can have directional aliases at that frequency even if its temporal sample rate easily represents 8 kHz. Temporal and spatial anti-alias constraints must both hold.

## Building and Verifying a DSP Pipeline

Close with the engineering loop: define the question, choose a method, quantify errors, test invariants, and compare a controlled pipeline with the deployed one.

### First Questions

Before choosing an FFT, filter, or resampler, answer:

- What is measured, and in what physical units?
- Which frequencies or time events carry the information?
- Is the signal stationary over the record or only locally?
- Is future data available?
- What error, latency, throughput, and memory limits apply?
- Is the output for display, estimation, control, detection, storage, or reconstruction?
- Which assumptions are testable from the data and metadata?

If the answer is “I need to see what is there”, start with a calibrated, windowed exploratory spectrum and a time-domain plot, but label it exploratory. If the answer is “estimate power”, use a PSD method and integrate it. If the answer is “remove a known band”, design a filter against explicit edges and attenuation. If the answer is “detect a known waveform”, begin with correlation or matched filtering and model the noise.

### Method Selection Heuristics

Choose a method from the quantity you need to preserve. Test it against the failure mode in the same row. The simplest design that passes the actual acceptance criterion is usually enough.

| Task | First method and check |
|---|---|
| Smooth a display | Try a low-order FIR or IIR low-pass. Check delay and startup transients. |
| Measure phase and gain | Try a linear-phase FIR or a calibrated IIR. Check order, delay and gain across the passband. |
| Reject a tone | Try a notch or band-stop filter. Test ringing, pole sensitivity and tone drift. |
| Convolve long records | Try FFT overlap-save or overlap-add. Check for circular wrap and block delay. |
| Lower the rate | Try an anti-alias FIR with polyphase conversion. Test rejection of every band that folds onto the signal. |
| Measure noise | Try a Welch or multitaper PSD. Verify units and uncertainty in the band integral. |
| Find a pulse | Try a matched filter. Check the effect of coloured noise and competing peaks on the correlation. |
| Track a changing tone | Try an STFT or fit a model. Vary window length to check resolution. |
| Identify a system | Design a test input and estimate the response. Verify that the input excites the whole band of interest. |

### A DSP Error Budget

A reliable pipeline separates at least these error sources:

1. sensor and analogue noise;
2. analogue distortion and anti-alias-filter leakage;
3. timing error and sample-rate drift;
4. ADC/DAC quantisation and converter nonlinearity;
5. model approximation, such as finite filter order;
6. finite-record and estimator uncertainty;
7. floating-point or fixed-point arithmetic;
8. boundary, state, and calibration errors.

If a measured effect is smaller than the combined uncertainty, reporting many decimal places does not make it real. If two implementations disagree, first compare units, sample rate, window, delay, initial state, and normalisation before comparing algorithms.

### Properties Worth Testing

For a custom implementation, test invariants rather than only a few expected arrays:

- impulse response against the coefficients;
- constant input against DC gain;
- complex sinusoid against the predicted $H(e^{j\omega})$;
- linearity with two inputs and arbitrary scalar coefficients;
- time invariance away from explicitly tested boundaries;
- batch/streaming equivalence with irregular block lengths;
- Parseval energy agreement under the documented FFT normalisation;
- reconstruction after upsample/filter/downsample or STFT analysis/synthesis;
- PSD integration against the corresponding window-weighted mean square after any detrending;
- alias rejection using tones just inside and outside the intended band;
- long-run state behaviour with zero input and full-scale input.

Property tests catch sign conventions and boundary mistakes that a single plot can hide.

### Reproducibility

Record the sample rate, units, channel order, time origin, filter coefficients, design method, window, overlap, FFT length, scaling convention, library versions, and random seed. Store calibration constants and whether a plot is one-sided or two-sided. If a resampler is used, record the exact rational ratio and prototype filter.

An output named `spectrum.png` is not a reproducible result. A reproducible result includes the input, code, parameters, and interpretation needed to regenerate its axes and units.

### Common Failure Patterns

**Filtering after aliasing.** The digital filter is applied after an ADC has already folded out-of-band energy into the signal band. Fix the acquisition chain or sample faster with appropriate analogue filtering.

**Calling bin spacing resolution.** A zero-padded FFT has more plotted bins but not a longer observation. Use a longer record, a suitable estimator, or a model-based frequency estimator if the application needs better discrimination.

**Using raw FFT magnitude as a PSD.** The result lacks window, sample-rate, sidedness, and amplitude calibration. State the desired units and use a tested scaling formula or library method.

**Resetting IIR state at block boundaries.** The output contains repeated startup transients. Carry state, or explicitly discard and overlap enough samples to make the boundary policy part of the design.

**Implementing a high-order IIR with one polynomial.** Coefficient rounding and cancellation move poles and amplify roundoff. Use second-order sections and inspect the quantised structure.

**Assuming `filtfilt` is a real-time filter.** It uses future samples, squares the magnitude response, and depends on edge padding. Use a causal design when the output must be available online.

**Treating a smooth spectrum as proof.** Smoothing can suppress variance and hide narrow features. Report segment length, window, overlap, resolution, and uncertainty.

**Using one window for every objective.** Windows optimise different leakage, resolution, amplitude, and noise-bandwidth compromises. Choose and calibrate one for the measurement.

**Ignoring units.** Radians per sample, hertz, samples, seconds, amplitude, power, and density are not interchangeable. Put units on axes and in variable names.

Run the following stages in order within one language, retaining the R helper `welch_psd` if you choose R. The example estimates a vibration spectrum, removes a known electrical interference, and checks its output in both time and frequency. The numerical values are illustrative; an engineering analysis must substitute the sensor calibration and acceptance limits.

### Generate a Controlled Test Signal

Both versions generate the same tones and noise distribution; their random
number generators produce different noise samples despite the shared seed.

::: {.code-group}

**Python:**

```python
import numpy as np
from scipy import signal

rng = np.random.default_rng(2026)
fs = 12_000.0
duration = 8.0
t = np.arange(0.0, duration, 1.0 / fs)

# Reuse this tone definition when moving the interference frequency.
def interference_tone(frequency):
    return 0.25 * np.sin(2 * np.pi * frequency * t + 0.4)

background = 0.8 * np.sin(2 * np.pi * 730.0 * t) + 0.08 * rng.normal(size=t.size)
x = background + interference_tone(2_400.0)
```

**R:**

```r
set.seed(2026)
fs <- 12000.0
duration <- 8.0
t <- seq(0.0, duration - 1.0 / fs, by = 1.0 / fs)

# Reuse this tone definition when moving the interference frequency.
interference_tone <- function(frequency) {
  0.25 * sin(2 * pi * frequency * t + 0.4)
}

background <- 0.8 * sin(2 * pi * 730.0 * t) + 0.08 * rnorm(length(t))
x <- background + interference_tone(2400.0)
```

:::

The test has known truth: 730 Hz and 2.4 kHz tones, plus noise with known variance. It is deliberately not an integer number of cycles in every likely segment, so the spectral estimator has to handle leakage.

### Design and Apply a Notch

This R version writes the notch as a second-order recurrence with denominator coefficient $a_0=1$. That normalisation does not correct its passband gain: its one-pass DC gain is approximately 1.01804, and its two-pass gain at 730 Hz is approximately +0.30938 dB.
Its coefficients differ from SciPy's `iirnotch` parameterisation, and its
explicit forward/reverse pass uses zero initial state without SciPy's edge
padding. Both illustrate offline zero-phase filtering, but their responses
and edge transients differ. A live path should call `iir_filter` once and
carry its returned state across blocks.

::: {.code-group}

**Python:**

```python
f0 = 2_400.0
quality = 35.0
b, a = signal.iirnotch(w0=f0, Q=quality, fs=fs)
sos = signal.tf2sos(b, a)

# Offline result; a live system would use sosfilt and accept phase/latency.
y = signal.sosfiltfilt(sos, x)
```

**R:**

```r
f0 <- 2400.0
quality <- 35.0
omega0 <- 2 * pi * f0 / fs
r <- 1 - pi * f0 / (quality * fs)
b <- c(1, -2 * cos(omega0), 1)
a <- c(1, -2 * r * cos(omega0), r^2)

iir_filter <- function(x, b, a, state = c(0, 0)) {
  y <- numeric(length(x))
  for (i in seq_along(x)) {
    y[i] <- b[1] * x[i] + state[1]
    next_1 <- b[2] * x[i] - a[2] * y[i] + state[2]
    next_2 <- b[3] * x[i] - a[3] * y[i]
    state <- c(next_1, next_2)
  }
  list(y = y, state = state)
}

# Offline result; a live system would use iir_filter once and accept delay.
forward <- iir_filter(x, b, a)$y
y <- rev(iir_filter(rev(forward), b, a)$y)
```

:::

The notch is narrow, so it will not remove broadband noise around the interference. `sosfiltfilt` removes interior phase distortion but has edge behaviour and a squared magnitude response. For a causal monitoring path, use `sosfilt`, carry its state across blocks, and document the group delay.

### Estimate and Integrate the PSD

Reuse the `welch_psd` helper from the Welch section for the R calculation:

::: {.code-group}

**Python:**

```python
f, pxx = signal.welch(
    y,
    fs=fs,
    window="hann",
    nperseg=16_384,
    noverlap=8_192,
    detrend="constant",
    scaling="density",
)

def band_power(frequency, density, lo, hi):
    mask = (frequency >= lo) & (frequency <= hi)
    # Whole-bin-centre convention; density is already one-sided.
    return density[mask].sum() * (frequency[1] - frequency[0])

bands = {"wanted": (700, 760), "interference": (2_350, 2_450)}
for name, (lo, hi) in bands.items():
    print(name, "band power:", band_power(f, pxx, lo, hi))
print("total estimated mean square:", pxx.sum() * (f[1] - f[0]))
print("time-domain variance:", np.var(y))
```

**R:**

```r
estimate <- welch_psd(y, fs, nperseg = 16384, noverlap = 8192)
f <- estimate$f
pxx <- estimate$psd

band_power <- function(frequency, density, lo, hi) {
  mask <- frequency >= lo & frequency <= hi
  sum(density[mask]) * (frequency[2] - frequency[1])
}

bands <- list(wanted = c(700, 760), interference = c(2350, 2450))
for (name in names(bands)) {
  band <- bands[[name]]
  cat(name, "band power:", band_power(f, pxx, band[1], band[2]), "\n")
}
cat("total estimated mean square:", sum(pxx) * (f[2] - f[1]), "\n")
cat("time-domain variance:", var(y), "\n")
```

:::

The bin-summed Welch PSD and time-domain variance should be close, subject to segment detrending, window weighting, and the fact that `sosfiltfilt` changes the record at its boundaries. The variance denominators also differ. NumPy uses $N$ here and R uses $N-1$. Neither variance is an exact identity for this windowed estimate. The 2.4 kHz band should be substantially reduced, but “zero” is not expected: the notch has finite numerical depth, the tone is not necessarily exactly represented by the estimator's bins, and surrounding noise remains. The selected-bin band convention includes a whole bin if its centre falls within the stated band, so changing FFT length can move a boundary bin in or out.

### Compare Noisy Before and After Bands

For both 2,400 and 2,405 Hz interference, require at least 20 dB reduction in 2,350–2,450 Hz power and at most 0.4 dB change in 700–760 Hz power. The first limit means a hundredfold reduction. The second admits the R path's gain. These are demonstration criteria. Compare the same six-second interior before and after filtering, dropping one second at each end. Use the same seeded background, Welch settings, and whole-bin convention in each trial. Power is in squared input units and the ratio uses $10\log_{10}$.

Reverse the band order to test the named limits. The wanted band still uses the absolute change and the interference band still requires at most −20 dB. R starts each pass at zero. Carrying the forward state into the reverse pass would change the transient at the end of the record. Reverse the second output to restore time order.

::: {.code-group}

**Python:**

```python
wanted_limit_db = 0.4
interference_limit_db = -20
interior = slice(int(fs), -int(fs))

for interference_hz in (f0, 2_405.0):
    trial = background + interference_tone(interference_hz)
    filtered = signal.sosfiltfilt(sos, trial)

    f, before = signal.welch(trial[interior], fs=fs, window="hann",
                             nperseg=16_384, noverlap=8_192,
                             detrend="constant", scaling="density")
    _, after = signal.welch(filtered[interior], fs=fs, window="hann",
                            nperseg=16_384, noverlap=8_192,
                            detrend="constant", scaling="density")

    changes_db = {}
    for name, (lo, hi) in bands.items():
        pre = band_power(f, before, lo, hi)
        post = band_power(f, after, lo, hi)
        changes_db[name] = 10 * np.log10(post / pre)
        print(f"{interference_hz:g} Hz, {name} ({lo}–{hi} Hz): "
              f"power {pre:.6g} to {post:.6g}, change {changes_db[name]:+.3f} dB")

    assert abs(changes_db["wanted"]) <= wanted_limit_db
    assert changes_db["interference"] <= interference_limit_db
```

**R:**

```r
wanted_limit_db <- 0.4
interference_limit_db <- -20
interior <- (as.integer(fs) + 1):(length(x) - as.integer(fs))

for (interference_hz in c(f0, 2405)) {
  trial <- background + interference_tone(interference_hz)

  # Each call starts from zero, including the pass on reversed samples.
  forward <- iir_filter(trial, b, a)$y
  backward <- iir_filter(rev(forward), b, a)$y
  filtered <- rev(backward)

  before <- welch_psd(trial[interior], fs, 16384, 8192)
  after <- welch_psd(filtered[interior], fs, 16384, 8192)

  changes_db <- numeric()
  for (name in names(bands)) {
    band <- bands[[name]]
    pre <- band_power(before$f, before$psd, band[1], band[2])
    post <- band_power(after$f, after$psd, band[1], band[2])
    changes_db[name] <- 10 * log10(post / pre)
    cat(sprintf("%g Hz, %s (%g–%g Hz): power %.6g to %.6g, change %+.3f dB\n",
                interference_hz, name, band[1], band[2], pre, post,
                changes_db[name]))
  }

  stopifnot(abs(changes_db["wanted"]) <= wanted_limit_db,
            changes_db["interference"] <= interference_limit_db)
}
```

:::

Within each language, the two trials give the same wanted-band results to the precision shown. Compare the changes with the permitted range of $-0.4$ to $+0.4$ dB. All powers are in squared input units. Changes use the unrounded powers.

::: {.compact-table}
| Path | Before to after | Change (dB) |
|---|---|---:|
| Python | 0.32030 to 0.32023 | −0.001 |
| R | 0.32006 to 0.34369 | +0.309 |
:::

The R path passes with less margin. A tighter limit of 0.1 dB would reject it. For the interference band, require a change of $-20$ dB or lower at each test frequency.

| Path and Hz | Before to after | Change (dB) |
|---|---|---:|
| Python 2,400 | 0.03159 to 0.0000166 | −32.808 |
| Python 2,405 | 0.03160 to 0.0000302 | −30.199 |
| R 2,400 | 0.03124 to 0.0000184 | −32.297 |
| R 2,405 | 0.03138 to 0.0000325 | −29.851 |

Both trials pass, but detuning leaves more residual power. Each generator produces different noise. The bands include broadband noise and leakage alongside the tones. Before deployment, test the full drift range, other noise levels, and record edges against the calibrated sensor requirements.

### Validate Against a Causal Block Path

The R streaming check uses the same recurrence and carries its two state
values from one block to the next:

::: {.code-group}

**Python:**

```python
initial_state = signal.sosfilt_zi(sos) * x[0]
y_causal_batch, final_batch_state = signal.sosfilt(
    sos, x, zi=initial_state.copy()
)
state = initial_state.copy()
chunks = []
start = 0
block_sizes = (511, 2048, 73, 997)
block_index = 0
while start < len(x):
    block_size = block_sizes[block_index % len(block_sizes)]
    stop = min(start + block_size, len(x))
    block, state = signal.sosfilt(sos, x[start:stop], zi=state)
    chunks.append(block)
    start = stop
    block_index += 1

y_causal = np.concatenate(chunks)
print("causal output length:", len(y_causal))
np.testing.assert_allclose(y_causal, y_causal_batch, atol=1e-12, rtol=1e-12)
np.testing.assert_allclose(state, final_batch_state, atol=1e-12, rtol=1e-12)
```

**R:**

```r
initial <- c(0, 0)
y_causal_batch <- iir_filter(x, b, a, initial)
y_causal <- numeric(length(x))
state <- initial
start <- 1
block_sizes <- c(511, 2048, 73, 997)
block_index <- 1
while (start <= length(x)) {
  size <- block_sizes[(block_index - 1) %% length(block_sizes) + 1]
  stop <- min(start + size - 1, length(x))
  result <- iir_filter(x[start:stop], b, a, state)
  y_causal[start:stop] <- result$y
  state <- result$state
  start <- stop + 1
  block_index <- block_index + 1
}

cat("causal output length:", length(y_causal), "\n")
stopifnot(max(abs(y_causal - y_causal_batch$y)) < 1e-12)
stopifnot(max(abs(state - y_causal_batch$state)) < 1e-12)
```

:::

Do not compare `y_causal` sample-for-sample with `y`, because one is causal and phase-distorting while the other is noncausal and zero-phase. Compare the metric each path is intended to preserve: notch attenuation, tone amplitude, latency, edge behaviour, and accepted phase response.

Use an independent check without the random noise. At 12 kHz, one second contains integer cycles of both tones. The cross term vanishes by orthogonality. Each squared sine averages to one half, so in squared input units we expect
$$
\begin{aligned}
P_{730}&=0.8^2/2=0.32,\\
P_{2400}&=0.25^2/2=0.03125,\\
P_{\mathrm{total}}&=0.32+0.03125=0.35125.
\end{aligned}
$$

A rectangular, non-detrended periodogram places each power in its own bin. With 1 Hz spacing, bin 730 occupies position 731 in R. Its density times that spacing must return 0.32, and the full bin sum must reproduce the mean square to roundoff. This tests amplitude, sidedness, density, and units without a random-noise tolerance.

The R reference checks the same deterministic powers. Its response assertions use the R coefficients because they differ from SciPy's `iirnotch` design.

::: {.code-group}

**Python:**

```python
# Deterministic reference; reuse fs and sos from the notch example.
n_ref = np.arange(12_000)
t_ref = n_ref / fs
x_ref = (0.8 * np.sin(2 * np.pi * 730 * t_ref)
         + 0.25 * np.sin(2 * np.pi * 2_400 * t_ref + 0.4))
f_ref, p_ref = signal.periodogram(
    x_ref, fs=fs, window="boxcar", detrend=False, scaling="density"
)
df_ref = f_ref[1] - f_ref[0]
np.testing.assert_allclose(np.mean(x_ref**2), 0.35125, atol=1e-12, rtol=0)
np.testing.assert_allclose(p_ref.sum() * df_ref, 0.35125, atol=1e-12, rtol=0)
np.testing.assert_allclose(p_ref[730] * df_ref, 0.32, atol=1e-12, rtol=0)
np.testing.assert_allclose(p_ref[2_400] * df_ref, 0.03125, atol=1e-12, rtol=0)

# Supply three seconds of preceding signal before measuring the fourth.
t_long = np.arange(48_000) / fs
parts = np.stack([0.8 * np.sin(2 * np.pi * 730 * t_long),
                  0.25 * np.sin(2 * np.pi * 2_400 * t_long + 0.4)])
filtered_parts = signal.sosfilt(sos, parts, axis=-1)
tail_t = t_long[-12_000:]
_, H_ref = signal.sosfreqz(sos, worN=[730.0, 2_400.0], fs=fs)
for row, freq, amplitude, gain in zip(
    filtered_parts, [730.0, 2_400.0], [0.8, 0.25], H_ref
):
    basis = np.column_stack([np.sin(2 * np.pi * freq * tail_t),
                             np.cos(2 * np.pi * freq * tail_t)])
    fitted = np.linalg.lstsq(basis, row[-12_000:], rcond=None)[0]
    measured_gain = np.linalg.norm(fitted) / amplitude
    np.testing.assert_allclose(measured_gain, abs(gain), atol=1e-10, rtol=0)
assert abs(20 * np.log10(abs(H_ref[0]))) < 0.01  # One-pass ±0.01 dB.
assert abs(H_ref[1]) < 1e-10             # Exact-frequency notch reference.
```

**R:**

```r
# Deterministic reference; reuse fs, b, and a from the notch example.
n_ref <- 0:11999
t_ref <- n_ref / fs
x_ref <- 0.8 * sin(2 * pi * 730 * t_ref) +
  0.25 * sin(2 * pi * 2400 * t_ref + 0.4)
X_ref <- fft(x_ref)
p_ref <- Mod(X_ref[1:(length(x_ref) / 2 + 1)])^2 /
  (fs * length(x_ref))
p_ref[2:(length(p_ref) - 1)] <- 2 * p_ref[2:(length(p_ref) - 1)]
df_ref <- fs / length(x_ref)
stopifnot(abs(mean(x_ref^2) - 0.35125) < 1e-12)
stopifnot(abs(sum(p_ref) * df_ref - 0.35125) < 1e-12)
stopifnot(abs(p_ref[731] * df_ref - 0.32) < 1e-12)
stopifnot(abs(p_ref[2401] * df_ref - 0.03125) < 1e-12)

transfer <- function(freq) {
  z <- exp(-2i * pi * freq / fs)
  (b[1] + b[2] * z + b[3] * z^2) /
    (a[1] + a[2] * z + a[3] * z^2)
}
H_ref <- transfer(c(730.0, 2400.0))
stopifnot(abs(20 * log10(Mod(H_ref[1]))) < 0.2) # One-pass ±0.2 dB.
stopifnot(Mod(H_ref[2]) < 1e-10)
```

:::

The wanted-tone limits are deliberately different for these coefficient
choices: Python accepts a one-pass gain between $-0.01$ and $+0.01$ dB,
while R accepts $-0.2$ to $+0.2$ dB. At 730 Hz the calculated one-pass
responses are approximately $-0.00051$ dB and $+0.155$ dB respectively.
The ideal forward/reverse interior magnitude is $|H|^2$, so its amplitude
gain in dB is twice the one-pass value: about $-0.0010$ dB and $+0.309$ dB.
The corresponding limits are $\pm0.02$ dB and $\pm0.4$ dB. The R filter
therefore amplifies this tone; a measurement requiring tighter amplitude
calibration must normalise or compensate its response, and recheck both the
notch and the chosen passband. These ideal interior values do not describe the
startup and end transients of either finite-record implementation.

The Python reference warms the causal filter with three seconds of preceding signal and measures its fourth second; it does not initialise the filter to an exact analytical sinusoidal state. For this notch, that warm-up makes the residual startup negligible at the $10^{-10}$ gain tolerance. The R reference checks the transfer function but does not fit a time-domain sinusoid. Verify settling again if you change quality factor or pole radius. The notch assertion applies at exactly 2.4 kHz; detuning by a few hertz can greatly weaken attenuation. A production specification should test the allowed interference-frequency range rather than promise this exact-frequency result for a drifting source.

The causal batch/stream assertions above use identical initial states and compare final states as well as samples. Together with the deterministic power and response assertions, they catch block-boundary errors, normalisation mistakes, wrong coefficient signs, and confusing forward-backward filtering with a causal pass. They do not certify analogue alias rejection, fixed-point arithmetic, or runtime deadlines: those need measurements of the corresponding acquisition chain and deployed path. Reference identities provide a precise starting point for those checks, rather than an attractive spectrum standing in for an acceptance criterion.

```{=latex}
\newpage
```

## Reference Appendix

Use this section when implementing or reviewing a pipeline. The main chapters explain the ideas; these tables and checklists collect the details most often omitted in practice.

### Complex Arithmetic Without Mysticism

Write a complex number as $z=a+jb$, where $j^2=-1$. Its conjugate is $z^*=a-jb$, magnitude is $|z|=\sqrt{a^2+b^2}$, and phase is $\arg z$. The product of two complex numbers multiplies magnitudes and adds phases. Euler's identity,
$$
e^{j\theta}=\cos\theta+j\sin\theta,
$$

turns sinusoidal algebra into multiplication. The real part of $Ae^{j\theta}$ is a cosine with amplitude $|A|$ and phase $\arg A+\theta$.

Complex conjugation in a transform is not optional notation. For complex data, the energy is $|x[n]|^2=x[n]x^*[n]$, not $x[n]^2$. Here inner products conjugate the first argument, and correlation conjugates the template. Accidentally using a transpose instead of a conjugate transpose produces wrong power and often wrong negative-frequency behaviour.

### Decibels and Reference Quantities

For a power or power-like ratio,
$$
L_{\mathrm{dB}}=10\log_{10}\frac{P}{P_0}.
$$

For an amplitude ratio when power is proportional to amplitude squared,
$$
L_{\mathrm{dB}}=20\log_{10}\frac{A}{A_0}.
$$

The denominator is part of the measurement. “−60 dB” needs a reference: full scale, a carrier, 1 volt RMS, 1 g RMS, or the noise floor. A filter amplitude ratio of 0.001 gives a power ratio of $10^{-6}$; both are -60 dB when the appropriate $20\log_{10}$ and $10\log_{10}$ formulas are used. Applying $20\log_{10}$ to the power ratio incorrectly gives -120 dB.

For a real zero-mean sinusoid on an interior bin of an unpadded rectangular record, combine the magnitudes of its conjugate coefficients to get the peak. The mean of the squared cosine over the record is $1/2$. Hence
$$
\begin{aligned}
A_{\mathrm{peak}}&=\frac{2|X[k]|}{N},\\
A_{\mathrm{RMS}}&=\frac{A_{\mathrm{peak}}}{\sqrt{2}},\\
A_{\mathrm{RMS}}^2&=\frac12\left(\frac{2|X[k]|}{N}\right)^2
=\frac{2|X[k]|^2}{N^2}.
\end{aligned}
$$

Equivalently, double the single-bin power $|X[k]|^2/N^2$ once. Squaring the doubled peak amplitude without converting to RMS overstates power by $10\log_{10}2\approx3.01$ dB. Doubling that result again raises the error to 6.02 dB. DC and an even-length Nyquist bin have no separate partner.

### Frequency Units

For a 2 kHz tone sampled at $f_s=8$ kHz, the following quantities describe the same oscillation.
$$
\begin{aligned}
f&=2{,}000\,\mathrm{Hz},\\
\Omega&=2\pi f=4{,}000\pi\,\mathrm{rad/s},\\
\omega&=\frac{2\pi f}{f_s}=\frac{\pi}{2}\,\mathrm{rad/sample},\\
\nu&=\frac{f}{f_s}=0.25\,\mathrm{cycles/sample}.
\end{aligned}
$$

The digital frequency response is periodic in $\omega$ with period $2\pi$ and in $\nu$ with period 1. A cutoff in hertz fixes a physical frequency. To turn it into a digital angle you also need the sample rate. A normalised cutoff of 0.2 in a library may mean 0.2 times the Nyquist frequency, 0.2 cycles/sample, or radians/sample depending on the API. Prefer passing `fs=` where supported and label all plots.

### Converting Ripple and Attenuation to Linear Values

Call the tolerance about unity $\pm G_p$ dB. Its linear bounds are $10^{-G_p/20}$ and $10^{G_p/20}$. These bounds are reciprocal, so their distances from one differ. In the 48 kHz design, $G_p=0.05$ dB permits a span of at most 0.10 dB.

Keep $R_p$ for the peak-to-peak span in decibels. If a design method asks for **symmetric linear** bounds $1-\delta_p$ and $1+\delta_p$, solve $20\log_{10}((1+\delta_p)/(1-\delta_p))=R_p$ to obtain
$$
\delta_p=\frac{1-10^{-\frac{R_p}{20}}}{1+10^{-\frac{R_p}{20}}}
$$

under that symmetric linear-ripple parameterisation. For $R_p=0.10$ dB peak-to-peak, $\delta_p\approx0.005756$. Those symmetric linear bounds correspond to approximately $-0.050144$ to $+0.049856$ dB: they pass the 0.10 dB span but miss the chapter 7 lower level bound of $-0.05$ dB. To satisfy both level bounds with symmetric linear deviations, require $\delta_p\leq 0.00573993$ approximately. This also differs from a $\pm0.10$ dB tolerance about unity. If stopband attenuation must be at least $A_s$ dB relative to unity gain, the maximum linear stopband magnitude is
$$
\delta_s=10^{-\frac{A_s}{20}}.
$$

The exact order formula depends on the filter family and frequency transformation, but the design process always compares a desired response to an achieved response in a specified norm. Convert dB constraints carefully; a 6 dB amplitude error is roughly a factor of two, while a 6 dB power error is also roughly a factor of four in power.

### FIR Order Intuition

For a windowed-sinc FIR, order grows approximately inversely with normalised transition width. If the sample rate doubles while the physical transition width stays fixed, the normalised transition narrows and the required number of taps rises. This is why multirate systems often filter after an early rate reduction when the signal band permits it.

Kaiser-window estimates commonly take the form
$$
M\approx\frac{A-8}{2.285\,\Delta\omega},
$$

where $M$ is the order (one less than the tap count), $A$ is desired attenuation in dB and $\Delta\omega$ is transition width in radians/sample. For a 2 kHz transition at 48 kHz, $\Delta\omega=2\pi(2/48)=\pi/12$. With $A=80$ dB the estimate gives $M\approx120.4$. Rounding up gives order 121, or 122 taps. If an odd length is required, try 123 taps. Neither choice guarantees the specification. Evaluate `freqz` on a sufficiently dense grid and measure the actual extrema. A coarse grid can miss a narrow ripple peak and falsely certify a filter.

### IIR Order and Warp Checks

An analogue prototype order function usually works with prewarped passband and stopband frequencies. The resulting digital response must still be measured after the bilinear transform. At low normalised frequencies the tangent mapping is nearly linear; near Nyquist it is strongly warped. A design that looks correct in an analogue frequency table can miss its digital edge if the conversion is applied incorrectly.

Always check:

1. the prototype's frequency units;
2. whether the API expects a half-cycle-normalised cutoff or hertz;
3. whether prewarping is internal or must be supplied;
4. coefficient ordering and feedback sign convention;
5. pole radii after quantisation;
6. response, delay, and impulse/step behaviour at the deployed sample rate.

### Filter Diagnostics

Use several diagnostics because no one view catches every problem:

- `freqz` or an equivalent dense response for magnitude and phase;
- unwrapped phase and group delay for timing distortion;
- an impulse response for coefficient order and stability;
- a step response for overshoot and settling;
- a logarithmic swept sine for audible or measurable passband/stopband defects;
- white-noise PSD before and after filtering for the $|H|^2$ relationship;
- pole-zero geometry for resonances and minimum-phase claims;
- max internal state under full-scale and crest-factor-heavy signals.

The diagnostics should be run on the exact coefficient format and exact structure used in production. A floating-point transfer function is not a substitute for a fixed-point cascade test.

Before publishing a spectrum, record:

1. sample rate and physical input units;
2. record duration and number of samples;
3. whether the mean or trend was removed;
4. window type and coherent-gain or power correction;
5. FFT length and whether zero-padding was used;
6. one-sided/two-sided convention;
7. amplitude, RMS, power, PSD, or amplitude-density units;
8. segment length, overlap, and averaging method;
9. treatment of DC and Nyquist bins;
10. uncertainty or an explanation of estimator variability.

Before changing the sample rate, record:

1. the original and target rates;
2. the desired retained band;
3. the required alias/image attenuation;
4. transition bands at the intermediate rate;
5. passband gain and allowable ripple;
6. group delay and boundary policy;
7. whether the conversion must be causal and streaming;
8. the rational ratio or clock-tracking strategy;
9. output-length and timestamp convention;
10. a swept-tone test near every relevant edge.

The checklists are intentionally mundane. Most production DSP failures are not failures to derive a Fourier transform; they are undocumented assumptions about units, boundaries, state, or calibration.

## Further Reading and Resources

The following references cover the subject more fully and provide the derivations behind the shortcuts used here.

- [MIT OpenCourseWare: Digital Signal Processing, RES.6-008](https://ocw.mit.edu/courses/res-6-008-digital-signal-processing-spring-2011/) — a compact graduate-level sequence covering discrete-time systems, convolution, the $z$-transform, the DFT, filter design, and the FFT.
- [MIT OpenCourseWare: Signals and Systems, 6.003](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/) — useful foundations for continuous-time Fourier analysis, sampling, modulation, and the relationship between continuous and discrete representations.
- [Oppenheim, Schafer, and Buck, *Discrete-Time Signal Processing*, second edition](https://ocw.mit.edu/courses/res-6-dtsp-discrete-time-signal-processing/resources/mitres_6-dtsp_s26_secondedition_pdf/) — the main reference for classical discrete-time DSP.
- [Smith, *The Scientist and Engineer's Guide to Digital Signal Processing*](https://dspguide.com/) — an accessible companion for intuition and practical examples; use a formal text for proofs and exact specifications.
- [Smith, *Spectral Audio Signal Processing*](https://dsprelated.com/freebooks/sasp/) — especially useful for windows, spectral measurement, and STFT analysis/synthesis.
- [Cooley and Tukey, “An algorithm for the machine calculation of complex Fourier series”](https://doi.org/10.1090/S0025-5718-1965-0178586-1) — the classic FFT paper. The FFT computes the DFT; it does not define a new transform.
- [Parks and McClellan, “Chebyshev approximation for nonrecursive digital filters with linear phase”](https://doi.org/10.1109/TCT.1972.1083419) — original reference for equiripple linear-phase FIR design.
- [Vaidyanathan, “Multirate digital filters, filter banks, polyphase networks, and applications”](https://authors.library.caltech.edu/records/x720m-mr760) — a substantial tutorial on multirate structures and filter banks.
- [NumPy FFT reference](https://numpy.org/doc/stable/reference/routines.fft.html) — array conventions, real transforms, frequency helpers, and normalisation.
- [SciPy signal reference](https://docs.scipy.org/doc/scipy/reference/signal.html) — filter design, filtering, resampling, spectral analysis, and analytic-signal routines.
- [Welch, “The use of fast Fourier transform for the estimation of power spectra”](https://doi.org/10.1109/TAU.1967.1161901) — original reference for the averaged modified-periodogram method.

The durable habit to take from DSP is simple: model the signal chain, write down the transform convention, and verify the result against an identity or a controlled experiment. The mathematics gives you the relationships; the engineering work is making sure the conditions for those relationships are actually true.
