# Digital Signal Processing: Calibration and Worked Mathematics

- Issue and milestone: #1146 (calibration and signal-processing assumptions) and #1147 (worked maths, figures and narrow screens). One revision connects the corrected calculations to their presentation.
- Brief revision: dsp-calibration-2027-01-01-v1
- Source revision: 310440ebf18d2be3851a777a0696ae0fc1b794c5
- Tracked path: primer_digital_signal_processing/primer_digital_signal_processing.brief.md
- Reader: Project owner following the existing signals and systems introduction.
- Prerequisites: Algebra, functions, complex numbers, elementary calculus, vectors and matrices, with introductory probability helpful for noise.
- Problem and motivation: A convincing spectrum can conceal lost information, miscalibration or an unusable filter.
- Intended outcome: Calculate, implement and challenge a measurement, including conditions under which it fails.
- Scope: The complete published signal chain, its estimation and applications branches and the supporting reference material.
- Exclusions: Specialist domain courses, exhaustive proofs and physical hardware qualification.
- Proposed dependency-led route: Signal properties lead to transforms and acquisition, then finite records, filters, implementation, inference and validation.
- Teaching-case contract: The Worked-Case Trace below gives cases, limits, modes and evidence.
- Core-concept depth matrix: The matrix in this brief assigns the stable route and concept identifiers.
- Route classification and teaching spines: The primary chain follows a vibration measurement. The inference and applications alternatives teach cancellation and local spectra with reconstruction. The appendix and reading list provide reference-only lookup.
- Decision owner: the coordinating session, 1 January 2027, under delegated authority. Retain the reader, tiers and concept IDs of the adopted plan. No scope reduction.

## Evidence and Reader Promise

The starting checkout at `fccb370f1d8fc0d3db6406c869ec2d2ac35b6791` carries the source and four rendered editions from `310440ebf18d2be3851a777a0696ae0fc1b794c5`, the prior brief at `99b2122e4736b4daa7e8346a80a1c4fe39dd3605` and the audit at `f43768397e97dac0ccc509bedb76d775bd280917`. That audit covers the original fixtures. The subsequent whole-primer diagnostic found failure on changed inputs, unclear limits and presentation problems. The issues record the specific counterexamples and affected pages.

The introduction assumes no electrical engineering training. Algebra and complex numbers support the sums and phases. Calculus connects phase and group delay. Vectors and matrices support projection and regularisation. Introduce the probability tail before the first numerical threshold. Keep the synthetic measurement problem and use direct substitutions to show where a result ceases to transfer.

At 50.25 Hz the tone lands on a padded grid point. A small contribution from the offset and conjugate image changes the observed peak. At 1 Hz the offset contribution is large. Show the difference between the bin estimate and recovery under a known-frequency model, alongside the 50 and 52 Hz controls. Retain the odd-grid, energy, filter deadline, rate and named-band controls. Test which aliases enter the retained band, how much input a block needs, which window loses samples and when the analytic magnitude represents an AM envelope. Compare span and level limits on the same response.

Use the four-point DFT as the standard for showing the calculation. Give each system test its own name, compare sequences and tails in aligned columns and separate each lag score. Bring phase slope and the continuous impulse forward. Combine repeated examples when they answer the same question. Test the figure labels at actual size, preserve published fragments and compare new page breaks with the old ones. Recheck full expressions at 390 px in both HTML renderers, including the final factor of the convolution.

## Outline and Teaching Decisions

Keep the existing order and the early notation lookup. Each section needs a reason to follow the preceding one.

| Section after the introduction | Relationship of the children and reason for the boundary |
|---|---|
| Signals, Systems, and Convolution | Signal operations and system properties justify impulse decomposition. Sliding sums, correlation, recurrences and stability distinguish response, comparison and feedback. |
| Fourier Representations and Frequency Response | Eigenfunctions explain the discrete transform. Continuous representations, shifts and differentiation connect physical and discrete units before testing a moving average. |
| Sampling, Reconstruction, and Acquisition Limits | Replication and reconstruction motivate the sampling condition and alias example. Quantisation and jitter describe different errors even at a valid rate. |
| The DFT, FFT, and Fast Convolution | Orthogonality leads to coefficients, calibration, energy and windowing. Cost and radix decomposition lead to fast convolution, numerical limits and operator interpretations. Finite records need their own treatment. |
| The Z-Transform, Poles, Zeros, and Stability | Convergence regions distinguish time supports. Transfer functions, recurrences, resonators and inversion connect root locations to behaviour before design. |
| Designing Digital Filters | Symmetry and a test specification constrain FIR and IIR choices. Windows, approximation criteria, delay, prototypes and notch placement turn requirements into candidate responses. |
| Implementing Filters | Structures and state precede finite precision, offline processing and deadlines. Fixed-point, memory, block and summation choices test whether a design survives execution. |
| Sampling-Rate Conversion and Filter Banks | Integer changes combine into rational and multistage conversions. Multiple branches must recombine without unwanted aliases. |
| Random Signals and Spectral Measurement | Realisations, density and bandwidth motivate periodogram and Welch estimates. Alternatives and coherence address model choice and joint variation. |
| Estimation, Detection, and Inverse Problems | Wiener and matched filters exploit different knowledge. Deconvolution, adaptation, identification and regularisation address noise and uncertain systems. |
| Applications | Separate nonlinear products from aliases, then use local Fourier analysis, analytic and modulated signals and spatial sampling to test the limits of a single stationary spectrum. |
| Building and Verifying a DSP Pipeline | Requirements, method selection, error budgets and invariants prepare the controlled vibration example. Signal generation, rejection, integration, comparison and causal validation have distinct checks. |
| Reference Appendix | Preserve separate entry points for complex arithmetic, levels, units, ripple, order, warping and diagnostics. Readers can use them while implementing a test. |
| Further Reading and Resources | Annotate deeper theory and library conventions separately from the practical lookup material. |

The primary route follows the physical chain from the opening through the verification case. Estimation and applications are taught alternatives. The appendix and reading list support lookup. Calculations needed for decisions in the main route remain there.

## Core-concept depth matrix

| route_id | route tier | concept_id | concept | reader action | mechanism or reasoning | significance | teaching device | worked evidence | interpretation | limitations | downstream use | Evidence/source plan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| chain | primary | response | Signals and systems | Predict output and lag | Decompose into shifted impulses and compare conjugated templates | Distinguish filtering from similarity | Sequence comparison and sliding sum | Superposition, offset, tail and lag sign | Align the peak | Linearity, time invariance and initial state | Response and detection | Direct sums and MIT signals material |
| chain | primary | frequency | Fourier coordinates | Convert frequency and find gain | Exponentials factor out of convolution | Link phase to timing | Derivation and null | Pure delay and moving average | A zero rejects a tone | Phase slope away from zeros | Sampling and filtering | Geometric sum and substitution |
| chain | primary | acquisition | Sampling and acquisition | Budget aliases, level and clock errors | Spectrum copies, amplitude cells and slope error | Identify irreversible loss | Alias figure and signed-error table | 3 and 7 kHz, quantiser and jitter | Choose headroom and timing | Band limit, overload and small error | Instrument specification | Cosine equality, cell differences and slope |
| chain | primary | bins | DFT measurement | Recover amplitude, phase and energy | Orthogonality, conjugate pairing and window weighting | Distinguish interpolation from resolving power | Four-point calculation and leakage plot | Four calibration tones and two grid parities | Separate bin estimate from fitted amplitude | Offset, image overlap and model assumptions | PSD and regression tests | Parseval and NumPy examples |
| chain | primary | fast | FFT and fast convolution | Split a transform and pad a product | Butterfly reuse and periodic indexing | Avoid time wrap | Decomposition and counterexample | Circular versus linear output | Choose transform length | Numerical error and memory | Block processing | Direct convolution comparison |
| chain | primary | roots | Transform and stability | Infer support, decay and inverse feasibility | Region of convergence and root geometry | Avoid an unstable realisation | Pole and resonator | One recurrence with different supports | Test unit-circle inclusion | Causality and minimum phase | Filter choice | Geometric series and root magnitudes |
| chain | primary | design | Frequency and transient specifications | Select and verify a filter | Symmetry, approximation and frequency warping | Reject an otherwise attractive design | Specification with edge checks | 48 kHz FIR, ripple and settling | Compare delay and startup separately | Grid resolution and precision | Production acceptance | Response, step and changed tap count |
| chain | primary | deployment | Realisation | Carry state and budget latency | Recurrences, rounding and block deadlines | Prevent boundary errors and overflow | Streaming comparison | Split causal filter record | Require matching samples and final state | Offline phase and finite precision | Live implementation | Batch invariant and overlap-save sample count |
| chain | primary | rate | Rate conversion and banks | Choose grid and anti-alias protection | Interpolation, decimation and branch combination | Preserve the wanted band | Rational conversion and alias cancellation | Changed output rate | Recompute count and spacing | Transition width, gain and edges | Multistage implementation | Sample times and spectrum replicas |
| chain | primary | density | Random signals and PSD | Estimate and integrate band power | Window energy, averaging and cross-spectra | Separate a density from a tone | Welch and coherence comparisons | Bin sum in squared units | Interpret smoothing and common variation | Stationarity, leakage and variance | Vibration measurements | Parseval, Welch example and units |
| chain | primary | validation | Pipeline verification | Compare measured and deterministic rejection | Independent identities and controlled perturbations | Separate failure causes | Vibration chain in two languages | Named bands, notch and causal controls | Qualify passband and stopband claims | Drift, noise and startup | Deployment decision | Analytic tone powers and response checks |
| inference | alternative | projection | Wiener and matched filtering | Compute a template score and account for noise | Conjugate first, then weight by inverse covariance | Preserve complex phase and distinguish objectives | Complex counterexample and noise model | Identity covariance and changed colour | Interpret score versus estimate | Positive definiteness and model error | Detection | Hand products, whitening identity and lag convention |
| inference | alternative | recovery | Inversion and identification | Decide when to regularise | Weak response amplifies noise | Balance bias and variance | Spectral and matrix forms | Small-gain comparison | Identify unresolved directions | Excitation and boundary assumptions | Stable reconstruction | Scalar substitution and normal equations |
| inference | alternative | adaptation | Adaptive cancellation | Test a step size | First and second moments follow different recurrences | Prevent noisy adaptation | Scalar LMS | First two means and first residual | Interpret ensemble power | Gaussian moments and independent input | Choose reference and step | Direct expectation and changed step |
| applications | alternative | products | Nonlinear products | Predict new frequencies and levels | Expand a two-tone square | Distinguish distortion from folding | Dimensional calculation | Sum and difference tones | Locate an in-band spur | Model order and headroom | Front-end diagnosis | Trigonometric identities |
| applications | alternative | frames | Local spectra and synthesis | Choose a window and reconstruct | Time localisation and overlapping weights | Resolve a burst without amplitude modulation | STFT plot and overlap sums | Short and long windows, Hann phases | Divide by local weight | Zero coverage and edges | Modified spectra | Direct window products and paired reconstruction |
| applications | alternative | complex | Analytic and modulated signals | Interpret envelope, shift and image | Quadrature and spectral translation | Separate mirrored bands | Chirp, mixer and imbalance | AM envelope and both mixer outputs | Identify misleading phase or mirror | Zeros, bandwidth and imbalance | Demodulation | Complex exponentials and sidebands |
| applications | alternative | spatial | Spatial filtering | Predict image smoothing and aliasing | Neighbourhood sum and sampling lattice | Generalise frequencies to space | Kernel and sampling example | Spatial oscillation before reduction | Select prefilter | Boundary and orientation | Image resampling | Finite sum and spatial alias pair |
| lookup | reference-only | units | Conversion and diagnostic aids | Look up level, order and test conventions | Ratios, units and checklist | Prevent unit mistakes | Reference appendix | RMS and ripple | Compare like quantities | Order estimates need verification | Recheck a design | Algebraic back-conversion |
| lookup | reference-only | sources | Further study | Locate a derivation or API | Annotated reading by task | Follow specialist detail | Text and documentation links | Transform convention lookup | Select relevant reference | Scope of each source | Further study | Check annotations against topics |

## Worked-Case Trace

These are synthetic teaching cases. For the chain, vibration is the controlled end-to-end case because it exposes scale, causal state and rejection together. Introductory hand examples isolate earlier operations. For inference, adaptation carries a reference measurement through cancellation. For applications, frame reconstruction tests what a displayed local spectrum leaves implicit. The distinct estimation, modulation and image decisions also require local comparisons in their own rows. No hardware measurement is claimed. The following trace completes the teaching-case contract for this issue.

| route_id | stage | case input or prior result | decision, operation, or observed result | output handed onwards | stage mode | planned evidence or check |
|---|---|---|---|---|---|---|
| chain | Input | 12 kHz sampling and eight seconds | Add 730 Hz, 2.4 kHz and noise | Two seeded records | illustrative | Check sample count and noise assumptions |
| chain | Transformation | Mixed records | Design each language's notch and filter | Offline output | illustrative | Compare one-pass and squared gain |
| chain | Representation | Before and after | Form Welch densities | Frequency and power arrays | illustrative | Check bin spacing and units |
| chain | Operation | Named frequency bands | Integrate identical bins | Two power changes | illustrative | Perturb interference frequency |
| chain | Interpretation | Changes and unfiltered tones | Check deterministic powers separately | Reference 0.35125 | illustrative | Orthogonality and independent sums |
| chain | Boundary | Offline result | Test mismatched state or detuning | Invalid live comparison | illustrative | Identify startup and drift |
| chain | Re-evaluation | Same initial state and causal coefficients | Pass state across blocks | Comparable samples and state | illustrative | Batch comparison and warm-up |
| inference | Input | Wanted signal and observed interference | Assume independent samples | Scalar reference and mixture | illustrative | State which moments exist |
| inference | Transformation | Reference and mixture | Subtract weighted estimate | Prediction error | illustrative | Expand cost |
| inference | Representation | Weight error | Form first and second moments | Two recurrences | illustrative | Gaussian fourth moment |
| inference | Operation | Start at zero with variance four | Substitute step 0.1 | Means and residual powers | illustrative | First two steps |
| inference | Interpretation | Frozen and random coefficients | Compare residuals | Variance penalty | illustrative | Compare against 1.44 |
| inference | Boundary | Larger step | Check both multipliers | Mean alone can mislead | illustrative | Change step to 0.2 |
| inference | Re-evaluation | Unstable second moment | Reduce step | Bounded second moment | illustrative | Return to 0.1 |
| applications | Input | 500 and 600 Hz burst | Choose time or frequency emphasis | Two window lengths | illustrative | Compare time spans |
| applications | Transformation | Windowed samples | Transform frames | Local coefficients | illustrative | Verify spacing |
| applications | Representation | Local coefficients | Compare peaks across frames | Spectrogram interpretation | illustrative | Inspect plotted burst |
| applications | Operation | Unmodified frames | Invert and combine weights | Local reconstruction factor | illustrative | Calculate Hann overlap |
| applications | Interpretation | Varying factor | Predict amplitude modulation | Scaling needed | illustrative | Check phase extrema |
| applications | Boundary | Zero product sum | Check analysis coverage | Change synthesis or identify lost data | illustrative | Compare mismatched and matching windows |
| applications | Re-evaluation | Supported samples | Normalise and handle edges | Round-trip comparison | illustrative | Paired overlap test |

## Scope, Code and Review Plan

The alternative routes preserve the promised detection, adaptation, time-frequency, complex and image tasks. They displace specialist derivations already excluded in the introduction. Distinguish an input distortion product from a sampled alias, an adaptive coefficient from a deterministic filter, and an image boundary from a one-dimensional record end. Each requires distinct evidence. Keep the figures for aliases, leakage and burst resolution. Use a table for signed errors and aligned substitutions for level, timing and moment calculations. A plot would obscure the exact sign or units in those cases. Expand conventions, changed-input reasoning and transitions wherever the reader cannot infer the next operation, particularly for response, frequency, acquisition, projection, design, adaptation, products and frames. No unresolved scope conflicts or retired IDs.

Retain all 15 Python/R pairs as illustrative listings, including the shared workflow. Pair and inspect each by its opening line in the checkpoint. Challenge alias rate, bin parity, tone gain, tap count, cutoff, block boundary, output rate, PSD scaling, overlap weight, tone frequency, filter centre, integration width, band order, causal split and deterministic amplitude respectively. Keep the physical record or reference identity fixed where appropriate. These are vector, scalar and state calculations suited to direct NumPy, SciPy and base R operations. Check whitespace, comments, decisions and invariants in both languages. The separate executable `fft-parseval-python` in `examples/fft_parseval.py` tests energy and symmetry on a fixed real vector. It does not execute the published snippets. Run that manifest and separately exercise published cases in pinned runtimes.

The independent reviewer must inventory actions from the whole issue, brief and source, map them to the IDs, change inputs, seek counterexamples and record enabling passages, operation, answer and limit or blocking gap. Review every outline boundary and case hand-off separately. A list of names cannot support a decision. Check all source passages, inspect the risk-selected derivations against explicit algebra and the existing subject references, and separate that judgement from the build. Run the specialist full build, check all editions, old fragments and paired language groups, and inspect raster pages at changed calculations, captions, surrounding breaks, opening, table and code. Record untested behaviour. An unreviewed taught action, unsupported step or missing output blocks readiness.

The coordinating session owns integration and the brief. Requested for bounded corrections, graphics and rendering diagnosis are `gpt-6.1-terra` at high effort, with independent review by `gpt-6.3-astra` at high effort for the whole argument and changed inputs. The latter is also the recommended setting for substantial teaching design. Actual settings are unobserved. Refer unresolved mathematical conflicts to the coordinating session. Escalate a disputed calculation to independent derivation before accepting it. No author can clear the formal review.
