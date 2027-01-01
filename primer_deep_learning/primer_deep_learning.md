# Deep Learning and Generative AI: A Technical Primer

## Introduction

Deep learning is everywhere, and the explanations of it split into two unhelpful camps. The first treats neural networks as magic black boxes: you feed in data, gradient descent does something mysterious, and out comes a model that recognises faces or writes essays. This is comforting but useless — you cannot debug a black box, you cannot reason about when it will fail, and you certainly cannot build one. The second camp is the primary literature: dense academic papers that assume you already live in this world, written for reviewers rather than learners, with the load-bearing intuition compressed into a single sentence between two pages of notation.

This primer sits in the middle. The goal is mathematically explicit foundations built up from what you already know, with the assumptions and limits of advanced results made clear. You are not starting from zero — you know classical machine learning. You have trained models with gradient descent, you have fought overfitting with regularisation, you understand the bias-variance tradeoff in your bones, and you can explain why an SVM finds a maximum-margin separator. What you have not done is work with neural networks. So this primer does not re-explain what a loss function is or why you split data into train and validation sets. It explains the things that are genuinely new: what backpropagation actually computes, why depth buys you something width does not, why a transformer pays attention, and how a diffusion model turns noise into an image.

The promise is that you will finish able to reason about deep learning the way you already reason about classical ML — not as a believer in magic, but as someone who knows the failure modes, the design choices, and the mathematics underneath.

### What This Covers

This is a deep reference, not a tutorial. It covers neural network fundamentals — the perceptron, the multilayer perceptron, activation functions, the forward pass, and the training machinery of backpropagation and optimisation. From there it builds up the major architectures: convolutional networks (CNNs) for spatial data, recurrent networks (RNNs) for sequences, and the attention mechanism and transformers for contextual representations. It covers large language models (LLMs) as the most visible product of that architecture. On the generative side it covers variational autoencoders (VAEs), generative adversarial networks (GANs), and diffusion models — three different answers to the question of how a network learns to produce new data rather than label existing data. It closes with the practical frameworks (PyTorch, JAX, TensorFlow) that turn all of this into running code.

The whole thing is designed for a reader who knows classical ML and wants the next layer down: the equations, the intuitions, and the reasons each design choice exists.

### What This Is Not

This is not a guide to training models from scratch on novel research problems. Reproducing a frontier result is its own discipline involving data pipelines, hyperparameter searches, and a great deal of patience; this primer gives you the conceptual foundation, not the lab notebook. It is also not a replacement for reading the primary papers. When something here matters to your work, the original paper will have details and caveats this document omits by design — read it. This primer does not cover classical ML; it assumes you already have it, and it leans on that assumption constantly. And it does not cover hardware engineering, distributed training infrastructure, or model serving at scale. Those are real and large topics, but they are about running deep learning systems in production, not about understanding what the systems are.

### Notation

The table collects the symbols used repeatedly in the derivations; local definitions still appear where a new equation introduces a variable.

| Symbol | Meaning | First Use |
|---|---|---|
| $\mathbf{x}$ | Input or feature vector | Perceptron |
| $\mathbf{w}$ | Weight vector | Perceptron |
| $b$ | Bias parameter | Perceptron |
| $\sigma$ | Activation function | Perceptron |
| $\mathcal{L}$ | Loss function | Loss Functions |
| $\nabla \mathcal{L}$ | Gradient of the loss | Gradient Descent Variants |
| $\eta$ | Learning rate | Gradient Descent Variants |
| $\varepsilon$ | Small positive numerical-stability constant | RMSProp |
| $\mathbf{W}$ | Weight matrix | Activation Functions |
| $\mathbf{K}$ | Convolution kernel, later a key matrix | The Convolution Operation |
| $\mathbf{Q}, \mathbf{V}$ | Query and value matrices | Scaled Dot-Product Attention |
| $\top$ | Matrix or vector transpose | Perceptron |
| $\mathbf{x}_t$ | Sequence input at step $t$, later a noisy diffusion sample | The RNN Cell |
| $\boldsymbol{\varepsilon}$ | Gaussian noise vector | Variational autoencoders |

### Assumed Background

You should be comfortable with gradient descent — what a gradient is, why a sufficiently small step against a nonzero gradient can reduce a differentiable loss, and what a learning rate does. You should know loss functions (mean squared error, cross-entropy), regularisation (L1, L2, and the intuition for why penalising weights helps), and the overfitting/underfitting distinction along with the tools to diagnose it (cross-validation, train/validation splits). You should have working knowledge of classical models — at minimum decision trees and SVMs — enough to have an opinion about when a linear model is the wrong choice.

On the mathematics, you need linear algebra and calculus at the level of "knows what a matrix multiplication is and what a derivative means". You do not need to remember how to invert a matrix by hand or to recite the proof of the chain rule. You do need to be willing to read an equation slowly. Every piece of notation introduced here is explained the first time it appears.

### How This Guide Is Structured

The arc runs from foundations to frontier. It opens with why deep learning became viable when it did — a question of data, compute, and algorithms rather than raw cleverness. It then builds the multilayer perceptron from the single neuron up, and works through how such a network is trained: backpropagation, the optimisers, and the failure modes that make training hard. With those foundations in place, it moves to the specialised architectures — convolutional, recurrent, attentional — each motivated by the structure of the data it handles. From transformers it steps up to large language models, then turns to the generative families: VAEs, GANs, and diffusion. It closes on the frameworks and the practical concerns of building real systems. Each section assumes the ones before it, so the vanishing-gradient problem defined while discussing training is the same one that explains why recurrent networks struggle with long sequences.

The Further Reading section links to primary papers for details and limitations beyond this primer.

*Verified against primary sources for the ImageNet results in §2, the initialisation and normalisation methods in §4, the spatial comparisons in §5, and the selected architectures, objectives, and framework APIs in §§7–12; unverified claims are flagged inline.*

## Why Deep Learning Now

Why did deep networks become competitive on large image benchmarks around 2012? The underlying ideas, including backpropagation and convolution, had been available for years. Consider three things a team would need to train and compare these models on a useful scale — labelled examples, enough computing power to process them, and methods that let gradients reach the early layers.

### Data

A neural network with millions of parameters is a high-capacity model. In classical-ML terms, it sits on the far end of the bias-variance tradeoff: enormous flexibility, and therefore enormous appetite for data. With few examples, such a model can memorise the training set and fail to generalise. Pretraining, regularisation, data augmentation and the task all affect the outcome; parameter count alone does not determine whether a model overfits.

ImageNet illustrates the difference between a collection and a benchmark. The [2009 ImageNet paper](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf) describes an ambition to cover much of WordNet, a resource that groups words by meaning. The collection then held about 3.2 million images in 5,247 such groups, or *synsets*. The later [ImageNet Large Scale Visual Recognition Challenge](https://arxiv.org/abs/1409.0575) (ILSVRC) used a classification subset with about 1.2 million training images in 1,000 categories. That gave teams both enough examples to fit large models and a shared test on which to compare them.

Useful products can generate data or feedback for later training, but more interaction alone does not establish that one organisation has a better model. The value of additional data depends on its quality, coverage, permitted use, and relationship to the task. Compare models on a held-out evaluation that reflects the intended use rather than inferring performance from the number of users.

### Compute

Training a deep network is, computationally, an enormous pile of matrix multiplications. The forward pass multiplies inputs by weight matrices layer after layer; the backward pass multiplies gradients by transposed weight matrices on the way back. CPUs also parallelise matrix operations across cores and vector units; for example, [Intel's matrix multiplication tutorial](https://www.intel.com/content/www/us/en/docs/onemkl/tutorial-c/2025-0/measuring-effect-of-threading-on-dgemm.html) measures the effect of CPU threading. The performance of a particular workload depends on the processor, implementation, and matrix sizes.

Graphics processing units (GPUs) turned out to be accidentally perfect for the job. A GPU was designed to render pixels, and rendering is itself matrix math — transforming millions of vertices and shading millions of pixels, all independently and in parallel. To do this, a GPU packs thousands of small arithmetic units that all run at once. A matrix multiplication is the ideal workload for that architecture: every entry of the output matrix is an independent dot product, so thousands of them can be computed simultaneously. Both CPUs and GPUs can work on many entries at once, but GPUs devote substantial hardware and memory bandwidth to parallel numerical work. Their advantage varies with the workload, implementation, and hardware; small or transfer-bound operations need not benefit in the same way as large matrix operations.

The moment this became undeniable was AlexNet in 2012, which was trained on two consumer NVIDIA GTX 580 cards. That a pair of gaming GPUs could train a network that crushed the competition was the proof of concept that reorganised the field's relationship with hardware. Since then the specialisation has gone further: Google's Tensor Processing Units (TPUs) are custom chips built specifically for the matrix multiplications and additions that dominate deep learning, stripping away the general-purpose machinery a GPU still carries.

Training compute is measured in floating-point operations (FLOPs). Multiplying an $m \times n$ matrix by an $n \times p$ matrix costs roughly $2mnp$ FLOPs, counting a multiply and an add for each inner-product term. For scale, suppose a training step costs $10^{12}$ FLOPs. A million steps then cost $10^{18}$ FLOPs. If both the work per step and the number of steps grow a thousandfold, that becomes $10^{24}$ FLOPs. These are illustrative budgets. Elapsed time also depends on how quickly the hardware can move data and execute those operations.

### Algorithms

Data and compute set the stage, but deep networks were still genuinely hard to train, and a cluster of algorithmic fixes — each sounding minor on its own — was collectively what made depth work.

The first was the activation function. Early networks used sigmoid or tanh activations, both of which saturate: push their input far from zero and the output flattens, so the derivative goes to nearly zero. In a deep stack, repeated small activation derivatives can contribute to vanishing gradients, though the full behaviour also depends on the weight matrices and gradient directions. This is the vanishing gradient problem, derived fully in the training section. One useful change was the rectified linear unit, ReLU, defined by $\max(0, z)$. For any positive input its derivative is exactly 1, so it does not squash gradients on their way back. ReLU helped training in many deep networks, alongside suitable initialisation and other design choices; inactive ReLU units and the weight matrices still affect gradient flow.

Dropout randomly switches off some activations at each training step, which can reduce reliance on particular combinations of features. Xavier and He initialisation choose the starting weight scale to control typical signal sizes under assumptions about the inputs and activations. Individual paths can still amplify or suppress a gradient. Batch normalisation uses batch statistics during training and can allow larger learning rates. We will examine when those assumptions hold and what to check when training stalls.

### Why Classical ML Hits a Ceiling

There is a deeper reason all of this matters, and it explains why deep learning did not just speed up classical ML but replaced it on whole categories of problem. Classical models are often competitive on structured, tabular data where the features are already meaningful — income, age, credit score. Many classical pipelines for images, audio and text rely on feature engineering: deciding how to transform raw inputs into a representation suitable for the model.

A classical image classifier does not see an image; it sees whatever features you extract and hand it. So someone has to decide, in advance, what features matter. For decades this meant hand-designed feature extractors — SIFT for keypoints, HOG for gradient orientations — each a clever piece of engineering encoding a human's guess about what makes an image recognisable. The trouble is that this guess is exactly the hard part. The whole point of an image classifier is to learn what distinguishes a cat from a dog, and hand-designed features bake in a fixed, brittle answer before learning even begins. Changes in lighting, angle or scale can expose limitations of a chosen representation, although handcrafted features can themselves be designed for some invariances.

Neural networks dissolve this problem by learning the features. The early layers of a trained vision network discover edge detectors and colour-blob detectors; middle layers compose those into textures and parts; late layers assemble parts into objects. Nobody designs this hierarchy — it emerges from gradient descent on the task. Feature extraction can become part of the model and be learned end-to-end from data; the architecture, training data and augmentation still encode human choices and affect robustness. This is the real shift, and it is why deep learning ate computer vision and natural language processing rather than merely improving them.

### The ImageNet Moment

The [AlexNet paper](https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf) reports a top-five test error of 15.3% for the winning ensemble of seven convolutional networks in ILSVRC 2012. The runner-up scored 26.2%. An error here means that none of the five proposed categories matched the label.

The gap of 10.9 percentage points showed what learned features could achieve on that benchmark with the available data, hardware, and training methods. It does not isolate the effect of any one ingredient. To see how a network learns features, first consider how it combines them to make a prediction.

## Neural Network Fundamentals

Start with a weighted sum and a bias, an affine map. Stacking affine maps alone still gives an affine map. A nonlinear activation between them lets a later layer combine features that earlier layers have already detected. We will follow that composition from a single decision boundary to ten class probabilities. Which predictions the network can represent is one question. How training finds useful weights is the next.

### The Perceptron

The neural network's founding metaphor is the biological neuron. A neuron receives signals from other neurons through its dendrites, sums them up, and if the total exceeds some threshold it fires, sending a signal down its axon to the neurons it connects to. Inputs arrive, they are combined, and a thresholded decision comes out. That is the whole picture, and it maps directly onto a piece of mathematics.

The artificial version — the perceptron — takes an input vector $\mathbf{x}$, weights each component by a corresponding weight, sums them, adds a bias, and passes the result through an activation function. Writing the weights as a vector $\mathbf{w}$ and the bias as a scalar $b$, the pre-activation is

$$z = \mathbf{w}^{\top} \mathbf{x} + b,$$

and the output is $\sigma(z)$ for some activation function $\sigma$. The weights are the strengths of the incoming connections, the bias shifts the threshold, and the activation decides how the summed signal becomes an output. If $\sigma$ is a hard step function — output 1 when $z > 0$ and 0 otherwise — you have the original perceptron, a linear classifier that draws a hyperplane $\mathbf{w}^{\top} \mathbf{x} + b = 0$ through the input space and labels everything on one side positive.

This is also where the perceptron's limitation becomes clear, and it is a limitation you can already name from classical ML: a single perceptron can only separate data that is linearly separable. The classic counterexample is XOR. Take two binary inputs and ask the network to output 1 when exactly one input is 1. Plot the four cases and you find the two positive cases sit on one diagonal and the two negatives on the other — there is no single straight line that puts the positives on one side and the negatives on the other. A single perceptron cannot represent XOR, and this is not a quirk of one toy problem. It is the general fact that one linear boundary is not enough for problems whose structure is not linearly separable. The fix is to stop using one neuron.

### From Perceptron to MLP

Stack neurons into layers and you get a multilayer perceptron (MLP). The input layer is just the input vector. One or more hidden layers each take the previous layer's outputs, apply their own weighted sums and activations, and pass the results forward. The output layer produces the final prediction. Each neuron in a layer connects to every neuron in the next — a "fully connected" or "dense" layer.

Two dimensions describe an MLP's size. Width is the number of neurons in a layer; depth is the number of layers. These are not interchangeable. Depth is composition of functions: each layer applies a transformation to the output of the layer below, so a deep network computes $f^{(L)}(\cdots f^{(2)}(f^{(1)}(\mathbf{x})))$. Composition is what makes depth powerful. A single wide layer can only build features directly from the raw input, but a deep network builds features from features — edges into textures into parts into objects — and this hierarchical composition expresses certain functions exponentially more compactly than a single layer ever could. There are functions a deep network represents with a modest number of neurons that a shallow network would need an astronomically larger width to match. Depth is not just more parameters; it is a qualitatively different way of building representations.

Here is a small MLP — three inputs, one hidden layer of two neurons, one output:

```{.mermaid caption="A fully connected network with three inputs, two hidden neurons and one output."}
graph LR
    subgraph Input["Input Layer"]
        x1["x1"]
        x2["x2"]
        x3["x3"]
    end
    subgraph Hidden["Hidden Layer"]
        h1["h1 = σ(z1)"]
        h2["h2 = σ(z2)"]
    end
    subgraph Output["Output Layer"]
        y["ŷ = σ(z_out)"]
    end
    x1 -- "w11" --> h1
    x2 -- "w12" --> h1
    x3 -- "w13" --> h1
    x1 -- "w21" --> h2
    x2 -- "w22" --> h2
    x3 -- "w23" --> h2
    h1 -- "v1" --> y
    h2 -- "v2" --> y
```

The pre-activations are $z_1 = w_{11}x_1 + w_{12}x_2 + w_{13}x_3 + b_1,$ $z_2 = w_{21}x_1 + w_{22}x_2 + w_{23}x_3 + b_2,$ and $z_{\mathrm{out}} = v_1 h_1 + v_2 h_2 + b_{\mathrm{out}}$.

Every arrow carries a weight, every hidden and output neuron adds a bias and applies an activation, and the signal flows strictly left to right. Read top to bottom and you can see the structure that gives the network its power: the hidden units $h_1$ and $h_2$ are intermediate features the network constructs for itself, and the output combines them. With enough hidden units arranged this way, the XOR problem that defeated a single perceptron becomes trivial — one hidden layer is enough to carve the input space into the regions XOR needs.

### Activation Functions

Write the weights of a layer as a matrix $\mathbf{W}$, one row per unit, and its biases as a vector $\mathbf{b}$. Without a nonlinear activation, two layers give $\mathbf{W}^{(2)}(\mathbf{W}^{(1)}\mathbf{x} + \mathbf{b}^{(1)}) + \mathbf{b}^{(2)}$. The combined weight matrix is $\mathbf{W}^{(2)}\mathbf{W}^{(1)}$ and the combined bias is $\mathbf{W}^{(2)}\mathbf{b}^{(1)} + \mathbf{b}^{(2)}$. We could therefore replace the pair by a single affine layer. Inserting a nonlinear activation $\sigma$ between the layers breaks this equivalence. Its derivative also affects how the network learns.

**Sigmoid.** The classic squashing function,

$$\sigma(z) = \frac{1}{1 + e^{-z}},$$

maps any real input into the open interval $(0, 1)$, with a smooth S-shaped curve that is near 0 for large negative $z$, near 1 for large positive $z$, and passes through $0.5$ at the origin. Its bounded output makes it natural for representing probabilities at the output layer. As a hidden activation it has a fatal flaw: it saturates. When $z$ is large in magnitude the curve flattens, so its derivative is nearly zero. A neuron deep in the flat region passes almost no gradient backward — the first warning sign of the vanishing gradient problem that the training section makes precise.

**Tanh.** The hyperbolic tangent,

$$\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}},$$

is a rescaled sigmoid that outputs values in $(-1, 1)$ instead of $(0, 1)$. Unlike sigmoid, it is centred at zero as a function: $\tanh(0)=0$ and it can produce positive or negative outputs. The actual mean activation depends on the input distribution, so it is not necessarily zero. It is still an S-curve, though, and it still saturates at both extremes, so the vanishing-gradient problem is reduced but not solved.

**ReLU.** The rectified linear unit,

$$\operatorname{ReLU}(z) = \max(0, z),$$

passes positive inputs through with derivative 1. For a negative pre-activation the output and local derivative are zero. If a unit stays negative on the entire training set, its incoming weights and bias get no gradient from that data through this path. With fixed inputs and plain gradient descent on that loss, the unit can remain inactive indefinitely. A change in the preceding layer or a momentum update can make it active again. Leaky ReLU allows a small slope even on the negative side.

**GELU.** The Gaussian error linear unit,

$$\operatorname{GELU}(z) = z \cdot \Phi(z),$$

where $\Phi$ is the cumulative distribution function of the standard normal, is a smooth relative of ReLU. Instead of hard-gating the input with a step at zero, it gates the input by the probability $\Phi(z)$ that a standard normal variable falls below $z$ — so small inputs are softly suppressed and large inputs pass through nearly unchanged. The curve looks like ReLU with the sharp corner rounded off and a slight dip below zero for small negative inputs. Unlike ReLU, GELU has a continuous derivative. It is used in BERT and some GPT-family models, but smoothness alone does not guarantee more stable training or better results than ReLU; the outcome depends on the architecture and experiment.

### The Forward Pass

Putting the pieces together, the forward pass is the computation that turns an input into a prediction. Take a two-layer MLP for a ten-class classification problem — the classic MNIST digit setup. The input is a flattened $28 \times 28$ grayscale image, a 784-dimensional vector $\mathbf{x}$. The hidden layer has 256 units, and the output has 10 (one per digit).

The first layer applies its weights, bias, and activation:

$$\mathbf{h}^{(1)} = \sigma\!\left(\mathbf{W}^{(1)} \mathbf{x} + \mathbf{b}^{(1)}\right).$$

Here $\mathbf{W}^{(1)}$ has shape $256 \times 784$ — one row per hidden unit, one column per input feature — so $\mathbf{W}^{(1)} \mathbf{x}$ takes the 784-dimensional input to a 256-dimensional vector, $\mathbf{b}^{(1)}$ is 256-dimensional, and $\sigma$ applies element-wise to give the 256-dimensional hidden representation $\mathbf{h}^{(1)}$.

The second layer maps that hidden representation to ten class scores and converts them to a probability distribution:

$$\hat{\mathbf{y}} = \operatorname{softmax}\!\left(\mathbf{W}^{(2)} \mathbf{h}^{(1)} + \mathbf{b}^{(2)}\right).$$

Now $\mathbf{W}^{(2)}$ has shape $10 \times 256$, taking the 256-dimensional hidden vector to 10 raw scores (logits), and $\mathbf{b}^{(2)}$ is 10-dimensional. The softmax function turns those ten unbounded scores into ten non-negative numbers that sum to 1:

$$\operatorname{softmax}(\mathbf{z})_i = \frac{e^{z_i}}{\sum_j e^{z_j}}.$$

The result $\hat{\mathbf{y}}$ is a probability distribution over the ten digits, and the largest entry is the network's prediction. That entire chain — multiply, add bias, activate, multiply, add bias, softmax — is the forward pass. Tracking the dimensions ($784 \to 256 \to 10$) is the habit that catches most architecture bugs before they ever run.

### The Universal Approximation Theorem

A natural question is how much an MLP can actually represent. The universal approximation theorem gives a striking answer. Informally: for a suitable activation such as sigmoid or ReLU, a feedforward network with one hidden layer, biases and enough hidden units can approximate any continuous function on a closed, bounded domain to any desired precision. The activation hypothesis matters: with the quadratic activation $\sigma(z)=z^2$, a one-hidden-layer network remains a quadratic function regardless of width and cannot approximate every continuous target arbitrarily closely. See [Leshno and colleagues](https://archive.nyu.edu/handle/2451/14329) for conditions on the activation and biases. In that sense the MLP is a universal function approximator, and this result is often invoked as the reason neural networks are so powerful.

It is worth being precise about what it does and does not say, because it is easily oversold. The theorem is a statement of existence. It guarantees that some set of weights makes the network approximate your target function well. It says nothing about how to find those weights — gradient descent is not mentioned and not promised to succeed. It says nothing about how many hidden units you need, and the honest answer is often "astronomically many" for a single-layer network on a complicated function. This is exactly the gap between existence and efficiency. A shallow network can represent anything in principle, but the width required may be utterly impractical, whereas a deep network — through the function composition discussed earlier — often represents the same function with a fraction of the parameters. So the universal approximation theorem explains why neural networks can approximate many functions, but it does not explain why deep networks work. For some function families, depth can represent a given function more compactly; whether a deeper network is more efficient in a particular task also depends on training, architecture and hardware.

## Training Deep Networks

A network's weights start as random numbers, and the forward pass on a fresh network produces noise. Training is the process of adjusting those weights so the predictions become good — and for a deep network that means computing, for every one of potentially billions of weights, how a small change to it would change the loss, then nudging each weight in the direction that reduces the loss. This section is about how that happens: the loss functions that define "good", the backpropagation algorithm that computes the gradients, the optimisers that apply them, and the many ways the process goes wrong.

### Loss Functions

You already know the loss functions; they carry over from classical ML with no change. The only new wrinkle is that in a neural network the choice of loss and the choice of output activation are linked, and the link is not arbitrary.

For regression — predicting a continuous value — the loss is mean squared error, the average of $(\hat{y} - y)^2$ over the batch, paired with a plain linear output (no activation on the final layer, since the prediction can be any real number). For single-label classification, the loss is cross-entropy,

$$\mathcal{L} = -\sum_i y_i \log \hat{y}_i,$$

where $\mathbf{y}$ is the one-hot true label (1 in the correct class, 0 elsewhere) and $\hat{\mathbf{y}}$ is the predicted distribution. Cross-entropy pairs with a softmax output, because softmax produces exactly the normalised probability distribution that cross-entropy scores. For multi-label classification — where an example can belong to several classes at once — you treat each output independently with a sigmoid activation and apply binary cross-entropy per output, scoring each label as its own yes/no problem.

The pattern is worth stating plainly because it removes a recurring source of confusion: the output activation follows from the loss. Softmax with cross-entropy for single-label classification, linear output with MSE for regression, sigmoid output with binary cross-entropy for multi-label. These are common pairings, not the only valid choices: the output parameterisation and loss must be compatible with the task and implementation.

### Backpropagation

Backpropagation is the algorithm that computes the gradient of the loss with respect to every weight in the network. It is the single most important idea in training, and it is not magic — it is the chain rule from calculus, applied systematically. The reason it deserves its own section is that "apply the chain rule" hides a beautiful structure, and seeing that structure is the difference between using a framework and understanding it.

Start with the right mental model: the computation graph. The forward pass is a sequence of operations — matrix multiply, add bias, apply activation, multiply again, softmax, compute loss — and you can draw it as a graph where each node is an operation and edges carry intermediate values from one operation to the next. The loss sits at the far end. Backpropagation traverses this same graph in reverse. Starting from the loss, it walks backward node by node, and at each node it uses the chain rule to convert "how the loss depends on my output" into "how the loss depends on my inputs". The local derivative at each node is something you can write down by hand; the chain rule stitches the local derivatives together into the global gradient. That is the entire algorithm. The forward pass builds the graph; the backward pass differentiates it.

Make it concrete with the two-layer MLP from the forward-pass section. Let the loss be cross-entropy, and define the forward computation as

$$\mathbf{z}^{(1)} = \mathbf{W}^{(1)} \mathbf{x} + \mathbf{b}^{(1)}, \qquad \mathbf{h}^{(1)} = \sigma(\mathbf{z}^{(1)}),$$
$$\mathbf{z}^{(2)} = \mathbf{W}^{(2)} \mathbf{h}^{(1)} + \mathbf{b}^{(2)}, \qquad \hat{\mathbf{y}} = \operatorname{softmax}(\mathbf{z}^{(2)}).$$

We want $\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(2)}}$ and $\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(1)}}$. For one weight, the chain rule sums over the logits and the prediction components:

$$\frac{\partial \mathcal{L}}{\partial W^{(2)}_{ij}} = \sum_k \frac{\partial \mathcal{L}}{\partial \hat y_k}\frac{\partial \hat y_k}{\partial z^{(2)}_i}\frac{\partial z^{(2)}_i}{\partial W^{(2)}_{ij}}.$$

Only logit $i$ depends on weight $W^{(2)}_{ij}$; this indexed form avoids treating a derivative with respect to a matrix as an ordinary matrix product.

The first two factors combine into something remarkably clean. Cross-entropy loss composed with softmax has a famous simplification: the gradient of the loss with respect to the logits $\mathbf{z}^{(2)}$ is just the prediction minus the truth,

$$\frac{\partial \mathcal{L}}{\partial \mathbf{z}^{(2)}} = \hat{\mathbf{y}} - \mathbf{y}.$$

This is worth deriving, because it is one of those results that looks too tidy to be real. With a one-hot label, the loss is $\mathcal{L} = -\log \hat{y}_c$ where $c$ is the true class, and $\hat{y}_k = e^{z_k} / \sum_j e^{z_j}$.

Differentiating the softmax gives two cases: for the entry $k = i,$ $\frac{\partial \hat{y}_i}{\partial z_i} = \hat{y}_i(1 - \hat{y}_i),$ and for $k \neq i,$ $\frac{\partial \hat{y}_k}{\partial z_i} = -\hat{y}_k \hat{y}_i$.

Now apply the chain rule for the loss with respect to a single logit $z_i$. Only the true class $c$ contributes a $-\log \hat{y}_c$ term, so $\frac{\partial \mathcal{L}}{\partial z_i} = -\frac{1}{\hat{y}_c} \frac{\partial \hat{y}_c}{\partial z_i}$.

Substituting the two softmax cases: when $i = c$ this gives $-\frac{1}{\hat{y}_c} \cdot \hat{y}_c(1 - \hat{y}_c) = \hat{y}_c - 1,$ and when $i \neq c$ it gives $-\frac{1}{\hat{y}_c} \cdot (-\hat{y}_c \hat{y}_i) = \hat{y}_i$. Stack these over all $i$ and, using $y_i = 1$ for $i = c$ and $0$ otherwise, the whole vector is exactly $\hat{\mathbf{y}} - \mathbf{y}$. The messy softmax and logarithm derivatives cancel and leave the simplest possible signal: the error.

Call that error vector $\boldsymbol{\delta}^{(2)} = \hat{\mathbf{y}} - \mathbf{y}$. Since $\mathbf{z}^{(2)} = \mathbf{W}^{(2)} \mathbf{h}^{(1)} + \mathbf{b}^{(2)}$, the derivative of $\mathbf{z}^{(2)}$ with respect to $\mathbf{W}^{(2)}$ just pulls out $\mathbf{h}^{(1)}$, giving the second-layer weight gradient as an outer product:

$$\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(2)}} = \boldsymbol{\delta}^{(2)} \, \big(\mathbf{h}^{(1)}\big)^{\top}.$$

This is the structure that makes backpropagation efficient. The error $\boldsymbol{\delta}^{(2)}$ at a layer, times the input that arrived at that layer, gives the gradient for that layer's weights. Now propagate the error backward to the first layer. The chain rule sends $\boldsymbol{\delta}^{(2)}$ back through the second-layer weights and then through the first activation:

$$\boldsymbol{\delta}^{(1)} = \left(\big(\mathbf{W}^{(2)}\big)^{\top} \boldsymbol{\delta}^{(2)}\right) \odot \sigma'(\mathbf{z}^{(1)}),$$

where $\odot$ is element-wise multiplication and $\sigma'$ is the derivative of the hidden activation. Read this carefully because it is the heart of the algorithm. The factor $(\mathbf{W}^{(2)})^{\top} \boldsymbol{\delta}^{(2)}$ takes the error at the output layer and routes it backward through the same weights the forward pass used — each hidden unit gets blamed for the output error in proportion to how strongly it fed into it. The element-wise factor $\sigma'(\mathbf{z}^{(1)})$ then scales that blame by how responsive each hidden unit's activation was. With $\boldsymbol{\delta}^{(1)}$ in hand, the first-layer weight gradient has the identical outer-product form:

$$\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(1)}} = \boldsymbol{\delta}^{(1)} \, \mathbf{x}^{\top}.$$

The pattern is now visible and it generalises to any depth: compute the error at the output, then repeatedly push it backward one layer at a time by multiplying with the transposed weight matrix and the local activation derivative, reading off each layer's weight gradient as the outer product of that layer's error with that layer's input. The same operation, repeated. That repetition — and the fact that it reuses the forward pass's intermediate values — is why backpropagation computes the gradient for the entire network at roughly the cost of one extra forward pass, rather than the catastrophic cost of perturbing each weight individually.

Reverse-mode automatic differentiation automates this chain rule. A framework can record operations during execution or transform a traced computation. When the result looks wrong, inspect which operations connect the loss to the parameter, then check the intermediate values and local derivatives along that path.

A small numerical network makes the direction concrete. Let $x=2$, hidden activation $h=\operatorname{ReLU}(w_1x+b_1)$, output $\hat y=w_2h+b_2$, target $y=1.5$, and initially $w_1=w_2=0.5$, $b_1=b_2=0$. The forward pass gives $h=1$, $\hat y=0.5$ and squared loss $L=\frac12(\hat y-y)^2=0.5$. At the output, $\partial L/\partial \hat y=-1$, so $\partial L/\partial w_2=-1$ and $\partial L/\partial b_2=-1$. The hidden pre-activation is positive, so the ReLU derivative is 1; propagating through $w_2$ gives $\partial L/\partial w_1=(-1)(0.5)(1)(2)=-1$ and $\partial L/\partial b_1=-0.5$. With learning rate $0.1$, update all four parameters simultaneously to $(w_1,b_1,w_2,b_2)=(0.6,0.05,0.6,0.1)$. A second forward pass gives $h=1.25$, $\hat y=0.85$ and loss $0.21125$. The loss falls on this example; a different input, activation region or step size can change the result. This uses squared error and a linear output rather than the softmax loss above, but the same chain-rule composition applies.

### Vanishing and Exploding Gradients

The backward pass just described has a built-in danger, and it is important enough that several later architectures are designed specifically to escape it. Look again at how the error propagates: at each layer it is multiplied by a weight matrix and by an activation derivative. A layer's **Jacobian** is a matrix whose entry in row $i$, column $j$ is the derivative of output $i$ with respect to input $j$. Its transpose maps a column of output gradients back to input gradients. Across many layers these matrices multiply. Scalar products give useful intuition, but matrix products also depend on direction and cannot generally be reduced to a product of magnitudes. Uniform bounds on the relevant Jacobian norms can establish decay; growth requires care about the directions being propagated.

The vanishing gradient problem is the collapse case. Suppose each layer multiplies the gradient by a factor of about 0.01 — entirely plausible with a saturating activation like sigmoid, whose derivative goes nearly to zero in its flat regions. After $L$ layers the gradient reaching the earliest weights is scaled by $0.01^L$. With ten layers that is $0.01^{10} = 10^{-20}$, effectively zero. In this scalar example the early layers receive almost no usable gradient signal. Saturated sigmoid and tanh units can contribute to this difficulty. ReLU has derivative 1 on its positive side, avoiding attenuation by that local activation derivative there, but weights and inactive units still affect the full gradient.

The numbers are sobering even without a pathologically small factor. The sigmoid derivative is $\sigma'(z) = \sigma(z)(1 - \sigma(z))$, which is maximised at $z = 0$ where $\sigma(z) = 0.5$ and so $\sigma'(z) = 0.25$. That is the best case — the derivative is at most 0.25 anywhere. In a scalar chain where each weight has magnitude 1 and each pre-activation is zero, ten such activation derivatives contribute $0.25^{10} \approx 10^{-6}$ to the gradient. The full layer Jacobian also includes the weights: a scalar weight of 4 at each layer would cancel this factor at that operating point. In a network of matrices, directions, singular values and activation states all matter. Saturation can still make gradients small, but the activation derivative alone does not determine the whole-network gradient.

An **exploding gradient** occurs when the Jacobian product strongly amplifies a gradient direction. A large step can then send the loss sharply upwards. Overflow is one possible source of non-finite arithmetic, but a NaN (not a number) alone does not identify the cause. Check where values first become non-finite. Gradient clipping can limit the norm of a large finite gradient before the optimiser uses it. It cannot repair an invalid forward computation. In a recurrent network we will meet the same product across time steps.

### Gradient Descent Variants

Once backpropagation has produced the gradient, an optimiser decides how to use it to update the weights. Plain stochastic gradient descent (SGD) is the baseline you already know: take a mini-batch, compute the gradient of the loss on it, and step the weights against the gradient,

$$\mathbf{w} \leftarrow \mathbf{w} - \eta \, \nabla_{\mathbf{w}} \mathcal{L},$$

with $\eta$ the learning rate. This works, but it is slow and fragile. It crawls through long, gently-sloping valleys, it oscillates across steep narrow ones, and a single noisy mini-batch can knock it sideways. Every other optimiser is an attempt to fix one of those problems.

**Momentum** addresses the crawling and the oscillation by accumulating a velocity that smooths the updates. Instead of stepping by the raw gradient, you maintain a running average of past gradients and step by that:

$$\mathbf{v} \leftarrow \beta \mathbf{v} - \eta \, \nabla_{\mathbf{w}} \mathcal{L}, \qquad \mathbf{w} \leftarrow \mathbf{w} + \mathbf{v}.$$

The coefficient $\beta$ (typically 0.9) controls how much past motion persists. The physical intuition is a ball rolling downhill: it builds speed in directions where the gradient consistently points the same way, and it damps out the back-and-forth in directions where the gradient keeps flipping sign. Momentum accelerates progress along the valley floor and suppresses the oscillation across it.

**RMSProp** addresses a different problem — that one global learning rate is wrong when different weights need different step sizes. It keeps a running average of the squared gradient for each weight and divides the step by the square root of that average:

$$\mathbf{s} \leftarrow \rho \mathbf{s} + (1 - \rho)(\nabla \mathcal{L})^2, \qquad \mathbf{w} \leftarrow \mathbf{w} - \frac{\eta}{\sqrt{\mathbf{s} + \varepsilon}} \, \nabla \mathcal{L},$$

with the squaring and division applied element-wise and $\varepsilon$ a small constant guarding against division by zero. The effect is a per-weight adaptive learning rate: weights that have seen large gradients get smaller steps, weights that have seen small gradients get larger steps, so the effective rate is normalised across the network.

**Adam** combines both ideas. It maintains a momentum-style running average of the gradient ($\mathbf{m}$, the first moment) and an RMSProp-style running average of the squared gradient ($\mathbf{v}$, the second moment — note: this $\mathbf{v}$ is Adam's internal bookkeeping variable, not the momentum velocity from the previous subsection, despite the shared letter):

$$\mathbf{m} \leftarrow \beta_1 \mathbf{m} + (1 - \beta_1) \nabla \mathcal{L}, \qquad \mathbf{v} \leftarrow \beta_2 \mathbf{v} + (1 - \beta_2)(\nabla \mathcal{L})^2.$$

Both averages start at zero, which biases them towards zero in the early steps before enough gradients have accumulated. Adam corrects this with an explicit bias correction, dividing each by one minus the decay raised to the step count $t$:

$$\hat{\mathbf{m}} = \frac{\mathbf{m}}{1 - \beta_1^t}, \qquad \hat{\mathbf{v}} = \frac{\mathbf{v}}{1 - \beta_2^t}.$$

The update then uses the bias-corrected momentum, scaled by the bias-corrected adaptive rate:

$$\mathbf{w} \leftarrow \mathbf{w} - \frac{\eta}{\sqrt{\hat{\mathbf{v}}} + \varepsilon} \, \hat{\mathbf{m}}.$$

The [Adam paper](https://arxiv.org/abs/1412.6980) suggests $\beta_1 = 0.9$, $\beta_2 = 0.999$, and $\varepsilon = 10^{-8}$ for the problems studied. Treat these as starting values. The learning rate still needs tuning, and the update need not converge on every problem.

### Weight Initialisation

Two hidden units with identical incoming weights and biases compute the same activation. Will they learn different features? If their outgoing weights also match, exchanging the units leaves the network unchanged. Identical optimiser states and updates that respect that symmetry keep them tied. Independent random weights are one way to break the tie. Different dropout masks can also break it.

Equal incoming weights alone are insufficient. Give two ReLUs the same input $x=1$, incoming weights of 1, and zero biases. Both output 1. With outgoing weights 1 and 2, the prediction is $\hat y=3$. For loss $\hat y^2/2$, the gradient at the prediction is 3. Multiplying by the outgoing weights, the active derivatives, and the input gives incoming gradients of 3 and 6. The first nonzero gradient descent step separates the units.

Scale also matters. Let $n_{\mathrm{in}}$ and $n_{\mathrm{out}}$ count the inputs and outputs of a layer. Xavier (Glorot) initialisation balances the scales of the forward and backward signals under a near-linear approximation. Its uniform version draws each weight independently from

$$\mathbf{W} \sim \mathcal{U}\!\left(-\sqrt{\frac{6}{n_{\mathrm{in}} + n_{\mathrm{out}}}}, \; \sqrt{\frac{6}{n_{\mathrm{in}} + n_{\mathrm{out}}}}\right).$$

Here $\mathcal{U}(a,b)$ denotes a uniform distribution between $a$ and $b$. For ReLU, a pre-activation distributed symmetrically around zero loses half its expected squared magnitude under rectification. With centred weights independent of their inputs, zero biases, and equal input second moments, [He and colleagues](https://arxiv.org/abs/1502.01852) compensate by doubling the variance relative to $1/n_{\mathrm{in}}$. One choice is a normal distribution with mean zero and variance $2/n_{\mathrm{in}}$,

$$\mathbf{W} \sim \mathcal{N}\!\left(0, \; \frac{2}{n_{\mathrm{in}}}\right).$$

For a first comparison, try He initialisation for ReLU and Xavier for tanh. A suitable initialisation can improve signal propagation at the start, but the assumptions behind the variance calculation are approximate and do not guarantee healthy gradients throughout training. See [Glorot and Bengio](https://proceedings.mlr.press/v9/glorot10a.html).

### Regularisation

The classical regularisers carry straight over. L2 and L1 penalties add the sum of squared or absolute weights to the loss, encouraging smaller weights. Weight decay instead shrinks the weights directly during an update. For plain SGD the two can be equivalent after matching coefficients, but with adaptive optimisers such as Adam they generally differ; AdamW decouples weight decay from the adaptive gradient update. See [Loshchilov and Hutter](https://arxiv.org/abs/1711.05101). Deep learning adds two regularisers worth knowing well.

Dropout is the signature technique. During training, on each forward pass, you randomly set a fraction $p$ of the activations in a layer to zero — different neurons dropped each step. Conceptually, at inference time you would then keep all activations but scale them by $(1 - p)$ to compensate for the fact that more units are now active than during training. In practice, [PyTorch dropout](https://docs.pytorch.org/docs/2.14/generated/torch.nn.Dropout.html) uses *inverted dropout*: it does the rescaling at training time instead, dividing the surviving activations by $(1 - p)$ on every training step, so inference needs no scaling at all and runs the network without dropout scaling. Same expected activation, but the correction moves to training so the inference path stays untouched. One proposed explanation for dropout is that it reduces co-adaptation. When any neuron might vanish on the next step, the network cannot afford to build features that depend on a precise, fragile combination of specific neurons; it is forced to spread the representation across redundant units so that the answer survives whichever ones are dropped. The effect resembles averaging an ensemble of thinned networks that share weights; its effect on generalisation depends on the task and training setup.

Early stopping uses a held-out validation metric to select a checkpoint before training finishes. A sustained rise in validation loss while training loss falls is a useful warning of possible overfitting, not proof that the model has begun learning noise: finite validation samples and stochastic training can make the curve fluctuate. Choose a metric that reflects the task, evaluate it consistently, and consider a patience window before stopping; retain the best checkpoint according to that metric rather than assuming the last one is best. A minimum validation loss need not coincide with the best accuracy, calibration, or deployment outcome. Repeated checkpoint and hyperparameter selection can also fit the validation set, so reserve a separate test set for a final evaluation and monitor performance under deployment shift. Early stopping is a practical regulariser to compare, not a guarantee of the best generalisation. See [Prechelt's empirical study](https://page.mi.fu-berlin.de/prechelt/Biblio/stop_tricks1997.pdf) and [Cawley and Talbot on model-selection bias](https://jmlr.org/papers/v11/cawley10a.html).

### Batch Normalisation

Batch normalisation is one of the techniques that made very deep networks practical, and it works by normalising the activations as they flow through the network. For a mini-batch $\mathcal{B} = \{x_1, \ldots, x_m\}$ of pre-activation values at some layer, it computes the batch mean $\mu_{\mathcal{B}}$ and variance $\sigma^2_{\mathcal{B}}$, standardises each value, and then applies a learnable scale and shift:

$$\hat{x}_i = \frac{x_i - \mu_{\mathcal{B}}}{\sqrt{\sigma^2_{\mathcal{B}} + \varepsilon}}, \qquad y_i = \gamma \hat{x}_i + \beta.$$

Write $v=\sigma^2_{\mathcal{B}}$ for the mean squared deviation in this batch. The standardised values have mean zero and variance $v/(v+\varepsilon)$, close to one only when $v$ is large compared with $\varepsilon$. A constant batch gives $\hat{x}_i=0$ and hence $y_i=\beta$ for every example. The learned scale and shift can adjust the spread and centre, but they cannot recover variation absent from the batch.

[Ioffe and Szegedy](https://arxiv.org/abs/1502.03167) proposed that stabilising the inputs to each layer helped training. [Santurkar and colleagues](https://arxiv.org/abs/1805.11604) found benefits even when they reintroduced distribution shifts and argued that smoother optimisation helped explain the effect. Compare the usable learning rates and validation loss on your task. The random choice of batch can itself affect an example's output during training.

The standard placement is after the linear transformation and before the activation function — normalise the pre-activations, then pass them through the nonlinearity. One caveat to carry forward: batch normalisation depends on having a batch of examples to compute statistics over, which makes it awkward for sequence models and small batches. Modern architectures, transformers in particular, mostly use layer normalisation instead, which normalises across the features of a single example rather than across the batch. The reason that change matters becomes clear in the transformer section.

### Learning Rate Schedules

A fixed learning rate is rarely optimal across an entire training run. Early on, the weights are random and the loss surface is treacherous, so large steps can destabilise everything; late on, near a good solution, large steps overshoot and prevent fine convergence. Learning rate schedules vary $\eta$ over training to suit each phase.

One schedule starts with a linear **warmup** to a peak rate $\eta_{\max}$ at step $W$. This can reduce early instability. To reach a minimum $\eta_{\min}$ at the last step $T>W$, apply **cosine decay** over the remaining interval $W\leq t\leq T$:

$$\eta_t = \eta_{\min} + \frac{1}{2}(\eta_{\max} - \eta_{\min})\left(1 + \cos\frac{\pi(t-W)}{T-W}\right),$$

At $W=20$ and $T=100$, the elapsed fraction is zero at step 20, one half at step 60, and one at step 100. The rate therefore starts the decay at the peak, passes through the midpoint of the two rates, and ends at the minimum. Using $t/T$ would already have lowered the rate at the end of warmup. Compare schedules at the same training budget.

### Training Failure Modes

Use the training and validation curves together to choose the next check. Several mechanisms can produce the same pattern.

- **NaN loss.** Check inputs, intermediate values, and gradients in order. A logarithm of a negative number can fail before backpropagation even starts. If only later steps fail, inspect update sizes as well.
- **Flat loss.** Check the labels and input scale on a small batch. Compare the gradients with the actual parameter changes. Nonzero gradients with unchanged parameters suggest checking the optimiser step and learning rate.
- **Low training loss and high validation loss.** Check that preprocessing, evaluation mode, and class distributions are comparable. If the gap grows under comparable conditions, test regularisation or earlier stopping.
- **Both losses high.** Try fitting a tiny, clean subset. Failure there suggests checking the training loop and optimisation before adding capacity.
- **Slow improvement.** Compare learning rates with the optimiser and data fixed. Then compare optimisers with each one's rate tuned.

Recheck the original symptom after each change. For example, a smaller step can stabilise training but leave a validation gap. Those observations call for different investigations.

## Convolutional Neural Networks

Flattening a $224 \times 224$ RGB image gives $150{,}528$ inputs. Connecting every input to each of $4{,}096$ hidden units requires $150{,}528 \times 4{,}096 = 616{,}562{,}688$ weights before biases. The flat vector preserves pixel order, but the dense layer has no built-in preference for nearby pixels to interact. It must learn that relationship from data.

That is the problem convolutional neural networks (CNNs) solve. They build the structure of an image directly into the architecture: nearby pixels are related, the same visual pattern can appear anywhere in the frame, and a feature detector that finds vertical edges in the top-left corner should also find them in the bottom-right. Instead of learning a separate weight for every (input pixel, output neuron) pair, a CNN learns a small set of filters and slides them across the whole image. The result is dramatically fewer parameters and a model that actually respects how images are put together.

### The Convolution Operation

The core operation is the 2D convolution. You have an input feature map $\mathbf{X}$ — for the first layer, this is the image itself — and a small kernel (also called a filter) $\mathbf{K}$ of size $k \times k$, typically $3 \times 3$ or $5 \times 5$. The kernel slides over every position in the input, and at each position it computes a dot product between its weights and the patch of input it currently overlaps:

$$(\mathbf{X} * \mathbf{K})_{i,j} = \sum_{m=0}^{k-1} \sum_{n=0}^{k-1} \mathbf{X}_{i+m,\, j+n} \cdot \mathbf{K}_{m,n}$$

The output at position $(i, j)$ is a single number summarising how strongly the kernel's pattern is present in the patch anchored at $(i, j)$. Run this over every position and you get a new feature map — an "activation map" showing where in the image that particular pattern fired. One pedantic note worth having: true mathematical convolution flips the kernel before sliding it; what's written above — and what every deep learning framework calls "convolution" — skips the flip and is technically cross-correlation. Since the kernel is learned either way, the flip makes no practical difference, but it is why the operation you implement never quite matches the definition in a signal-processing textbook.

Three properties fall out of this design, and each one is doing real work. The first is **parameter sharing**: the same $k \times k$ weights are reused at every position. A $3 \times 3$ kernel has nine weights (plus a bias), and those nine numbers are responsible for the entire output map, however large the image. This is where the parameter savings come from. The second is **local connectivity**: each output value depends only on a small $k \times k$ neighbourhood of the input, not on the entire image. A neuron in a conv layer has a small "receptive field", which matches the reality that low-level visual features are local. The third is **translation equivariance**: for a stride-1 convolution on an infinite grid, shifting the input shifts the output by the same amount because the same kernel is applied at every location. Real images have finite boundaries, so padding and cropping can change values near an edge. With stride $s>1$, a shift by a multiple of $s$ aligns with the sampled output grid, but a one-pixel shift need not produce a shifted copy of the output. Shared kernels still let a detector be reused across locations; exact equivariance depends on the boundary and sampling conditions.

Two more knobs control how the kernel moves. **Stride** is how far the kernel jumps between applications. A stride of 1 moves it one pixel at a time, producing a dense output; a stride of 2 samples every other position, downsampling the output. The exact output size also depends on the kernel and padding. **Padding** is how you handle the edges. Without padding, the kernel cannot be centred on border pixels, so the output map shrinks slightly with every conv layer — stack enough of them and the spatial dimensions vanish. Zero-padding the input (adding a border of zeros) lets you control the output size. With stride 1, "same" padding keeps the spatial size; for larger strides, implementations that support it typically produce $\lceil n/s\rceil$ positions instead. The general formula for the output size along one dimension is

$$\left\lfloor \frac{n - k + 2p}{s} \right\rfloor + 1$$

where $n$ is the input size, $k$ the kernel size, $p$ the padding, and $s$ the stride. For a $5 \times 5$ input with a $3 \times 3$ kernel, no padding, and stride 1, you get $\lfloor (5 - 3 + 0)/1 \rfloor + 1 = 3$, a $3 \times 3$ output. Here is that exact case, with the kernel shown in its first and last positions as it slides across the input:

```{.mermaid caption="A shared 3 by 3 kernel slides over a 5 by 5 input to produce a 3 by 3 feature map."}
flowchart LR
    subgraph kernel["3×3 Kernel (9 shared weights)"]
        kw["w00 w01 w02\nw10 w11 w12\nw20 w21 w22"]
    end
    subgraph input["5×5 Input Feature Map"]
        p1["Position (0,0):\ntop-left 3×3 patch"]
        p2["... 7 more positions ..."]
        p3["Position (2,2):\nbottom-right 3×3 patch"]
    end
    subgraph output["3×3 Output"]
        o1["output[0,0]"]
        o2["..."]
        o3["output[2,2]"]
    end
    kernel --> p1 & p2 & p3
    p1 -- "dot product" --> o1
    p2 --> o2
    p3 -- "dot product" --> o3
```

The kernel visits nine positions in total — three across, three down — and each produces one output value, giving the $3 \times 3$ map.

In an ordinary convolution each output channel has its own kernel spanning all input channels. With $C_{\mathrm{in}}$ input channels and side length $k$, each kernel uses $C_{\mathrm{in}} k^2$ weights. For RGB input and 64 output channels, $64 \times (3 \times 3 \times 3) + 64 = 1{,}792$ parameters include one bias per kernel.

On the same $224 \times 224$ image, stride 1 and one pixel of padding give 64 maps of $224 \times 224$ values each. The dense layer instead produces 4,096 values. The comparison illustrates how local connections and weight sharing change the parameter count. It cannot tell us which layer computes faster or which features are more useful. A larger image adds kernel applications but no new weights.

### Pooling Layers

Convolution detects features; pooling summarises them and shrinks the spatial dimensions. **Max pooling** slides a window — usually $2 \times 2$ — over the feature map and keeps only the maximum value in each window, discarding the rest. **Average pooling** takes the mean of each window instead. A $2 \times 2$ pool with stride 2 halves both spatial dimensions, cutting the number of values by a factor of four, with no learnable parameters at all. **Global average pooling** is the extreme case: it collapses each entire feature map to a single number by averaging over the whole spatial extent, turning a stack of $C$ feature maps into a length-$C$ vector. Modern architectures often use global average pooling right before the classifier instead of flattening, which avoids a huge fully-connected layer.

Pooling buys you two things. It reduces spatial resolution, which cuts compute and memory for everything downstream and lets later layers see a larger effective region of the original image. And it grants approximate **translation invariance**: if a feature shifts by one pixel, the max within a pooling window often does not change, so small spatial perturbations stop propagating. Note the distinction from the equivariance of convolution — convolution moves the feature in the output, pooling makes the output indifferent to small moves. That is usually what you want for classification, where you care that a cat is present, not exactly which pixel its ear starts on.

### Architecture Evolution

The history of CNN architectures is a story of a few key ideas, each unlocking the next level of depth, told across a handful of landmark networks.

**LeNet-5** (LeCun et al., 1989/1998) is the ancestor. Its structure — convolution, pooling, convolution, pooling, then two fully-connected layers and an output — is the template every later CNN still echoes. It had around 60,000 parameters and was trained to read handwritten digits, famously on cheques and postal ZIP codes. It worked, it proved convolution was the right inductive bias for images, and then the field largely stalled for over a decade waiting for data and compute to catch up.

**AlexNet** (Krizhevsky et al., 2012) is where the modern era begins. It is recognisably a scaled-up LeNet: five convolutional layers and three fully-connected layers, roughly 60 million parameters. What made it work was a combination of ingredients arriving at once — ReLU activations throughout (much faster to train than the saturating tanh and sigmoid of the day), dropout in the fully-connected layers to fight overfitting, data augmentation, and training split across two GPUs because the model would not fit on one. It won the 2012 ImageNet Large Scale Visual Recognition Challenge (ILSVRC) by around ten percentage points over the best non-neural competitor, a margin so large it reset the entire field's expectations overnight.

**VGG** ([Simonyan and Zisserman](https://arxiv.org/abs/1409.1556)) stacks small kernels. With unit stride, no dilation, and no intervening pooling, each $3 \times 3$ layer adds two pixels to each side length of the receptive field. Two layers therefore cover a $5 \times 5$ region and three cover $7 \times 7$ away from boundaries. At constant channel width $C$, two layers use $18C^2$ weights compared with $25C^2$ for one $5 \times 5$ layer, excluding biases. They also allow an extra nonlinearity. Changing intermediate widths changes the saving.

**ResNet** ([He et al., 2015](https://arxiv.org/abs/1512.03385)) addressed an observed *degradation* problem: in their CIFAR-10 experiment, a 56-layer plain network had higher training error than a 20-layer one. That is an optimisation difficulty, not the usual signature of overfitting, but the result alone does not establish its cause. In a separate ImageNet plain-network comparison, the authors reported healthy backpropagated gradient norms with batch normalisation and argued that vanishing gradients were unlikely to explain that comparison; this does not prove the cause of the CIFAR-10 result. Residual blocks ease optimisation in the reported experiments. Instead of asking a block of layers to compute a target transformation directly, you ask it to compute only the *residual* and add the input back:

$$\mathbf{h}^{(l+1)} = \mathcal{F}(\mathbf{h}^{(l)}, \mathbf{W}^{(l)}) + \mathbf{h}^{(l)}$$

Here $\mathcal{F}$ is the block's learned function and the bare $+\,\mathbf{h}^{(l)}$ is the identity shortcut. Two things make this work. First, learning is easier: if the optimal transformation for a block is close to doing nothing — close to the identity — then the residual $\mathcal{F}$ just needs to be close to zero, and driving a stack of weights towards zero is far easier than coaxing them to reproduce the identity exactly. Second, in the displayed additive equation, differentiation gives an identity contribution alongside the Jacobian of $\mathcal{F}$. That shortcut provides a direct gradient path around the residual branch; it does not guarantee that the total gradient cannot shrink, grow or cancel, and activation placement matters. Easier gradient propagation is a useful mechanism for understanding residual connections, not a proof of a sole cause for the observed degradation. The same additive idea appears again in transformer residual connections. With it, networks of 152 layers became trainable; an ensemble of six residual networks, including two 152-layer models, won ILSVRC 2015 classification with a top-5 test error of 3.57%, below the commonly cited human benchmark on the same task.

### Transfer Learning

Training a large CNN from scratch needs a lot of labelled data and a lot of compute, and most people have neither for their specific problem. Transfer learning is the standard escape hatch, and it works because of a genuinely useful empirical fact about what CNNs learn. The early layers of an ImageNet-trained network learn general-purpose, low-level features: oriented edge detectors that look strikingly like Gabor filters, colour blobs, simple textures. These are not specific to ImageNet's thousand categories — they are the building blocks of many natural images. As you move deeper, the features grow more abstract and more task-specific: textures combine into motifs, motifs into object parts, parts into whole-object detectors tuned to the training categories.

This layered generality is what you exploit. You take a network pretrained on ImageNet and reuse it on your own, much smaller, dataset. Two strategies sit on a spectrum. In **feature extraction**, you freeze every convolutional layer, throw away the original classification head, and train only a fresh head (often a single linear layer) on top of the frozen features. You are treating the pretrained CNN as a fixed function that turns images into useful vectors. This is fast, needs little data, and works well when your task is visually similar to ImageNet. In **fine-tuning**, you go further: you unfreeze some of the later layers and continue training them, usually at a small learning rate, so the task-specific features can adapt to your domain while the general early-layer features stay put. The rule of thumb follows directly from the generality gradient — freeze the early layers that learned transferable edges and textures, retrain the later layers that need to specialise. When the new domain differs from ImageNet, compare a frozen extractor with partial and full fine-tuning; the best choice depends on labelled data, domain shift and overfitting.

### Vision Transformers, Briefly

The original Vision Transformer (ViT) builds locality into its input. It cuts the image into patches, for example $16 \times 16$ pixels each, flattens each patch, and applies the same linear projection to every patch. It adds position information and treats the resulting vectors as tokens (§7). The feed-forward layers act on each token separately with shared weights, while global self-attention lets any patch draw on any other. Shifting the image a pixel can change which pixels share a patch, so the complete model need not shift its outputs in step.

Convolution supplies an *inductive bias* that can help when labelled data is limited, but the winner depends on pretraining, augmentation, model size, compute and task. The original [Vision Transformer study](https://arxiv.org/abs/2010.11929) showed strong transfer after large-scale pretraining. A later [augmentation and regularisation study](https://arxiv.org/abs/2106.10270) found that training choices could match results obtained with much more data. Compare pretrained CNN and ViT baselines on the actual dataset and deployment hardware rather than assuming a universal data threshold.

### When CNNs Are the Wrong Tool

Convolution is a bet that your data has grid-like spatial structure where locality and translation matter. When that bet is wrong, a CNN is the wrong tool. Plain text and most time series have no two-dimensional spatial layout in the relevant sense — a 1D convolution can capture local patterns in a sequence, but the long-range, order-dependent relationships that matter in language are not what convolution is built for. On small datasets without any pretraining to lean on, CNNs are data-hungry enough to overfit badly, and you may be better served by classical methods or heavy transfer learning. Data that is not grid-shaped — point clouds, molecular graphs, social networks, anything where the relationships between elements are not "lives at fixed coordinates next to its neighbours" — breaks convolution's core assumption entirely. Graph neural networks generalise the idea of convolution to arbitrary graph structure, and transformers handle sets and sequences with learned relationships; for non-grid data, reach for those instead.

```{=latex}
\Needspace{15\baselineskip}
```

### Code: A Small ConvNet in Three Frameworks

Here is the same small CNN — two conv-pool blocks feeding a linear classifier, sized for 28×28 MNIST digits — written idiomatically in three frameworks. The shapes line up across all three: each $2 \times 2$ pool halves the spatial size, so 28 becomes 14 then 7, and the classifier sees $64 \times 7 \times 7$ features. Here the logits have one row per image. The examples use different inputs and independently initialised weights, so compare dimensions only.

```python
# PyTorch
import torch
import torch.nn as nn

class SmallCNN(nn.Module):
    def __init__(self, num_classes=10):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
        )
        self.classifier = nn.Linear(64 * 7 * 7, num_classes)

    def forward(self, x):
        x = self.features(x)
        return self.classifier(x.flatten(1))

model = SmallCNN()
out = model(torch.randn(8, 1, 28, 28))  # batch of 8 MNIST images
print(out.shape)  # (8, 10)
```

Keras leans on its declarative `Sequential` API, where the model is a list of layers and shapes are inferred. Note that Keras defaults to channels-last (`NHWC`) input, so the batch is shaped `(8, 28, 28, 1)` rather than PyTorch's channels-first `(8, 1, 28, 28)`. `\vspace{0.5em}`{=latex}

```python
# TensorFlow / Keras
import tensorflow as tf
from tensorflow.keras import layers, Sequential

model = Sequential([
    layers.Input(shape=(28, 28, 1)),
    layers.Conv2D(32, 3, padding="same", activation="relu"),
    layers.MaxPooling2D(2),
    layers.Conv2D(64, 3, padding="same", activation="relu"),
    layers.MaxPooling2D(2),
    layers.Flatten(),
    layers.Dense(10),  # logits for 10 classes
])

out = model(tf.random.normal((8, 28, 28, 1)))  # batch of 8
print(out.shape)  # (8, 10)
```

```{=latex}
\Needspace{11\baselineskip}
```

JAX itself is just the numerical engine; the idiomatic way to build a model is through a neural-network library on top of it, here Flax's `linen` API. Flax separates the model *definition* from its *parameters* — you call `init` to get a parameter tree, then pass it explicitly to `apply`. That explicit, functional handling of state is the whole point of the JAX style. `\vspace{0.5em}`{=latex}

```python
# JAX (Flax linen)
import jax, jax.numpy as jnp
import flax.linen as nn

class SmallCNN(nn.Module):
    num_classes: int = 10

    @nn.compact
    def __call__(self, x):
        x = nn.relu(nn.Conv(32, (3, 3), padding="SAME")(x))
        x = nn.max_pool(x, (2, 2), strides=(2, 2))
        x = nn.relu(nn.Conv(64, (3, 3), padding="SAME")(x))
        x = nn.max_pool(x, (2, 2), strides=(2, 2))
        x = x.reshape((x.shape[0], -1))          # flatten per example
        return nn.Dense(self.num_classes)(x)

model = SmallCNN()
x = jnp.ones((8, 28, 28, 1))                     # channels-last, like Keras
params = model.init(jax.random.PRNGKey(0), x)    # explicit parameter tree
out = model.apply(params, x)
print(out.shape)  # (8, 10)
```

---

## Recurrent Neural Networks

Everything so far has assumed a fixed-size input that arrives all at once. Language does not work that way, and neither does any data with order. Consider "The cat sat on the mat" and "The mat sat on the cat." A bag-of-words representation — count how many times each word appears — gives these two sentences the identical vector, because they contain exactly the same words. Yet they describe opposite scenes. The meaning lives entirely in the order, and any architecture that ignores order is blind to it. An MLP has a further problem on top of this: it takes a fixed-length input vector, but sentences vary in length, and there is no natural way to feed a variable-length sequence into a fixed-size input layer without mangling it.

Recurrent neural networks (RNNs) are built for sequences. The idea is to process the sequence one element at a time while carrying a running summary — a hidden state — that accumulates information from everything seen so far. The same small network is applied at every step, updating that summary as each new element arrives. This handles variable length naturally (just keep stepping until the input runs out) and respects order by construction (the state at step $t$ depends on everything that came before, in order).

### The RNN Cell

At each time step $t$, the recurrent cell takes two inputs — the current element of the sequence $\mathbf{x}_t$ and the hidden state from the previous step $\mathbf{h}_{t-1}$ — and produces a new hidden state:

$$\mathbf{h}_t = \tanh(\mathbf{W}_h \mathbf{h}_{t-1} + \mathbf{W}_x \mathbf{x}_t + \mathbf{b})$$

The new state mixes the previous state (through $\mathbf{W}_h$) with the new input (through $\mathbf{W}_x$), squashed through a $\tanh$ to keep it bounded. If the task needs an output at each step — say, predicting the next word — you read it off the hidden state with another linear map:

$$\mathbf{y}_t = \mathbf{W}_y \mathbf{h}_t + \mathbf{b}_y$$

You can picture the RNN by "unrolling" it across time — drawing one copy of the cell per time step, with the hidden state threaded from each copy to the next:

```{.mermaid caption="An unrolled recurrent network passes hidden state between three time steps, each receiving an input and producing an output."}
graph LR
    h0(["h0 in"]) --> rnn1[["RNN"]]
    x1["x1"] --> rnn1
    rnn1 --> y1(["y1"])
    rnn1 --> h1(["h1"])

    h1 --> rnn2[["RNN"]]
    x2["x2"] --> rnn2
    rnn2 --> y2(["y2"])
    rnn2 --> h2(["h2"])

    h2 --> rnn3[["RNN"]]
    x3["x3"] --> rnn3
    rnn3 --> y3(["y3"])
    rnn3 --> dots(["..."])
```

The crucial detail is that every box labelled `[RNN]` is the *same* box — the weight matrices $\mathbf{W}_h,$ $\mathbf{W}_x,$ and the bias are shared across all time steps. There is one set of parameters, applied repeatedly. This is exactly the parameter-sharing logic of a CNN, just applied along the time axis instead of across spatial positions: a CNN reuses a kernel at every location, an RNN reuses a cell at every step. The shared cell is what lets a single small network handle a sequence of any length.

For a numerical state trace, take the scalar recurrence $h_t=\tanh(0.5h_{t-1}+x_t)$, $h_0=0$, $x_1=1$ and $x_2=0$. Then $h_1=\tanh(1)\approx0.762$ and $h_2=\tanh(0.381)\approx0.363$. The second state retains information from the first input even though the second input is zero, but it is already attenuated. This is one illustrative parameter choice, not a universal memory length; gating changes the state update and can preserve a useful path for longer.

### Backpropagation Through Time

To train an RNN you unroll it across the full sequence of $T$ steps, which turns it into a (very deep, but weight-tied) feed-forward network, and then you run ordinary backpropagation over that unrolled graph. This procedure has a name — backpropagation through time, or BPTT — but mechanically it is just the chain rule applied to the unrolled network. Because every step shares the same weights, the gradient contributions from all $T$ steps are summed into a single update for each parameter.

The trouble shows up when you trace how a gradient at the end of the sequence reaches the beginning. The gradient of the loss with respect to an early hidden state has to pass back through every intervening step, and each step contributes a Jacobian factor:

With column-vector gradients, define $\mathbf{J}_t = \partial \mathbf{h}_t / \partial \mathbf{h}_{t-1}$. For a loss depending on the final state, the chain rule is

$$\nabla_{\mathbf{h}_0} \mathcal{L} = \mathbf{J}_1^{\top} \mathbf{J}_2^{\top} \cdots \mathbf{J}_T^{\top} \nabla_{\mathbf{h}_T} \mathcal{L}.$$

The rightmost factor acts first: the final-state gradient travels backwards through $\mathbf{J}_T^{\top}$, then each earlier transposed Jacobian. If losses also depend on intermediate states, their gradient contributions must be added along the way. The product of Jacobians is the source of the difficulty.

### The Vanishing Gradient Problem in RNNs

This is the vanishing/exploding gradient phenomenon from §4, and the recurrent structure is where it bites hardest. The reason is the product above. Each Jacobian $\frac{\partial \mathbf{h}_t}{\partial \mathbf{h}_{t-1}}$ folds in the derivative of the $\tanh$, whose maximum value is 1 and is typically well below that, multiplied by the recurrent weight matrix. The product depends on both the recurrent weights and the activation derivatives, as well as the directions propagated through the matrices. When the Jacobian norms are uniformly bounded below 1, the corresponding long-range contribution decays exponentially; large factors can contribute to explosion, but do not alone guarantee it in every direction. See [Pascanu, Mikolov and Bengio](https://arxiv.org/abs/1211.5063).

The practical consequence is sharp. If the long-range gradient contribution has vanished by the time it reaches an early step, the network receives little signal for learning that dependency. Vanilla RNNs can struggle to learn long dependencies; the effective span depends on the task, parameters and training procedure, not a universal number of steps. Exploding gradients, the other half of the same coin, are easier to patch with gradient clipping (cap the gradient norm), but vanishing gradients need an architectural fix. That fix is gating.

### LSTM

The Long Short-Term Memory network, or LSTM (Hochreiter & Schmidhuber, 1997), attacks the vanishing gradient at its root. It introduces a second piece of state alongside the hidden state: a **cell state** $\mathbf{c}_t$, designed as a kind of conveyor belt that runs straight through time with only gentle, mostly additive modifications. Because the cell state is updated by addition rather than repeated matrix multiplication, gradients can travel along it across many steps without being squeezed towards zero.

The LSTM controls what flows onto and off of that conveyor belt using three gates and a candidate update. Each gate is a small linear layer followed by a sigmoid $\sigma$, producing values between 0 and 1 that act as soft switches — 0 closes the gate, 1 opens it fully. Throughout, $[\mathbf{h}_{t-1}, \mathbf{x}_t]$ denotes the previous hidden state concatenated with the current input.

$$\mathbf{f}_t = \sigma(\mathbf{W}_f [\mathbf{h}_{t-1}, \mathbf{x}_t] + \mathbf{b}_f) \quad \text{(forget gate)}$$
$$\mathbf{i}_t = \sigma(\mathbf{W}_i [\mathbf{h}_{t-1}, \mathbf{x}_t] + \mathbf{b}_i) \quad \text{(input gate)}$$
$$\tilde{\mathbf{c}}_t = \tanh(\mathbf{W}_c [\mathbf{h}_{t-1}, \mathbf{x}_t] + \mathbf{b}_c) \quad \text{(candidate cell state)}$$
$$\mathbf{o}_t = \sigma(\mathbf{W}_o [\mathbf{h}_{t-1}, \mathbf{x}_t] + \mathbf{b}_o) \quad \text{(output gate)}$$

With those in hand, the cell state and hidden state update as:

$$\mathbf{c}_t = \mathbf{f}_t \odot \mathbf{c}_{t-1} + \mathbf{i}_t \odot \tilde{\mathbf{c}}_t$$
$$\mathbf{h}_t = \mathbf{o}_t \odot \tanh(\mathbf{c}_t)$$

Read the gates intuitively. The **forget gate** $\mathbf{f}_t$ looks at the current situation and decides, element by element, how much of the old cell state to keep — close to 1 means "hold on to this memory", close to 0 means "wipe it". The **input gate** $\mathbf{i}_t$ decides how much of the freshly computed candidate $\tilde{\mathbf{c}}_t$ to write into the cell state. Together these two lines say: the new memory is some of the old memory plus some new information, with the network learning how much of each. The **output gate** $\mathbf{o}_t$ then decides how much of the (now updated) cell state to expose as the hidden state that the rest of the network sees and that feeds the next step.

The additive cell update gives a direct path that can mitigate vanishing gradients. Look again at $\mathbf{c}_t = \mathbf{f}_t \odot \mathbf{c}_{t-1} + \mathbf{i}_t \odot \tilde{\mathbf{c}}_t$. When the forget gate is near 1, the cell state is carried forward almost unchanged, and the gradient flowing backward through $\mathbf{c}_t$ is multiplied by roughly $\mathbf{f}_t \approx 1$ at each step rather than by a shrinking $\tanh$ derivative. The network can *learn* to hold the forget gate open exactly when it needs to preserve information over a long span, which can preserve that direct gradient contribution for longer. This does not guarantee successful learning over arbitrary spans. The gate gives the network direct control over its own memory's gradient flow, which is what vanilla RNNs lacked.

A scalar gate calculation shows the direct path. Let $c_{t-1}=0.8$, forget gate $f_t=0.9$, input gate $i_t=0.2$ and candidate $\tilde c_t=0.5$. Then $c_t=0.9(0.8)+0.2(0.5)=0.82$: the old state contributes $0.72$ and the new candidate $0.10$. Holding the gates and candidate fixed to isolate the direct path, its derivative with respect to the previous cell state is $0.9$; two such steps retain a factor $0.9^2=0.81$. The complete derivative includes other paths because gates depend on the recurrent state, so this calculation is not a guarantee that the total gradient will remain near one.

### GRU

The Gated Recurrent Unit, or GRU (Cho et al., 2014), is a streamlined relative of the LSTM. It keeps the gating idea but uses only two gates and drops the separate cell state, folding everything into the hidden state.

$$\mathbf{r}_t = \sigma(\mathbf{W}_r [\mathbf{h}_{t-1}, \mathbf{x}_t] + \mathbf{b}_r) \quad \text{(reset gate)}$$
$$\mathbf{z}_t = \sigma(\mathbf{W}_z [\mathbf{h}_{t-1}, \mathbf{x}_t] + \mathbf{b}_z) \quad \text{(update gate)}$$
$$\tilde{\mathbf{h}}_t = \tanh(\mathbf{W}_h [\mathbf{r}_t \odot \mathbf{h}_{t-1}, \mathbf{x}_t] + \mathbf{b}_h)$$
$$\mathbf{h}_t = (1 - \mathbf{z}_t) \odot \mathbf{h}_{t-1} + \mathbf{z}_t \odot \tilde{\mathbf{h}}_t$$

The **reset gate** $\mathbf{r}_t$ controls how much of the previous hidden state feeds into the candidate $\tilde{\mathbf{h}}_t$ — closing it lets the cell ignore the past and react freshly to the current input. The **update gate** $\mathbf{z}_t$ does the LSTM's forget-and-input job in one step: the final hidden state is a convex blend of the old state and the new candidate, with $\mathbf{z}_t$ setting the mix. When $\mathbf{z}_t$ is near 0 the old state is carried through almost untouched, which is the same additive, gradient-preserving pathway the LSTM gets from its cell state.

With one fewer gate and no separate cell state, a GRU has fewer parameters than an LSTM and trains a little faster. In practice the two perform comparably on most tasks, and there is no universal winner. A GRU may be a useful smaller baseline, while an LSTM offers a separate cell state and output gate. Neither guarantees better long-range memory or lower latency on a given implementation; compare both on the task and target hardware.

### When RNNs Still Earn Their Place

An RNN can read an unbounded stream such as sensor telemetry while storing a fixed-size state. Its state memory is constant in the length of the history, although it can forget information. Dense causal attention (§7) can refer directly to earlier tokens, but the cost per new token grows with the prefix. For long sequences, compare recurrence with sparse attention or a [linear-attention formulation](https://proceedings.mlr.press/v119/katharopoulos20a.html). For edge deployment, measure memory on the device. For time series, compare a recurrent model with simpler and attention-based baselines on held-out sequences.

A **state-space model** (SSM) such as [Mamba](https://arxiv.org/abs/2312.00752) can combine a fixed-size recurrent state at inference with a parallel scan during training. Linear scaling in sequence length alone cannot establish which model is faster or more accurate on your workload.

```{=latex}
\Needspace{15\baselineskip}
```

### Code: An LSTM in Three Frameworks

Each classifier runs a single-layer LSTM over a sequence and maps its final hidden state to class logits. PyTorch selects the last layer of the hidden-state tensor with `h_n[-1]`. Flax selects the last time step of the output sequence with `out[:, -1]`. All three examples assume unpadded sequences of equal length. For padded batches, select the last valid step for each sequence using its length or a suitable mask. The last array position can otherwise refer to padding.

```python
# PyTorch
import torch
import torch.nn as nn

class LSTMClassifier(nn.Module):
    def __init__(self, input_size=16, hidden_size=64, num_classes=5):
        super().__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, batch_first=True)
        self.head = nn.Linear(hidden_size, num_classes)

    def forward(self, x):                 # x: (batch, seq_len, input_size)
        out, (h_n, c_n) = self.lstm(x)
        return self.head(h_n[-1])         # last layer's final hidden state

model = LSTMClassifier()
out = model(torch.randn(8, 20, 16))       # batch 8, 20 steps, 16 features
print(out.shape)  # (8, 5)
```

```{=latex}
\Needspace{10\baselineskip}
```

Keras wraps the whole recurrence in a single `LSTM` layer; by default it returns only the final step's output, so no manual indexing is needed.

```python
# TensorFlow / Keras
import tensorflow as tf
from tensorflow.keras import layers, Sequential

model = Sequential([
    layers.Input(shape=(20, 16)),         # 20 steps, 16 features per step
    layers.LSTM(64),                      # returns final hidden state only
    layers.Dense(5),                      # logits for 5 classes
])

out = model(tf.random.normal((8, 20, 16)))
print(out.shape)  # (8, 5)
```

Flax provides the LSTM as a *cell* that you scan over the time axis, which keeps the recurrence explicit and functional. `nn.RNN` wraps the cell and runs it across the sequence; parameters are initialised and applied separately, as always in the JAX style.

```python
# JAX (Flax linen)
import jax, jax.numpy as jnp
import flax.linen as nn

class LSTMClassifier(nn.Module):
    hidden_size: int = 64
    num_classes: int = 5

    @nn.compact
    def __call__(self, x):                # x: (batch, seq_len, features)
        rnn = nn.RNN(nn.LSTMCell(self.hidden_size))
        out = rnn(x)                      # (batch, seq_len, hidden_size)
        return nn.Dense(self.num_classes)(out[:, -1])   # final step

model = LSTMClassifier()
x = jnp.ones((8, 20, 16))
params = model.init(jax.random.PRNGKey(0), x)
out = model.apply(params, x)
print(out.shape)  # (8, 5)
```

---

## Attention and Transformers

The LSTM tamed the vanishing gradient, but it left a structural bottleneck in place. In a classic sequence-to-sequence setup — translate a sentence, summarise a paragraph — an encoder RNN reads the whole input and compresses it into its final hidden state $\mathbf{h}_T$, and then a decoder RNN must generate the entire output working only from that single fixed-size vector. Every nuance of a fifty-word source sentence has to be funnelled through one hidden state of a few hundred numbers. For short inputs this is fine; for long ones it is a genuine information bottleneck, and translation quality visibly degrades as sentences grow.

Attention removes the bottleneck. The insight is simple: instead of forcing the decoder to rely on one compressed summary, let it look back at *all* of the encoder's hidden states at every step of generation, and take a weighted combination of them where the weights reflect which parts of the input are relevant right now. Generating the verb? Attend heavily to the subject and the source verb. Generating a noun? Attend to the corresponding source noun. Nothing has to be crammed into a single vector, because the decoder can reach back to whatever it needs, whenever it needs it.

### The Attention Intuition

A clean mental model for attention is a soft dictionary lookup. An ordinary dictionary maps keys to values: you supply a key, find the matching entry, and get back its value. Attention does a soft version of this. You have a **query** $\mathbf{q}$ — a vector describing what you are currently looking for. You have a set of **keys** $\mathbf{k}_1, \ldots, \mathbf{k}_n$, one per item of context, each describing what that item is "about". And you have a set of **values** $\mathbf{v}_1, \ldots, \mathbf{v}_n$, the actual content of each item. Rather than retrieve a single exact match, attention measures how similar the query is to every key, turns those similarities into weights that sum to one, and returns the weighted average of the values. If the query strongly matches one key, the result is dominated by that key's value, approximating a hard lookup; if it matches several keys partially, the result blends their values. The whole thing is differentiable, which is the point — you can train it end to end with backpropagation.

### Scaled Dot-Product Attention

The transformer's specific form of attention packs all the queries, keys, and values into matrices — $\mathbf{Q}, \mathbf{K}, \mathbf{V}$, one row per position — and computes them all at once. First form the scaled score matrix:

$$\mathbf{S} = \frac{\mathbf{Q}\mathbf{K}^{\top}}{\sqrt{d_k}}.$$

Then turn each row of scores into weights and use those weights to average the values:

$$\operatorname{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \operatorname{softmax}(\mathbf{S})\mathbf{V}$$

Walk through it piece by piece. The product $\mathbf{Q}\mathbf{K}^{\top}$ computes a similarity score for every query against every key — entry $(i, j)$ is the dot product of query $i$ with key $j$, so the result is a matrix of shape (number of queries × number of keys). A large dot product contributes a high compatibility score; it depends on vector lengths as well as their relative direction, so it is not the same as cosine similarity. Dividing by $\sqrt{d_k}$, where $d_k$ is the dimension of the key vectors, is the "scaled" part, and it matters more than it looks. Under the illustrative assumption that query and key components are independent with mean zero and variance one, their dot product has variance $d_k$. Without scaling, its typical magnitude grows with dimension, which can push softmax into saturated regions with very small gradients. In saturation the softmax's gradients are tiny, and learning stalls. Under that assumption, dividing by $\sqrt{d_k}$ makes the score variance one; learned queries and keys need not satisfy it, so this is motivation rather than a guarantee against saturation. The assumption is stated in [Attention Is All You Need](https://arxiv.org/abs/1706.03762). The softmax then converts each row of scores into a probability distribution over the keys — non-negative weights summing to 1. Finally multiplying by $\mathbf{V}$ takes, for each query, the weighted average of the value vectors using those attention weights. Every operation here is smooth and differentiable, so gradients flow cleanly back through the weights to the queries, keys, and values.

It is worth distinguishing two uses of this same machinery. In **self-attention**, the queries, keys, and values all come from the same sequence — each token attends to every token in its own sequence, including itself, to build a context-aware representation. In **cross-attention**, the queries come from one sequence and the keys and values from another — this is how a decoder attends over an encoder's output, which is exactly the bottleneck-removing mechanism we started with.

For one numerical lookup, take a scalar query $q=1$, keys $k_1=0$, $k_2=\log 3$, values $v_1=2$, $v_2=10$, and $d_k=1$. The scores are $(0,\log 3)$, so softmax gives weights $(1/4,3/4)$ and the output is $(1/4)2+(3/4)10=8$. The second value dominates because its key scores higher. If the query becomes $q=0$, both scores are zero and the result is the equal mixture $6$. These are chosen projections, not an assertion that attention weights alone explain a model's decision.

### Attention Cost and Memory

For a sequence of $n$ tokens, dense self-attention forms a score for each query–key pair: $n^2$ scores before masking. Doubling a sequence from 1,024 to 2,048 tokens therefore changes that count from 1,048,576 to 4,194,304, four times as many. A causal mask removes future positions from the useful scores, but their number still grows quadratically. This count describes the attention calculation, not the whole model's runtime: projections, batch size, hardware, and implementation matter too.

The full score matrix need not be written to and read back from main accelerator memory. [FlashAttention](https://arxiv.org/abs/2205.14135) tiles the calculation and combines intermediate results while keeping blocks in faster on-chip memory. It computes the same mathematical dense attention, apart from floating-point rounding; it reduces memory traffic rather than making the number of dense pairs linear. Its measured speed depends on the implementation, sequence length, and device.



### Multi-Head Attention

A single attention operation produces one weighted view of the sequence, but one view is limiting — there are many different kinds of relationship a token might want to track at once. Multi-head attention runs $H$ attention operations in parallel, each with its own learned projection matrices, and combines the results. Each head first projects the queries, keys, and values into its own subspace, then attends within that subspace:

$$\mathrm{head}_i = \operatorname{Attention}(\mathbf{Q}\mathbf{W}_Q^{(i)}, \mathbf{K}\mathbf{W}_K^{(i)}, \mathbf{V}\mathbf{W}_V^{(i)})$$

The heads' outputs are concatenated and passed through a final projection $\mathbf{W}_O$ that mixes them back into a single representation:

$$\operatorname{MultiHead}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \operatorname{Concat}(\mathrm{head}_1, \ldots, \mathrm{head}_H)\mathbf{W}_O$$

The motivation is that different heads can specialise. With separate projections, one head is free to learn syntactic relationships — matching a verb to its subject — while another tracks something semantic, like coreference between a pronoun and the noun it refers to, and a third attends to nearby tokens for local context. They run concurrently and independently, and the final projection blends their distinct perspectives into the output. In practice the per-head dimension is set to $d_{\mathrm{model}} / H$, so that splitting $d_{\mathrm{model}}$ across $H$ heads keeps the total computation roughly the same as a single full-width attention — you get the diversity of multiple heads with roughly the same attention compute as a single head.

Autoregressive generation has a different reuse opportunity. After processing a prefix, a **key/value cache** stores each layer's keys and values for past tokens so that the next token can attend to them without recomputing those projections. As the prefix grows, the cache grows too, and the new query still reads the stored context. **Grouped-query attention** (GQA) reduces cache storage by letting several query heads share each key/value head. With four query heads and two key/value heads of equal dimension, for example, two queries share each key/value pair: storing keys and values takes half as many head-sized vectors per token as four separate key/value heads. The query outputs remain separate. This does not halve all model memory or guarantee twice the speed; quality and latency depend on the model and workload. The [GQA paper](https://arxiv.org/abs/2305.13245) studies this trade-off.

### Positional Encoding

Self-attention has a property that is both a feature and a problem: it is permutation-equivariant. Because attention computes weighted sums over a *set* of keys and values, with no inherent notion of which came first, shuffling the input tokens produces an identically shuffled output and changes nothing else. The model literally cannot tell "dog bites man" from "man bites dog" on the basis of attention alone — both have the same tokens, and order is invisible to the mechanism. That is fatal for language, where order is meaning.

The fix is to inject position information directly into the token representations, by adding a **positional encoding** $\mathrm{PE}_t$ to each token's embedding before it enters the first attention layer. Now two tokens with the same word but different positions carry different vectors, and attention can pick up on the difference. The original transformer (Vaswani et al., 2017) used a fixed, hand-designed scheme of sinusoids at geometrically spaced frequencies:

$$\mathrm{PE}_{(t, 2i)} = \sin\!\left(\frac{t}{10000^{2i/d_{\mathrm{model}}}}\right), \quad \mathrm{PE}_{(t, 2i+1)} = \cos\!\left(\frac{t}{10000^{2i/d_{\mathrm{model}}}}\right)$$

Each dimension of the encoding is a sinusoid, with low dimensions varying quickly across positions and high dimensions varying slowly, so the full vector gives every position a unique fingerprint. The reasons for choosing sinusoids are practical. They are fixed rather than learned, so they add no parameters. The functions are defined beyond the positions seen in training, so the encoding can be computed for longer sequences; that does not guarantee that the trained model will generalise to them. And they encode relative position implicitly: because of the trigonometric identities, the encoding of position $t + k$ is a fixed linear function of the encoding at $t$, so the model can learn to attend "three tokens back" in a position-independent way. Learned positional embeddings — just a trainable vector per position — are a common alternative that often matches or slightly exceeds sinusoidal encodings in practice, at the cost of not extrapolating beyond the trained length.

The original [LLaMA](https://arxiv.org/abs/2302.13971) uses **RoPE** (Rotary Position Embedding). Instead of adding a positional vector, RoPE *rotates* the query and key vectors by an angle proportional to their position before the dot product. Because the dot product of two rotated vectors depends only on the difference of their rotation angles, relative position falls out of the attention scores naturally, and it does so without an additive position vector. The ability to compute a rotation at a longer position does not guarantee that a trained model will generalise to longer sequences. Evaluate retrieval and task performance at the required lengths; a [study of positional encodings](https://arxiv.org/abs/2305.19466) found substantial differences in length generalisation on its tested tasks.

A model's advertised maximum context is an input limit, not a guarantee that it can use every fact in that context. Consider a controlled test that places an answer-bearing fact near the beginning, middle, and end of passages at several lengths. First ask the model to retrieve the fact; then ask it to apply the fact to a separate reasoning question. Record the model, prompt, context length, position, retrieval accuracy, and task accuracy. A system can retrieve the fact yet fail to use it: [a long-context study](https://aclanthology.org/2025.findings-emnlp.1264/) reports performance degradation in its tested tasks even when retrieval is controlled. This proposed comparison is illustrative; it makes no claim about a particular model's score.

A held-out test is informative only to the extent that it is independent of model development. **Contamination** occurs when evaluation material or its answers have entered training or influenced selection, potentially inflating measured performance. [Jiang and colleagues](https://arxiv.org/abs/2401.06059) study input and answer contamination in controlled pre-training experiments. Check known training data for exact and near overlap where possible, reserve new task-specific examples, and report unknown provenance and uncertainty; a text-overlap check cannot prove the absence of all contamination. Multiple examples and confidence intervals are needed before extending the toy context test to a broader claim.

### The Full Transformer Architecture

The [original transformer](https://arxiv.org/abs/1706.03762) has two stacks. Follow the two branches to cross-attention. The encoder reads the input once, and each decoder block draws on the resulting states while predicting from the output prefix. The diagram shows one pass through a decoder block, omitting residual connections and normalisation for clarity.

```{.mermaid caption="Encoder states provide keys and values for cross-attention. The masked decoder supplies queries and predicts the next token."}
flowchart TB
    ei["Input tokens<br/>Embedding + position"] --> enc["N encoder blocks<br/>Self-attention, then<br/>feed-forward layer"]
    di["Shifted output tokens<br/>Embedding + position"] --> dec["Each decoder block<br/>Masked self-attention"]
    dec -- "Queries" --> cross["Cross-attention, then<br/>feed-forward layer"]
    enc -- "Keys and values" --> cross
    cross --> out["After N decoder blocks<br/>Linear map and softmax<br/>Next-token probabilities"]
```

Each encoder block has two sub-layers: a multi-head self-attention over the input sequence, followed by a position-wise feed-forward network. Each decoder block has three: a *masked* multi-head self-attention over the output generated so far (masked so it cannot peek at future tokens, explained below), a cross-attention whose queries come from the decoder and whose keys and values come from the encoder's output, and a feed-forward network. Stack $N$ of each (the original paper used $N = 6$).

The feed-forward network is two linear layers with a ReLU between them, applied independently to every position:

$$\operatorname{FFN}(\mathbf{x}) = \max(0, \mathbf{x}\mathbf{W}_1 + \mathbf{b}_1)\mathbf{W}_2 + \mathbf{b}_2$$

It is "position-wise" because the same FFN is applied to each token's vector separately, with no interaction between positions — all the cross-position mixing already happened in the attention sub-layer, and the FFN's job is to transform each token's representation on its own. The inner dimension is conventionally four times the model dimension, $d_{\mathrm{ff}} = 4 \times d_{\mathrm{model}}$, giving the block extra capacity to process what attention gathered. That is the 2017 formulation; the original LLaMA replaces the plain ReLU FFN with **SwiGLU** — a gated variant that multiplies two linear projections together, one passed through a Swish activation — and shrinks the inner dimension to roughly $d_{\mathrm{ff}} \approx \frac{8}{3} d_{\mathrm{model}}$ to keep the parameter count comparable despite the extra projection. It is the same one-line footnote as RoPE and pre-LN elsewhere in this section: the mechanism above is the textbook version, and production models have since tweaked it.

A **mixture of experts** (MoE) changes the feed-forward part of some blocks: a router selects a small subset of feed-forward networks, or experts, for each token, and their outputs are combined. For example, a layer with eight experts might route one token to two of them. The total parameters include all eight experts, while the active expert parameters for that token are those of the selected two; attention, the router, and any shared components also perform work. Sparse activation can increase capacity without executing every expert for every token, but the experts still occupy storage, and uneven routing, communication, and hardware affect actual cost. [Switch Transformers](https://www.jmlr.org/papers/v23/21-0998.html) gives a concrete routing design; it does not imply a universal wall-clock advantage.

Every sub-layer is wrapped in a residual connection and a layer normalisation, in the form $\operatorname{LayerNorm}(\mathbf{x} + \operatorname{Sublayer}(\mathbf{x}))$. The residual gives gradients a route around the sublayer, helping optimisation in deep stacks. In this post-LN form the gradient along that route still passes through layer normalisation, so the shortcut is not an unmodified identity path and does not guarantee against vanishing gradients. The pre-LN alternative below leaves the residual path outside the normalisation.

### Layer Normalisation

Transformers normalise with layer normalisation rather than the batch normalisation of §4, and the difference is which dimension you normalise over. Batch norm computes its mean and variance over the batch dimension — across all the examples in a mini-batch, for each feature. Layer norm instead computes them over the feature dimension, independently for each single example:

$$\operatorname{LayerNorm}(\mathbf{x}) = \gamma \odot \frac{\mathbf{x} - \mu}{\sqrt{\sigma^2 + \varepsilon}} + \beta$$

where $\mu$ and $\sigma$ are the mean and standard deviation of the features of that one example, $\varepsilon$ is a small constant for numerical stability, and $\gamma,$ $\beta$ are learned per-feature scale and shift. Normalising per-example is a much better fit for sequence models. Batch norm's statistics depend on the other examples in the batch, which is awkward when sequences have different lengths and when batches are small, and it behaves differently between training and inference because it must track running statistics. Layer norm sidesteps all of that — each token is normalised using only its own features, so it is independent of batch size, length, and the train/inference distinction.

The original transformer used **post-LN**, normalising after the residual addition. A **pre-LN** block instead computes $\mathbf{x} + \operatorname{Sublayer}(\operatorname{LayerNorm}(\mathbf{x}))$. The skip path now bypasses normalisation too. [Xiong and colleagues](https://arxiv.org/abs/2002.04745) studied how placement affects gradients at initialisation and found that pre-LN could train without warmup in their experiments. Check stability with the actual depth, optimiser, and schedule.

### BERT Versus GPT

Two model families took the transformer in different directions, and the contrast is the clearest way to understand what the architecture's two halves are each good for. Both use the same building blocks; they differ in which half they keep and what objective they train on.

**BERT** — Bidirectional Encoder Representations from Transformers (Devlin et al., 2018) — keeps only the encoder stack. One of its training objectives is masked language modelling (MLM): select about 15% of token positions for prediction; BERT replaces 80% of selected tokens with `[MASK]`, 10% with a random token and leaves 10% unchanged, while predicting the original tokens from context. Because it is an encoder with unmasked self-attention, each token attends to the full sentence — every other token to its left *and* its right. That bidirectionality is the whole point: to fill in a blank well you want context from both sides, and BERT's representations are built from both. This makes BERT strong at tasks that require *understanding* a complete piece of text — classification, named-entity recognition, extractive question answering — where you have the whole input available and want a rich representation of it. What BERT cannot do naturally is generate text left to right, because it was never trained to predict the next token from only the past.

**GPT** — Generative Pre-trained Transformer (Radford et al., 2018) — keeps only the decoder stack, and trains on the causal language model objective: predict the next token given all the tokens before it. This is autoregressive generation, and it is what makes GPT a text generator — completion, summarisation, dialogue all reduce to repeatedly predicting the next token and feeding it back in. The catch is that during training the model must never see the future tokens it is supposed to predict, which is enforced by *causal masking*. Inside the self-attention, after computing the score matrix $\mathbf{Q}\mathbf{K}^{\top}$, you set every entry in the upper triangle — every score where a query at position $t$ would attend to a key at a later position $t' > t$ — to $-\infty$ before the softmax. Softmax turns $-\infty$ into a weight of zero, so token $t$ can attend only to itself and the tokens before it, never ahead. This is why GPT is unidirectional: it sees only left context, which is exactly the constraint that makes left-to-right generation well-defined.

Compare the information available at one token. BERT can use the following words to reconstruct a selected word. A causal decoder has to predict what comes next without them. Section 8 connects that difference to the choice of a pretrained model.

### Code: Self-Attention in Three Frameworks

Each example uses one attention head. Softmax normalises each query's scaled scores across keys before the weighted sum of values. With no causal mask, later positions remain visible. For autoregression, mask future scores before softmax.

```python
# PyTorch
import torch
import torch.nn as nn
import torch.nn.functional as F

class SelfAttention(nn.Module):
    def __init__(self, d_model, d_k):
        super().__init__()
        self.q = nn.Linear(d_model, d_k)
        self.k = nn.Linear(d_model, d_k)
        self.v = nn.Linear(d_model, d_k)
        self.d_k = d_k

    def forward(self, x):                          # x: (batch, seq, d_model)
        Q, K, V = self.q(x), self.k(x), self.v(x)
        scores = Q @ K.transpose(-2, -1) / self.d_k ** 0.5
        weights = F.softmax(scores, dim=-1)        # (batch, seq, seq)
        return weights @ V                         # (batch, seq, d_k)

attn = SelfAttention(d_model=32, d_k=16)
out = attn(torch.randn(8, 10, 32))                 # batch 8, seq 10
print(out.shape)  # (8, 10, 16)
```

```{=latex}
\Needspace{11\baselineskip}
```

Keras declares the three projections as `Dense` layers in `__init__`. The `call` method applies them to the same input. `tf.matmul` with `transpose_b=True` transposes the key matrix within each batch item before the score calculation.

```python
# TensorFlow / Keras
import tensorflow as tf
from tensorflow.keras import layers

class SelfAttention(layers.Layer):
    def __init__(self, d_k):
        super().__init__()
        self.q = layers.Dense(d_k)
        self.k = layers.Dense(d_k)
        self.v = layers.Dense(d_k)
        self.d_k = d_k

    def call(self, x):                             # x: (batch, seq, d_model)
        Q, K, V = self.q(x), self.k(x), self.v(x)
        scores = tf.matmul(Q, K, transpose_b=True) / self.d_k ** 0.5
        weights = tf.nn.softmax(scores, axis=-1)   # (batch, seq, seq)
        return tf.matmul(weights, V)               # (batch, seq, d_k)

attn = SelfAttention(d_k=16)
out = attn(tf.random.normal((8, 10, 32)))
print(out.shape)  # (8, 10, 16)
```

In Flax the same logic lives in a `@nn.compact` `__call__`, with the three `nn.Dense` projections declared inline and `jax.nn.softmax` doing the normalisation; parameters are initialised and applied explicitly as always.

```python
# JAX (Flax linen)
import jax, jax.numpy as jnp
import flax.linen as nn

class SelfAttention(nn.Module):
    d_k: int

    @nn.compact
    def __call__(self, x):                         # x: (batch, seq, d_model)
        Q = nn.Dense(self.d_k)(x)
        K = nn.Dense(self.d_k)(x)
        V = nn.Dense(self.d_k)(x)
        scores = Q @ jnp.swapaxes(K, -2, -1) / self.d_k ** 0.5
        weights = jax.nn.softmax(scores, axis=-1)  # (batch, seq, seq)
        return weights @ V                         # (batch, seq, d_k)

attn = SelfAttention(d_k=16)
x = jnp.ones((8, 10, 32))
params = attn.init(jax.random.PRNGKey(0), x)
out = attn.apply(params, x)
print(out.shape)  # (8, 10, 16)
```
## Large Language Models

This section follows transformer-based language models. Token embeddings and position information enter the stack from §7. Attention mixes information across the permitted positions. A final projection and softmax give probabilities over the vocabulary. What a prediction means depends on which tokens the model could see during training and which ones it had to predict.

Follow the decisions from tokenisation and pretraining through scaling, task adaptation, and evaluation. Keep measured behaviour separate from proposed explanations. The [GPT-4 technical report, §2](https://arxiv.org/abs/2303.08774) describes a transformer-style model trained to predict the next token, but withholds detailed architecture and training information. Its coding results alone cannot tell us which layers or training choices produced them. Even the apparent onset of a capability can depend on the scoring rule.

### Tokenisation: The Model Never Sees Text

Before any of the math in §7 can run, you have to turn a string into a sequence of integers. This step is more consequential than it looks, and it is the first place things quietly go wrong.

The obvious approach — one token per word — collapses immediately at scale. English alone has hundreds of thousands of word forms once you count every inflection ("run", "runs", "running", "ran"), every proper noun, every misspelling, every bit of code and markup that shows up in a web crawl. A word-level vocabulary that covered real internet text would need to be enormous, and it would still fail the moment it met a word it had never seen — the out-of-vocabulary problem. Worse, it would treat "running" and "run" as two unrelated atoms with no shared structure, throwing away the very regularity that makes language learnable. The model would have to learn the meaning of "running" from scratch even after it had thoroughly learned "run".

One way to build a subword vocabulary is **Byte Pair Encoding** (BPE). In the character-level illustration below, count adjacent pairs within words and merge a most frequent pair. Repeat the count after each merge. The pairs `e s` and `l o` each occur twice at the start, so we need a tie-breaking rule. Here we favour `e s` and then `es t`. Adding one more `low` would favour `l o` over `e s`. Each merge adds a vocabulary entry until we reach the chosen vocabulary size. Frequent words may become single tokens while rarer ones share fragments. A character outside the initial alphabet needs a fallback. Byte-level BPE starts with byte values, so it can represent any UTF-8 input.

```{=latex}
\Needspace{11\baselineskip}
```

```text
# BPE merge, conceptually, on a tiny corpus
# Start (characters):   l o w   l o w e r   n e w e s t   w i d e s t
# Most frequent pair "e s" -> merge to "es"
#                       l o w   l o w e r   n e w es t   w i d es t
# Next "es t" -> "est"
#                       l o w   l o w e r   n e w est   w i d est
# Next "l o" -> "lo", then "lo w" -> "low", and so on.
# Frequent substrings become single tokens; rare ones stay fragmented.
```

A couple of close relatives are worth knowing by name. **WordPiece**, used by BERT, also uses a subword vocabulary; in BERT-style tokenisation, a word is segmented using longest available matches, with an unknown-token fallback when it cannot be represented. Training and pre-tokenisation details depend on the implementation. See [Fast WordPiece Tokenization](https://arxiv.org/abs/2012.15524) for the tokenisation procedure. **SentencePiece** is a toolkit that can train BPE or unigram subword models directly on raw sentences, treating whitespace as a symbol rather than requiring an external word tokenizer. Pre-tokenisation is a design choice of a pipeline, not a requirement of the BPE algorithm. Byte-level BPE is another approach that can represent text across writing systems. See [SentencePiece](https://arxiv.org/abs/1808.06226) and [byte-level subwords](https://arxiv.org/abs/1909.03341).

Here is the consequence that bites people. The model never sees your text. It sees token IDs, and those IDs are an artefact of whatever the tokeniser decided. Token segmentation is one factor that can make arithmetic harder for an LLM; it is not a complete explanation of arithmetic errors. The string "1234" might be a single token, or "12" + "34", or "1" + "2" + "3" + "4", depending entirely on which digit substrings happened to be frequent in the tokeniser's training corpus. The model has to learn addition on top of a representation that chops numbers into inconsistent chunks, and the chunking changes with context. When an LLM flubs a multiplication, the failure often started here, before the first attention layer ever ran. Tokenisation changes the units the model processes. It is not inherently lossy: whether original text can be recovered depends on the tokenizer and any normalisation or unknown-token handling applied before encoding.

### Pre-Training Objectives

Text itself supplies targets for self-supervised training. Compare two ways of choosing the target and the context the model can use to predict it.

The **Causal Language Model** objective (GPT-style) is to predict the next token given everything before it. You sweep through the corpus and, at every position, ask the model for a distribution over the next token, then penalise it for the probability it assigned to the token that actually came next. Here $p_\theta(x_t\mid x_1,\ldots,x_{t-1})$ is the probability that a model with parameters $\theta$ gives token $x_t$ given the preceding tokens. The loss over a sequence of length $T$ is

$$\mathcal{L}_{\mathrm{CLM}} = -\sum_{t=1}^{T} \log p_\theta(x_t \mid x_1, \ldots, x_{t-1}).$$

The "causal" part is enforced by the attention mask from §7 — each position can attend only to positions at or before it, never ahead — so the model genuinely has to predict, not peek. Every token in the corpus is a free training example, which is what makes this scale so well.

The **Masked Language Model** objective (BERT-style) instead corrupts the input and asks the model to repair it. In BERT, choose about 15% of positions for prediction; replace selected tokens with `[MASK]` 80% of the time, a random token 10% of the time, and the original token 10% of the time. Train the model to recover the original selected tokens using context from both sides. See the [BERT paper](https://arxiv.org/abs/1810.04805). The loss is computed only over the selected positions $\mathcal{M}$:

$$\mathcal{L}_{\mathrm{MLM}} = -\sum_{t \in \mathcal{M}} \log p_\theta(x_t \mid \mathbf{x}_{\backslash \mathcal{M}}),$$

where $\mathbf{x}_{\backslash \mathcal{M}}$ is shorthand for the corrupted input; in BERT it may retain some selected tokens unchanged. There is no causal mask here; the model sees the whole sequence at once and reads left-and-right context to fill the gap.

For left-to-right generation, a causal model such as [GPT-3](https://arxiv.org/abs/2005.14165) supplies just the conditional distribution needed at each step. Sample one token, append it, and repeat. For tagging an ambiguous word in a complete sentence, a bidirectional encoder such as BERT can exploit context on both sides. Its masked objective gives no direct training for ordinary left-to-right continuation. These are starting points for evaluating a downstream task.

### Scaling Laws

[Kaplan and colleagues](https://arxiv.org/abs/2001.08361) fitted approximate power laws to test loss as they varied parameter count, data, and compute. A power law gives a straight line on logarithmic axes, useful for forecasting from smaller runs. Check a forecast on withheld runs before extrapolating beyond the measured range. Changing the objective or data can change the curve.

For a training budget $C$, one of their fits allocated growth unevenly between model size $N$ and data $D$, roughly $N \propto C^{0.73}$ and $D \propto C^{0.27}$. The later [Chinchilla study](https://arxiv.org/abs/2203.15556) found that both should grow at similar rates in its experiments. Its rule of thumb of about 20 tokens per parameter gives 1.4 trillion tokens for a 70-billion-parameter model. The 175-billion-parameter GPT-3 saw 300 billion tokens, well below that ratio. Different data, architectures, and inference budgets can change the preferred allocation.

A smaller model trained on more tokens can match a larger one on a given task. That can reduce computation per token, yet the saving per request depends on prompt and response lengths, batching, memory traffic, and hardware. Measure cost and latency at the quality target on representative requests. Include expected traffic when weighing a longer training run against possible savings at inference.

### Fine-Tuning: Adapting Without Retraining

Start with the pretraining objective. A causal model predicts the next token and can learn to summarise from document–summary pairs. A masked encoder can supply features for a new classification head trained on labelled documents. With **full fine-tuning** you update all parameters on the task data. This can require substantial optimiser memory and a separate model copy per task. Check older tasks as well as the new one because specialisation can erode earlier capabilities, a risk called **catastrophic forgetting**.

[**LoRA** (Low-Rank Adaptation)](https://arxiv.org/abs/2106.09685) tests whether a low-rank update suffices for the task. Freeze the pre-trained weight matrix $\mathbf{W}_0 \in \mathbb{R}^{d \times k}$ entirely. Alongside it, learn a correction expressed as a product of two thin matrices,

$$\mathbf{W}_0 + \Delta\mathbf{W} = \mathbf{W}_0 + \mathbf{B}\mathbf{A}, \qquad \mathbf{B} \in \mathbb{R}^{d \times r}, \quad \mathbf{A} \in \mathbb{R}^{r \times k}, \quad r \ll \min(d, k),$$

and train only $\mathbf{A}$ and $\mathbf{B}$. Because the rank $r$ is small — typically 4 to 64 — the number of trainable parameters collapses. The ratio for one matrix is $dk/[r(d+k)]$. For a $4096 \times 4096$ matrix and $r=4$, the update has 32,768 parameters rather than 16,777,216: a 512-fold reduction. The overall saving depends on which matrices are adapted and which other parameters remain trainable. When the implementation permits, merge $\mathbf{B}\mathbf{A}$ into $\mathbf{W}_0$ before inference to avoid a separate matrix product. Compare held-out performance with full fine-tuning to see what the parameter saving costs.

**Prefix tuning** is a different lever on the same goal. Freeze the pretrained model and learn a sequence of continuous prefix vectors that the model can attend to. The original [prefix-tuning method](https://aclanthology.org/2021.acl-long.353/) optimises prefix activations at every transformer layer; learning only input-level virtual-token embeddings is a related, simpler form of prompt tuning. The learned prefix steers behaviour without updating the base weights, but it consumes attention context and its parameter count and effectiveness depend on prefix length, architecture and task.

### RLHF: From Completion to Instruction-Following

A pre-trained CLM model completes text. That is not the same as being helpful. Ask a raw pre-trained model "What is the capital of France?" and a plausible continuation is another question — because in the training data, questions are often followed by more questions — rather than "Paris." The model is doing its job perfectly; its job just isn't what you wanted. **Reinforcement Learning from Human Feedback** (RLHF) offers one influential recipe for closing that gap. The following three-stage version is an important example, not a mandatory pipeline for every model.

The first is **supervised fine-tuning** (SFT). Collect demonstrations of the behaviour you want — prompts paired with high-quality human-written responses — and fine-tune the pre-trained model on them with the ordinary CLM objective. This alone gets you a model that responds to instructions instead of merely continuing them. But demonstrations are expensive and they only show good behaviour; they don't tell the model how wrong a bad answer is, or let it learn from comparisons.

The second stage trains a **reward model** to supply that comparative signal cheaply. For a given prompt, sample two completions $(y_1, y_2)$ from the SFT model and ask a human which one is better. Ranking two options is far easier and more consistent for annotators than writing a gold answer or scoring on an absolute scale. Train a reward model $r_\phi(\mathbf{x}, \mathbf{y})$ — usually the SFT model with a scalar head bolted on — to predict these preferences, using the Bradley-Terry loss

$$\mathcal{L}_{RM} = -\log \sigma\big(r_\phi(\mathbf{x}, y_w) - r_\phi(\mathbf{x}, y_l)\big),$$

where $y_w$ is the preferred ("winning") completion and $y_l$ the rejected one. This pushes the reward of the preferred output above the rejected one by a margin that the sigmoid turns into a probability. Once trained, the reward model can score any new output without a human in the loop, which is what makes the next stage affordable.

The third stage is **policy optimisation**. A policy $\pi_\theta$ gives a distribution over responses to a prompt. One approach uses Proximal Policy Optimisation (PPO) to maximise a regularised reward. For a fixed prompt $\mathbf{x}$, draw responses $\mathbf{y}$ from the policy. The expectation $\mathbb{E}$ averages over these draws, weighting each possible response by its probability. Suppressing the prompt in the policy notation, the objective for this prompt is

$$J_{\mathrm{RLHF}}(\theta) = \mathbb{E}\big[r_\phi(\mathbf{x}, \mathbf{y})\big] - \beta \cdot \operatorname{KL}\big[\pi_\theta \| \pi_{\mathrm{SFT}}\big].$$

The first term rewards responses that score well. The second penalises departure from the supervised policy $\pi_{\mathrm{SFT}}$, with strength $\beta \ge 0$. The **Kullback–Leibler (KL) divergence** from a distribution $q$ to a reference $p$ is the average log ratio under $q$,

$$\operatorname{KL}(q\|p)=\mathbb E_q[\log q-\log p].$$

Here we evaluate both probabilities at the same response and average using the new policy. The divergence is non-negative and vanishes for matching distributions. If $p$ assigns zero probability to an event of positive $q$ probability, the divergence is infinite. For continuous variables we use densities in the ratio and integrate the weighted values. Average the policy objective across training prompts to include different contexts.

The reward model is an imperfect proxy for human preference — it was trained on finite data and has blind spots. If the policy optimises the reward freely, it can find and exploit those blind spots. This is **reward hacking**: the policy may discover outputs that score highly on the reward model while being less useful to a human, for example by exploiting a length bias. A KL penalty makes deviations from the SFT policy costly and can mitigate over-optimisation; it does not guarantee that reward hacking is prevented or that helpfulness improves. Its strength must be tuned and the resulting model evaluated against independent human judgements. The [InstructGPT study](https://arxiv.org/abs/2203.02155) uses such a penalty to mitigate over-optimisation.

### Other Post-Training Signals and Inference-Time Computation

The three-stage RLHF recipe separates preference modelling from policy optimisation, but a preference need not be converted into a separately trained reward model. **Direct preference optimisation** (DPO) trains the policy directly on pairs of preferred and rejected completions. Its loss increases the preferred completion's relative likelihood compared with a fixed reference policy, without a separate reward-model training stage or an online reinforcement-learning loop. The reference matters: the comparison is relative to what the starting policy already favoured, not simply an instruction to assign probability one to every chosen answer. DPO follows from a particular preference model and regularised objective; its data can still encode inconsistent preferences or undesirable biases. See [Rafailov and colleagues](https://arxiv.org/abs/2305.18290).

A different signal is a **verifiable reward**. Suppose a prompt asks for $2+3$ and two candidate completions give `5` and `7`. A preference label might select the clearly explained answer, while an arithmetic checker can assign reward 1 to `5` and 0 to `7`. A policy can be trained to increase expected reward for tasks where a correct outcome can be checked. The verifier measures whatever its rule encodes, however: a checker that only tests whether the response contains the character `5` would also reward `5 is not the answer; the answer is 7`. Better parsing and independent, varied tests reduce that failure, but a passing test still establishes only the property it checks. Many useful questions have no cheap, complete verifier at all. The [DeepSeek-R1 report](https://arxiv.org/abs/2501.12948) describes rule-based rewards in reasoning training; its R1-Zero experiment and the later multi-stage R1 recipe are distinct, and neither means that every model uses this recipe.

Separate those weight updates from spending more computation **at inference**. With the trained weights fixed, a system can generate several candidate solutions and use a checker or learned verifier to select one. In the arithmetic example, a correct checker selects `5` from the two candidates, but cannot select it if neither candidate contains a valid answer. A flawed checker may select the wrong one, and extra samples cost time and computation. Generating a longer intermediate explanation is another way to spend inference compute; it does not by itself update the weights or prove that the explanation faithfully reveals how the model produced its answer. Search, the verifier and the task all affect whether extra computation helps. [Snell and colleagues](https://arxiv.org/abs/2408.03314) study different allocations of this computation rather than assuming that a larger budget always gives the best return.

### Bounded Self-Improvement and Offline Rehearsal

A model's context, its numerical weights and the software that calls it are different places to make a change. Reading a correction in a prompt changes the context used for that response; it does not ordinarily rewrite the weights. Training on the correction can change the weights. An agent can also change the surrounding code or prompts without changing the model itself. Calling all three "learning" hides which result persists and what must be evaluated.

One bounded form of **recursive self-improvement** uses successive training rounds to improve a model using outputs from an earlier round. A **self-rewarding** experiment starts with a model trained on seed examples. It generates candidate responses, scores them with its own model-as-judge prompt, forms preferred and rejected pairs, and uses those pairs for another DPO training round. The resulting model can then produce and score candidates for the next round. [Yuan and colleagues](https://arxiv.org/abs/2401.10020) report improvements on their evaluated instruction-following and judging measures; their main setup also uses a fixed model to generate prompts, so "self-rewarding" does not mean the whole process arose without outside choices. A judge can repeat its own biases, and repeatedly optimising its score can make that proxy less informative. Independent held-out tasks and human assessment help determine whether the update improves the intended behaviour. This is a finite, human-designed training experiment, not evidence that an unconstrained system will keep improving indefinitely.

A related research problem is **continual learning**: can a model acquire new information without losing earlier abilities? Imagine an assistant exposed to a new collection of technical terms. Simply placing the terms in its current context may help this response but does not normally preserve them in its weights. An offline rehearsal procedure instead constructs training examples from earlier and new material, updates selected weights, then measures both the new terminology and held-out older tasks. Compare that result with a model updated on new material alone: higher new-task accuracy is less useful if old-task performance collapses. This is a proposed evaluation design, not a measured result.

The 2026 preprint [*Language Models Need Sleep*](https://arxiv.org/abs/2606.03979) studies one experimental version of this idea. Its consolidation stage distils information into expanded model parameters; a separate "dreaming" stage generates synthetic examples, selects candidates and tests updates. The authors report results on their chosen continual-learning and reasoning evaluations, with consolidation also tested separately. The particular architecture, training rules, data selection and evaluations are part of the method; the study does not establish that deployed language models generally learn continually, or that a model experiences biological sleep. Synthetic rehearsal can propagate errors or omit older knowledge, so performance and forgetting still require independent measurement. "Dreaming" is a metaphor for an offline computational process here; it also has other meanings in model-based reinforcement learning, which is outside this primer's scope.

### Emergent Capabilities and Measurement

Models trained at different scales can perform differently on tasks for which they were not explicitly given task-specific examples. For instance, **few-shot learning** presents examples in the prompt without updating weights, and a model may apply the pattern to a new item. Some reported task scores rise sharply as scale increases; [Wei and colleagues](https://arxiv.org/abs/2206.07682) described such observed transitions as emergent abilities. That observation does not by itself identify what changed inside the model or establish that a capability appeared from nothing.

The measurement can change the shape of the curve. Imagine the same four-character answers from three models achieve average per-character accuracy of 50%, 75% and 90%, but none of the first model's answers, one quarter of the second model's and three quarters of the third model's are entirely correct. A per-character score shows gradual improvement; exact-match scores of 0%, 25% and 75% look much sharper. These are illustrative outcomes, not a claim that one follows mathematically from the other without assumptions about correlated errors. Exact match is appropriate if a single wrong character makes the answer unusable, but it answers a different question from partial credit. [Schaeffer and colleagues](https://arxiv.org/abs/2304.15004) show that metric choice can produce apparent abruptness in studied examples. That does not prove that every transition is a metric artefact: report the metric, uncertainty, data and evaluation conditions, and avoid treating either interpretation as settled for every task.

For how these models are actually put to work — wrapped in loops that call tools, hold memory across steps, and execute multi-step workflows as agents — see the AI Agents Primer in this collection (`../primer_building_ai_agents/primer_ai_agents_comprehensive.md`). This section covered what an LLM *is*; that one covers what you *do* with it.

## Variational Autoencoders

Generative modelling is the problem of learning a distribution well enough to draw new samples from it — new faces, new sentences, new molecules. The next three sections develop three useful approaches: variational autoencoders, generative adversarial networks, and diffusion models. They use different objectives and make different trade-offs in sample quality, diversity, optimisation, and speed. They are not an exhaustive taxonomy: autoregressive models can generate images as well as text, for example, as in [Tian and colleagues](https://arxiv.org/abs/2404.02905). Their histories overlap, and a practical system can combine ideas from several approaches. We start with the VAE, and the cleanest way to motivate it is to look at the problem ordinary autoencoders solve, and then the problem they create.

### Autoencoders, and the Gap They Leave

A simple deterministic autoencoder trains two networks together. An **encoder** maps an image $\mathbf{x}$ to a smaller vector $\mathbf{z}$, its latent code. A **decoder** maps that code to a reconstruction $\hat{\mathbf{x}}$. For continuous data one possible loss is the sum of squared differences,

$$\mathcal{L}_{\mathrm{AE}} = \| \mathbf{x} - \hat{\mathbf{x}} \|^2.$$

The bottleneck — the fact that $\mathbf{z}$ is much smaller than $\mathbf{x}$ — forces the network to discard everything except the structure it needs to reconstruct, so the latent code becomes a compressed representation of the data. Autoencoders compress well, and a small variation (the **denoising autoencoder**, which adds noise to the input and asks the network to reconstruct the clean original) makes them denoise well too. Reconstruction training by itself does not specify how to sample new codes for generation.

The trouble is the latent space they learn. Reconstruction loss alone does not specify a sampling distribution over codes. Similar inputs need not have nearby codes, and regions between observed codes need not have been trained to decode into plausible examples. Sampling an arbitrary latent or interpolating between codes can therefore produce poor outputs, though the outcome depends on the architecture, data and training. The autoencoder learned to represent the training data, but it did not learn a latent *distribution* you can sample from. That is the generative gap, and closing it is the entire point of the VAE.

### The Latent-Variable View

To fix the gap you need a different framing. Stop thinking of the encoder as the primary object and start with a generative story for how data is produced. Imagine that to make a data point, nature first samples a latent vector from a fixed, simple prior — a standard Gaussian, $p(\mathbf{z}) = \mathcal{N}(\mathbf{0}, \mathbf{I})$ — and then passes it through a stochastic decoder $p_\theta(\mathbf{x} \mid \mathbf{z})$ to produce the observed $\mathbf{x}$. If this story is right and we know the prior, generation is trivial: sample $\mathbf{z}$ from the prior, decode, done. The prior is something we *can* sample from. Its continuous support does not by itself guarantee that a finite trained decoder produces useful samples everywhere: training must connect the prior mass to the data.

For continuous data, $p_\theta(\mathbf{x}\mid\mathbf{z})$ is the conditional density of observations for a given code. Integrating that density over a region gives the probability of landing there. Averaging over codes drawn from the prior gives the marginal density of the observation, also called the evidence,

$$p_\theta(\mathbf{x}) = \int p_\theta(\mathbf{x} \mid \mathbf{z})\, p(\mathbf{z}) \, d\mathbf{z}.$$

We want decoder parameters $\theta$ that give high likelihood to the observed data. For a nonlinear decoder this integral can be too expensive to evaluate for every example at every training step. Can we optimise a quantity that we can estimate from a few samples?

### The ELBO

The posterior $p_\theta(\mathbf{z}\mid\mathbf{x})$ describes which codes could have generated an observed input. Its normalising constant is the marginal density we just struggled to compute. Let the encoder instead produce a tractable approximation, the **variational posterior** $q_\phi(\mathbf{z}\mid\mathbf{x})$ with parameters $\phi$. We will derive a lower bound on log likelihood,

$$\log p_\theta(\mathbf{x}) \geq \mathbb{E}_{q_\phi(\mathbf{z} \mid \mathbf{x})}\big[\log p_\theta(\mathbf{x} \mid \mathbf{z})\big] - \operatorname{KL}\big(q_\phi(\mathbf{z} \mid \mathbf{x}) \| p(\mathbf{z})\big).$$

Hold $\mathbf{x}$ fixed and abbreviate the encoder density to $q_\phi$. Assume it is positive wherever the joint density contributes to the marginal and the following expectations are finite. Multiply and divide by $q_\phi$ inside the integral. The factor outside the ratio makes the integral an average over codes drawn from the encoder. Since the logarithm is concave, the log of a positive quantity's average is at least the average of its log (Jensen's inequality).

$$\begin{aligned}
\log p_\theta(\mathbf x)
&= \log \mathbb E_{q_\phi}\!\left[\frac{p_\theta(\mathbf x,\mathbf z)}{q_\phi(\mathbf z\mid\mathbf x)}\right] \\
&\geq \mathbb E_{q_\phi}\!\left[\log \frac{p_\theta(\mathbf x,\mathbf z)}{q_\phi(\mathbf z\mid\mathbf x)}\right].
\end{aligned}$$

Factor the joint density as $p_\theta(\mathbf{x}\mid\mathbf{z})p(\mathbf{z})$. Its log is a sum. The likelihood term gives the expected reconstruction log density. The remaining terms have the reverse order from the KL definition in §8,

$$\mathbb{E}_{q_\phi}[\log p(\mathbf{z})-\log q_\phi(\mathbf{z}\mid\mathbf{x})]
= -\operatorname{KL}(q_\phi\|p(\mathbf{z})).$$

Together these give the **evidence lower bound** (ELBO). To find the gap, use Bayes' rule to factor the same joint density the other way, as $p_\theta(\mathbf{x})p_\theta(\mathbf{z}\mid\mathbf{x})$. The log marginal is constant across the sampled codes. Taking it outside the average gives

$$\begin{aligned}
\mathrm{ELBO}
&= \log p_\theta(\mathbf{x}) + \mathbb{E}_{q_\phi}
   [\log p_\theta(\mathbf{z}\mid\mathbf{x})-\log q_\phi(\mathbf{z}\mid\mathbf{x})] \\
&= \log p_\theta(\mathbf{x})-\operatorname{KL}(q_\phi\|p_\theta(\mathbf{z}\mid\mathbf{x})).
\end{aligned}$$

The posterior KL is the gap. If the encoder matches the true posterior, the bound is exact. Improving only the encoder can tighten the bound while leaving the decoder and marginal unchanged. See [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114).

In training we maximise the bound over $\theta$ and $\phi$. Estimate the **reconstruction** term by sampling codes and rewarding the decoder for assigning high density to the observed input. The **regularisation** term subtracts the KL to the prior, encouraging the encoder to put codes where we will sample during generation. This prior KL differs from the posterior gap above. Small prior KL alone cannot guarantee good reconstructions or samples.

We can compute the KL to the prior in closed form for a useful special case. Choose the encoder to output a diagonal Gaussian, $q_\phi = \mathcal{N}(\boldsymbol{\mu}, \operatorname{diag}(\boldsymbol{\sigma}^2))$, and compare it to the standard normal prior. The KL between two Gaussians has a known formula, and for this case it reduces to

$$\operatorname{KL} = \frac{1}{2}\sum_j \left(\mu_j^2 + \sigma_j^2 - \log \sigma_j^2 - 1\right),$$

a sum over latent dimensions of a per-dimension penalty. Each term is minimised at $\mu_j = 0, \sigma_j = 1$ — the prior — and grows as the encoder's mean drifts from zero or its variance from one. No integral, no sampling needed for this term: you read $\boldsymbol{\mu}$ and $\boldsymbol{\sigma}$ straight off the encoder and plug in.

### The Reparameterisation Trick

There is one obstacle left, and it is in the reconstruction term. To estimate $\mathbb{E}_{q_\phi}[\log p_\theta(\mathbf{x} \mid \mathbf{z})]$ you have to sample $\mathbf{z}$ from $q_\phi(\mathbf{z} \mid \mathbf{x})$ and then decode. A naive random draw does not provide an ordinary pathwise derivative with respect to the distribution parameters, while $\phi$, the encoder's parameters, are upstream of that draw. Other estimators, such as score-function estimators, can estimate the gradient but may have high variance. Reparameterisation supplies a useful pathwise estimator for suitable continuous distributions, as explained in [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114).

The **reparameterisation trick** moves the randomness out of the path that needs gradients. Instead of drawing $\mathbf{z}$ directly from $\mathcal{N}(\boldsymbol{\mu}, \operatorname{diag}(\boldsymbol{\sigma}^2))$, draw a fixed-distribution noise vector $\boldsymbol{\varepsilon} \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$ — which does not depend on $\phi$ at all — and then compute

$$\mathbf{z} = \boldsymbol{\mu} + \boldsymbol{\sigma} \odot \boldsymbol{\varepsilon}.$$

This produces a sample from exactly the right distribution, but now the stochastic part lives entirely in $\boldsymbol{\varepsilon}$, which sits outside the computational graph, while the path from $\phi$ to $\mathbf{z}$ — through $\boldsymbol{\mu}$ and $\boldsymbol{\sigma}$ — is a chain of ordinary differentiable operations. Gradients flow straight through $\boldsymbol{\mu}$ and $\boldsymbol{\sigma}$ back into the encoder. The randomness is still there, sample to sample, but it no longer blocks the gradient. This single trick is what makes the VAE trainable end-to-end by gradient descent, and the same idea reappears whenever you need to differentiate through a sampling step.

```{=latex}
\Needspace{15\baselineskip}
```

### Putting It Together

In practice the encoder outputs $\boldsymbol{\mu}$ and $\log \boldsymbol{\sigma}^2$. The log-variance can take any real value, and exponentiating half of it gives a positive standard deviation. For the schematic below, take a Gaussian decoder with fixed independent variance $1/2$ per observed component. Its negative log likelihood is the summed squared error plus a constant independent of the model parameters. Other variances change the reconstruction weight relative to the KL term.

The forward pass draws one latent sample per input and decodes it. The loss is the negative sampled ELBO up to that constant. It adds the reconstruction error summed over observed components to the KL penalty summed over latent dimensions, with both sums taken over the batch. Backpropagation computes gradients. In the surrounding loop, call `optimiser.zero_grad()` before the forward pass and `optimiser.step()` after backpropagation.

```python
# VAE forward pass, loss and backward pass (schematic PyTorch)
mu, logvar = encoder(x)
std = torch.exp(0.5 * logvar)
eps = torch.randn_like(std)              # noise outside the gradient path
z = mu + std * eps                       # reparameterised sample
x_hat = decoder(z)

recon = mse_loss(x_hat, x, reduction="sum")
kl = -0.5 * torch.sum(1 + logvar - mu.pow(2) - logvar.exp())
loss = recon + kl                        # negative sampled ELBO, up to a constant

loss.backward()
```

To *generate* after training, you throw the encoder away. Sample $\mathbf{z} \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$ straight from the prior and decode — and the KL term encourages the training-time posteriors to overlap the prior. Whether the decoder produces coherent samples must still be checked empirically; finite optimisation and model capacity can leave poorly modelled regions.

Interpolation offers a way to inspect latent-space behaviour, although its quality must be checked rather than assumed. Encode two images to codes $\mathbf{z}_1$ and $\mathbf{z}_2$, walk a straight line between them, $\mathbf{z}_t = (1-t)\mathbf{z}_1 + t\mathbf{z}_2$ for $t$ from 0 to 1, and decode each point along the way. For a plain autoencoder, an interpolated path may cross regions the decoder was not trained to reconstruct. With a VAE, KL regularisation can encourage a more useful latent organisation and smoother interpolation, though it does not guarantee that every region is well trained or every path coherent.

### Limitations

A squared-error decoder can produce **blurry reconstructions**. If several sharp images are plausible for one code, predicting their conditional mean minimises expected squared error. Averaging edges in different positions softens them. Other likelihoods and sampling procedures can give different results.

The second failure mode is **posterior collapse**. If the KL term comes to dominate — often because the decoder is powerful enough to model the data without help from $\mathbf{z}$ — the optimiser discovers it can drive the KL to near zero by making the encoder ignore its input and output the prior for every $\mathbf{x}$. Once $q_\phi(\mathbf{z} \mid \mathbf{x})$ is the prior regardless of input, $\mathbf{z}$ carries no information about $\mathbf{x}$, and the decoder learns to ignore it entirely. You are left with a model whose latent code is dead weight. Blurriness and posterior collapse together are the main reasons the field looked past VAEs for high-fidelity generation — towards GANs and diffusion models, the next two sections — even though the VAE's structured, samplable latent space remains so useful that it reappears as a component inside latent diffusion at the end of this part.

## Generative Adversarial Networks

Some VAEs with simple reconstruction likelihoods produce blurry outputs because the decoder can favour averages over plausible alternatives. GANs throw that objective out entirely. Instead of training a generator to maximise a likelihood, you train it to fool an adversary — a second network whose only job is to tell real data from the generator's fakes. The original GAN objective has no explicit density or reconstruction term, though particular conditional GAN systems may add reconstruction losses. The generator improves by being told, repeatedly, exactly how it got caught. The payoff is sharpness; the price, as we'll see, is that the training is genuinely hard to make converge.

### The Minimax Game

Two networks play against each other. The **generator** $G_\theta$ takes a noise vector $\mathbf{z} \sim p_z$ — typically a standard Gaussian — and maps it to a fake data point $G_\theta(\mathbf{z})$. The **discriminator** $D_\phi$ takes a data point $\mathbf{x}$ and outputs a single number: the probability that $\mathbf{x}$ is real rather than generated. They are trained on opposite objectives, which is the whole idea, and the combined objective is a single minimax expression:

$$\min_\theta \max_\phi \; \mathbb{E}_{\mathbf{x} \sim p_{\mathrm{data}}}\big[\log D_\phi(\mathbf{x})\big] + \mathbb{E}_{\mathbf{z} \sim p_z}\big[\log\big(1 - D_\phi(G_\theta(\mathbf{z}))\big)\big].$$

Read it from the discriminator's side first. $D_\phi$ wants to *maximise* this: drive $D_\phi(\mathbf{x})$ towards 1 on real data (the first term) and drive $D_\phi(G_\theta(\mathbf{z}))$ towards 0 on fakes (the second term), correctly classifying both. The generator wants to *minimise* it, and it only touches the second term — it has no influence over real data — so its goal is to make $D_\phi(G_\theta(\mathbf{z}))$ large, fooling the discriminator into calling its fakes real. You train them in alternation: a few steps improving $D$, a few steps improving $G$, back and forth.

There is a clean piece of theory underneath that explains what the generator is really chasing. For a fixed generator, the discriminator that maximises the objective has a closed form:

$$D^*(\mathbf{x}) = \frac{p_{\mathrm{data}}(\mathbf{x})}{p_{\mathrm{data}}(\mathbf{x}) + p_G(\mathbf{x})},$$

where the denominator is positive and the classes have equal prior weight. With this ideal discriminator, the generator minimises the **Jensen–Shannon divergence** (JS) up to a positive scale and an additive constant. Let $m=(p_{\mathrm{data}}+p_G)/2$. JS averages $\operatorname{KL}(p_{\mathrm{data}}\|m)$ and $\operatorname{KL}(p_G\|m)$. Both vanish when the distributions agree. A trained discriminator only approximates this ideal.

### Why GANs Are Hard to Train

GANs are notorious, and the difficulties are not incidental — they fall out of the minimax structure. Three are worth knowing by name.

The first is **vanishing gradients for the generator**. Let $a$ be the discriminator logit for a fake sample and $D=\sigma(a)$ the sigmoid probability. Differentiating the minimax generator loss $\log(1-D)$ with respect to $a$ gives $-D$. When $D$ is near zero that factor is tiny. The [original GAN paper](https://arxiv.org/abs/1406.2661) suggests minimising the **non-saturating loss** $-\log D$ instead. Its derivative with respect to $a$ is $D-1$, close to $-1$ on that same sample. Both derivatives still multiply the gradient of $a$ through the discriminator and generator. If that path has zero derivative, neither loss gives a parameter update from this example.

The second is **mode collapse**, the most distinctive GAN pathology. The generator's goal is to produce outputs the discriminator accepts — and nothing in that goal demands variety. If the generator finds a single output, or a small cluster of outputs, that reliably fools the current discriminator, it can produce those over and over. Train a GAN on a dataset of handwritten digits and a mode-collapsed generator might produce only convincing 7s, ignoring the other nine digits entirely. The generator has converged, the discriminator may even be fooled, but the model has captured a sliver of the data distribution instead of the whole thing. This is the flip side of the VAE's trade-off: where a VAE may trade sharpness for broader coverage, a GAN can render sharply but drop modes. Neither outcome is guaranteed for every model or dataset.

The third is **training oscillation**. Even on a fixed objective a large gradient descent step can raise the loss. In the scalar network of §4, changing the rate from 0.1 to 1 raises the loss from 0.5 to 11.28125. A game adds a moving target. As the discriminator learns to reject one type of fake, the generator may switch to another. Alternating updates can cycle without either network settling.

### Wasserstein GAN

Consider the ideal comparison with natural logarithms. If the two distributions concentrate all their mass on disjoint sets (they are *mutually singular*), each assigns twice the mixture density to its own samples. JS reaches $\log 2$ and an ideal discriminator can separate the classes perfectly. Moving the generated mass closer while keeping the sets disjoint leaves JS unchanged. Small overlap is different. For probabilities $(0.99,0.01)$ and $(0.01,0.99)$ the mixture is $(0.5,0.5)$, so JS is $0.99\log(1.98)+0.01\log(0.02)\approx0.637$, below $\log 2\approx0.693$. Both outcomes can come from either class.

The **Wasserstein-1 distance** measures the least cost of moving probability mass from one distribution to the other, paying distance per unit mass. Moving a point mass from zero to $\theta$ costs $|\theta|$. This varies continuously even as the masses meet, but has a corner at zero. More generally, [WGAN, theorem 1](https://arxiv.org/abs/1701.07875) establishes continuity for a generator continuous in its parameters on the paper's compact sample space. Smoothness does not follow. To estimate distance from samples, use the dual form

$$W(p_{\mathrm{data}}, p_G) = \sup_{\|f\|_L \leq 1} \mathbb{E}_{\mathbf{x} \sim p_{\mathrm{data}}}\big[f(\mathbf{x})\big] - \mathbb{E}_{\mathbf{x} \sim p_G}\big[f(\mathbf{x})\big],$$

a supremum (least upper bound) over all 1-Lipschitz functions $f$. Such a function can change its score by at most the distance between its inputs. In the GAN, that function is the network — now called a **critic** rather than a discriminator, because it outputs an unbounded real-valued score rather than a probability, so the final sigmoid is dropped. The critic is trained to approximate the supremum; its finite-model objective is an approximate distance estimate. Under the idealised dual, changing distributions can give a useful distance signal even when their supports do not overlap. In practice critic capacity, optimisation and constraint enforcement limit that interpretation: critic loss and generator gradients are diagnostics, not guarantees of sample quality or convergence.

The constraint that $f$ be 1-Lipschitz has to be enforced somehow, and how you do it matters. The original WGAN clipped the critic's weights to a small range, which is crude and causes its own problems. The proposed **WGAN-GP** approach instead uses a gradient penalty as a soft approximation to the Lipschitz constraint: a differentiable 1-Lipschitz critic has gradient norm at most 1, not necessarily equal to 1 everywhere. The proposed penalty instead encourages norm 1 at selected points,

$$\mathcal{L}_{\mathrm{GP}} = \lambda \, \mathbb{E}_{\hat{\mathbf{x}}}\big[(\|\nabla_{\hat{\mathbf{x}}} D(\hat{\mathbf{x}})\|_2 - 1)^2\big],$$

evaluated at points $\hat{\mathbf{x}}$ sampled along lines between real and fake examples. This softly encourages the critic's gradient norm towards 1 on those sampled interpolants; it does not prove a global Lipschitz constraint. A finite critic trained for finitely many steps only approximates the dual optimum, so its loss is not automatically the exact Wasserstein distance. See [WGAN](https://proceedings.mlr.press/v70/arjovsky17a.html) and [WGAN-GP](https://arxiv.org/abs/1704.00028).

A one-dimensional example makes both qualifications concrete. Put all real mass at $x=1$ and all generated mass at $x=0$. The 1-Lipschitz critic $f(x)=x$ gives an objective of $1-0=1$, equal to the cost of transporting the unit mass one unit; the dual constraint prevents any critic from assigning a larger difference. As the generated point moves towards 1, this particular critic gives a smaller difference, but a trained finite critic need not find that optimum. Conversely, the constant critic $f(x)=0$ is also 1-Lipschitz: its gradient norm is zero, so it illustrates why the Lipschitz condition requires a norm *at most* one, rather than exactly one. The WGAN-GP penalty would penalise this constant critic at sampled interpolants; that penalty is a training choice, not the definition of the constraint.

### Architecture Variants

Several variants are worth recognising. **DCGAN** was the one that made GANs work reliably on images: build both networks from convolutions — transposed convolutions in the generator to upsample noise into an image, ordinary convolutions in the discriminator to downsample an image into a verdict — along with a set of architectural conventions (batch norm, particular activations) that tamed much of the early instability. **Conditional GAN** adds control: feed a class label $\mathbf{y}$ to both networks, $G(\mathbf{z}, \mathbf{y})$ and $D(\mathbf{x}, \mathbf{y})$, and the generator learns to produce a sample of the requested class while the discriminator judges real-versus-fake conditioned on that class — turning an uncontrolled sampler into one you can steer. **StyleGAN** (Karras et al., 2018) pushed photorealism to its peak by injecting a learned style vector at every resolution of the generator, giving control over coarse structure and fine detail separately; for several years its faces were the state of the art in photorealistic generation and the source of most "this person does not exist" demonstrations. The original StyleGAN did this via adaptive instance normalisation (AdaIN), but AdaIN turned out to cause characteristic droplet-shaped artefacts; StyleGAN2 (2019) replaced it with weight demodulation, which achieves the same per-resolution style control without the artefacts. "StyleGAN" today usually means the StyleGAN2/3 line, not the original AdaIN-based version.

### When GANs Are Still the Right Tool

GANs remain useful candidates when a learned generator must produce samples quickly. A GAN generator commonly produces a sample in one forward pass, while the original DDPM sampler makes many denoising steps. That difference does not by itself establish which complete system is faster: network size, hardware, sampling method, and the quality target also matter. Compare latency and quality on the intended workload.

Adversarial objectives are also useful for image-to-image translation and domain adaptation: CycleGAN and pix2pix, for example, use a discriminator to judge translated outputs. They are not the only approach. [One-Step Image Translation with Text-to-Image Models](https://arxiv.org/abs/2403.12036) adapts a diffusion-derived generator using adversarial training, illustrating that methods can be combined rather than assigned to exclusive families. Its reported task results are comparisons for the settings studied, not a universal ranking.

## Diffusion Models

Diffusion models come from one disarmingly simple observation. Take an image and add a little Gaussian noise. Add a little more. Keep going for enough steps and the image dissolves into pure, structureless noise — every trace of the original gone. That forward direction is trivial; anyone can destroy an image by adding noise. The bet diffusion makes is that the *reverse* is learnable: train a network to undo one step of noising, and you can run it backward from pure noise, step by step, gradually removing noise until a coherent image emerges from static. The resulting denoising objective can produce high-quality, diverse samples, as illustrated by the image experiments in [Ho, Jain and Abbeel (2020)](https://arxiv.org/abs/2006.11239). That result does not make diffusion universally best: model architecture, data, conditioning, sampler, and latency budget still determine which family suits a task.

### The Forward Process

The noising is defined as a fixed Markov chain — fixed meaning it has no learned parameters; it is the same recipe for every image. Over $T$ steps it gradually adds Gaussian noise, each step nudging the image towards the noise distribution:

$$q(\mathbf{x}_t \mid \mathbf{x}_{t-1}) = \mathcal{N}\big(\mathbf{x}_t;\, \sqrt{1-\beta_t}\,\mathbf{x}_{t-1},\, \beta_t \mathbf{I}\big).$$

Each step scales the previous image down slightly by $\sqrt{1-\beta_t}$ and injects fresh Gaussian noise with variance $\beta_t$. The schedule $\beta_t$ controls how aggressively, and it is chosen small and increasing — typically from about $\beta_1 \approx 10^{-4}$ at the start to $\beta_T \approx 0.02$ at the end — so the early steps barely touch the image and the later ones do most of the destruction.

Running $T$ steps to noise a single image during training would be painfully slow, and a clever bit of algebra makes it unnecessary. Define $\alpha_t = 1 - \beta_t$ and the running product $\bar{\alpha}_t = \prod_{s=1}^t \alpha_s$. Because each step is Gaussian and they compose, the distribution of $\mathbf{x}_t$ given the *original* $\mathbf{x}_0$ — skipping every intermediate step — also has a closed form:

$$q(\mathbf{x}_t \mid \mathbf{x}_0) = \mathcal{N}\big(\mathbf{x}_t;\, \sqrt{\bar{\alpha}_t}\,\mathbf{x}_0,\, (1 - \bar{\alpha}_t)\mathbf{I}\big).$$

So you can jump straight to any noise level in one shot:

$$\mathbf{x}_t = \sqrt{\bar{\alpha}_t}\,\mathbf{x}_0 + \sqrt{1 - \bar{\alpha}_t}\,\boldsymbol{\varepsilon}, \qquad \boldsymbol{\varepsilon} \sim \mathcal{N}(\mathbf{0}, \mathbf{I}).$$

This is the workhorse of training. To make one training example you pick a random timestep $t,$ draw one noise vector $\boldsymbol{\varepsilon},$ and produce $\mathbf{x}_t$ directly — no loop. As $t$ runs from 1 to $T,$ $\bar{\alpha}_t$ shrinks from near 1 to near 0, so $\mathbf{x}_t$ slides smoothly from "the original image" to "pure noise", and you can land anywhere on that path instantly.

### The Reverse Process

To generate, you want to run the chain backwards: given a noisy $\mathbf{x}_t$, produce a slightly less noisy $\mathbf{x}_{t-1}$. The true reverse conditional $p(\mathbf{x}_{t-1} \mid \mathbf{x}_t)$ is intractable — computing it exactly would require knowing the full data distribution, which is the very thing we're trying to learn. So you approximate it with a network. The key parameterisation in DDPM (Ho et al., 2020) is not to predict the denoised image directly but to predict the **noise** that was added: a network $\varepsilon_\theta(\mathbf{x}_t, t)$ takes the noisy image and the timestep and outputs its estimate of the $\boldsymbol{\varepsilon}$ that produced it. Since the forward equation tells you $\mathbf{x}_t$ is a known mix of $\mathbf{x}_0$ and $\boldsymbol{\varepsilon}$, knowing $\boldsymbol{\varepsilon}$ is equivalent to knowing $\mathbf{x}_0$ — predicting the noise and predicting the clean image are two parameterisations of the same reconstruction. Their training losses need not weight noise levels equally; choosing a target alone does not establish a general advantage in training stability.

The training objective that falls out of this is remarkably plain — strip away the theoretical weighting and what remains is a mean-squared error on noise:

$$\mathcal{L}_{\mathrm{simple}} = \mathbb{E}_{t, \mathbf{x}_0, \boldsymbol{\varepsilon}}\!\left[\|\boldsymbol{\varepsilon} - \varepsilon_\theta(\mathbf{x}_t, t)\|^2\right].$$

Sample an image, sample a timestep, sample noise, form $\mathbf{x}_t$ with the one-shot formula, and train the network to recover the noise you added. This noise-prediction regression has no discriminator and does not require the alternating generator–discriminator game of a GAN. That distinction alone does not establish a general training-stability ranking: learning rate, architecture, data and other choices matter in both families. To compare particular systems, define stability first — for example, the frequency of diverging loss or failed runs across seeds — and measure it under stated settings. GAN optimisation can also be modified; [Heusel and colleagues (2017)](https://arxiv.org/abs/1706.08500), for example, analyse a two-time-scale update rule under explicit convergence assumptions.

The forward pass corrupts each image at its own sampled timestep and predicts the added noise. The loss averages squared differences across all batch, channel and spatial entries. For fixed image dimensions, this scales the squared-norm objective by the reciprocal of the number of entries per image. As in the VAE example, clear gradients before the forward pass and update the parameters after the backward pass in the surrounding loop.

```python
# DDPM forward pass, loss and backward pass (schematic PyTorch)
t = torch.randint(0, T, (batch,))                  # index 0 represents mathematical t=1
eps = torch.randn_like(x0)                          # the target noise
shape = (batch,) + (1,) * (x0.ndim - 1)            # broadcast per image
a = sqrt_abar[t].reshape(shape)
b = sqrt_one_minus_abar[t].reshape(shape)
xt = a * x0 + b * eps
eps_pred = model(xt, t)                             # predict the noise

loss = mse_loss(eps_pred, eps, reduction="mean")

loss.backward()
```

At generation time you reverse the chain for real. Start from pure noise $\mathbf{x}_T \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$ and step down through $t = T, T-1, \ldots, 1$, at each step using the predicted noise to estimate where to move:

$$\mathbf{x}_{t-1} = \frac{1}{\sqrt{\alpha_t}}\!\left(\mathbf{x}_t - \frac{\beta_t}{\sqrt{1 - \bar{\alpha}_t}}\,\varepsilon_\theta(\mathbf{x}_t, t)\right) + \sigma_t \mathbf{z}.$$

The bracketed part uses the predicted aggregate noise to construct the reverse mean. In the original DDPM sampling algorithm, draw $\mathbf z\sim\mathcal N(\mathbf 0,\mathbf I)$ when $t>1$ and set $\mathbf z=\mathbf 0$ at the final step; $\sigma_t$ is the chosen reverse-process standard deviation. See [Ho, Jain and Abbeel](https://arxiv.org/abs/2006.11239). Run all the way down and $\mathbf{x}_0$ is your generated image.

### Score Matching, Briefly

This connects to a broader theory because it explains why the noise-prediction trick works and links diffusion to a whole other line of research. The **score** of a distribution is $\nabla_\mathbf{x} \log p(\mathbf{x})$ — the gradient of log-density, pointing in the direction of steepest increase in probability, i.e. "which way is more like real data from here". The score guides sampling, but deterministic uphill steps alone seek high-density regions rather than sampling the full distribution. Let $s_t=\sqrt{1-\bar\alpha_t}$ and let $q_t(\mathbf{x}_t)$ be the noised data density. The Gaussian corruption has conditional score $\nabla_{\mathbf{x}_t}\log q(\mathbf{x}_t\mid\mathbf{x}_0)=-\boldsymbol{\varepsilon}/s_t$. Averaging over the posterior of $\mathbf{x}_0$ given $\mathbf{x}_t$ gives $\nabla_{\mathbf{x}_t}\log q_t(\mathbf{x}_t)=-\mathbb E[\boldsymbol{\varepsilon}\mid\mathbf{x}_t]/s_t$. The optimal mean-squared-error noise predictor estimates that conditional expectation, so its negative, divided by $s_t$, estimates the marginal score. This identity assumes the relevant densities and differentiations are well defined; a finite trained network only approximates the optimum. So a diffusion model is a score-based model in disguise, and the denoising it learns is really an estimate of the direction towards higher data density at each noise level. This places diffusion inside the family of energy-based and score-based generative models, and the equivalence is more than cosmetic — it is where a lot of the theory and the faster samplers come from. A close relative worth a name-check is **flow matching**, which trains a network to regress a velocity field along a chosen path from noise to data rather than a noise-prediction target. Sampling then integrates that learned vector field from the noise endpoint towards the data endpoint. The path and numerical solver become part of the design; flow matching uses a different training objective from the DDPM noise loss and offers another route to continuous generation. Sampling cost and quality depend on the trained field and solver; see [Lipman and colleagues](https://arxiv.org/abs/2210.02747).

### DDIM: Fewer Steps

The DDPM sampler has one serious practical drawback: it wants on the order of 1000 steps, one per noise level, and each step is a full forward pass through a large network. Generating one image takes a thousand network evaluations, which is slow. **DDIM** (Song et al., 2020) fixes this by reformulating the reverse process. It introduces a family of non-Markovian processes with the same training objective; the deterministic DDIM choice sets the sampling noise to zero. The family also permits stochastic sampling. A reduced sequence of timesteps can accelerate generation, with a quality trade-off that must be measured; see [Song and colleagues](https://arxiv.org/abs/2010.02502). You can skip from $t$ to some much earlier timestep directly, and 10–50 steps can work well for many models, but that is not a universal quality-preserving conversion: the best step count depends on the training objective, noise schedule, solver, guidance scale, and requested fidelity. Every skipped step is a latency saving only if the resulting quality remains acceptable. Each DDIM step first reconstructs an estimate of the clean image from the current noisy one and the predicted noise, then re-noises it to the next (lower) level:

First reconstruct the clean-image estimate:

$$\widehat{\mathbf{x}}_0 = \frac{\mathbf{x}_t - \sqrt{1 - \bar{\alpha}_t}\,\varepsilon_\theta(\mathbf{x}_t, t)}{\sqrt{\bar{\alpha}_t}}.$$

Then re-noise that estimate at the next level down:

$$\mathbf{x}_{t-1} = \sqrt{\bar{\alpha}_{t-1}}\,\widehat{\mathbf{x}}_0 + \sqrt{1 - \bar{\alpha}_{t-1}}\,\varepsilon_\theta(\mathbf{x}_t, t).$$

The first term uses the model's current best guess at the fully denoised image; the second term pushes it partway back towards noise at the next level down. Because the process is deterministic given the starting noise, DDIM also gives you a clean latent-to-image map, which makes interpolation and editing in noise space possible — the same starting noise always produces the same image.

### Classifier-Free Guidance

Everything so far generates unconditionally — it draws *some* image from the learned distribution, with no way to ask for a specific one. To condition on a class label or a text prompt $\mathbf{c}$, the trick that won is **classifier-free guidance**, and it is elegant because it needs no separate classifier. Train a single model to do both conditional and unconditional denoising: feed it the conditioning $\mathbf{c}$ most of the time, but randomly drop $\mathbf{c}$ (replace it with a null token $\emptyset$) on some fraction of training examples. The one network thus learns both $\varepsilon_\theta(\mathbf{x}_t, t, \mathbf{c})$ and $\varepsilon_\theta(\mathbf{x}_t, t, \emptyset)$.

At inference you combine the two predictions to amplify the influence of the conditioning:

$$\tilde{\varepsilon}_\theta(\mathbf{x}_t, t, \mathbf{c}) = \varepsilon_\theta(\mathbf{x}_t, t, \emptyset) + w \cdot \big(\varepsilon_\theta(\mathbf{x}_t, t, \mathbf{c}) - \varepsilon_\theta(\mathbf{x}_t, t, \emptyset)\big).$$

The difference between the conditional and unconditional predictions is the direction the prompt is pulling; the guidance scale $w$ controls how hard you push in that direction. At $w = 1$ you get ordinary conditional generation. Crank $w$ above 1 and you exaggerate the prompt's influence, producing images that adhere more tightly to the conditioning — but at a cost: higher $w$ trades diversity for fidelity to the prompt, so push it too far and outputs become over-saturated and samey. This single dial is the mechanism behind the prompt control in DALL-E 2, Stable Diffusion, and Imagen, and tuning it is most of what "guidance scale" means in those tools.

### Latent Diffusion

There is one more piece, and it is what made high-resolution text-to-image practical rather than a research curiosity. Running diffusion directly in pixel space is brutally expensive: a 256×256 RGB image is roughly 196,000 dimensions, and you need a forward pass over all of them at every one of many sampling steps. **Latent diffusion models** (Rombach et al., 2022, the basis of Stable Diffusion) move the whole process into a compressed space. First, a VAE encoder — exactly the kind from §9 — compresses the image to a much smaller latent, $\mathbf{z} = E(\mathbf{x})$. Run the entire diffusion process, forward and reverse, in that latent space. Then decode the final clean latent back to pixels with the VAE decoder, $\hat{\mathbf{x}} = D(\mathbf{z}_0)$.

The savings can be substantial. A typical compression factor is 8× along each spatial dimension, which is 64× fewer spatial positions in the latent grid. The number of latent channels and the denoiser architecture also affect memory and compute, and the number of network evaluations depends on the sampler. In the latent diffusion approach of [Rombach and colleagues](https://arxiv.org/abs/2112.10752), the autoencoder is trained separately and then frozen while the diffusion model learns in its latent space. Compression trades computation against information lost in the encoded representation; the result depends on the autoencoder and task.

Text conditioning in Stable Diffusion uses machinery you already know from §7. A CLIP text encoder turns the prompt into a sequence of embedding vectors, and those embeddings are injected into the denoising network through **cross-attention**. The original Stable Diffusion used a U-Net (a convolutional encoder-decoder with skip connections) as that denoising network. In this cross-attention arrangement, image features supply the queries and text embeddings supply the keys and values, so the denoiser can mix prompt information into image features. Another architecture, the **diffusion transformer (DiT)**, uses a transformer over latent patches; the original [DiT study](https://arxiv.org/abs/2212.09748) investigates how its design scales in its image-generation experiments. Denoising architecture and conditioning mechanism are separate choices: not every DiT uses the original Stable Diffusion cross-attention pathway, and performance comparisons depend on the models, data, and compute budget.

### Diffusion Beyond Images

The denoising idea is not tied to pixels. For audio, the model can diffuse a waveform, a time-frequency representation such as a mel spectrogram, or a learned audio latent, then decode the result back to audio. For video, it denoises a spatiotemporal latent: the model must make neighbouring frames agree as well as making each frame plausible. Audio and video therefore inherit the same basic strengths as image diffusion — rich conditional generation and good sample diversity — but add expensive temporal structure, so memory, sampling time, and consistency become the dominant engineering constraints. The same pattern also appears outside perceptual media: **Diffusion Policy**, for example, generates a short sequence of robot actions rather than pixels. A **diffusion transformer (DiT)** replaces the U-Net with a transformer over patches or latent tokens; the name describes the denoising architecture, not a different probability model. The original DiT work is a useful architectural reference: [*Scalable Diffusion Models with Transformers*](https://arxiv.org/abs/2212.09748).

Text is different because tokens are discrete. You cannot add ordinary Gaussian noise to the integer token IDs and later round the result without destroying the language structure. **Discrete text-diffusion** models instead corrupt a sequence with a discrete process — for example, progressively mask or replace tokens — and train a network to recover the clean sequence from a partially corrupted one. A typical training example samples a corruption level, masks or replaces the corresponding tokens, predicts a categorical distribution over the vocabulary at each position, and minimises cross-entropy against the clean tokens, with the weighting chosen for the diffusion schedule. Continuous diffusion over text embeddings is another research direction, but it is a different state space from this masked-token formulation. For example, LLaDA starts a response as a sequence of discrete mask tokens, conditioned on a prompt. At each reverse step its mask predictor produces categorical distributions over vocabulary tokens at masked positions; the sampler draws candidate tokens and decides which positions remain masked for the next step. The evolving state is the discrete sequence of tokens and masks, while the distributions are predictions used to choose transitions. For instance, `[MASK, MASK]` can become `[cat, MASK]` and then `[cat, sleeps]`; the intermediate probability vectors are not themselves the stored token sequence. LLaDA also studies different remasking strategies. Other discrete diffusion models can use different corruption and transition rules, and embedding-space methods use a different state entirely.

That gives text diffusion a different set of capabilities from a decoder-only autoregressive language model. Ordinary autoregressive decoding commits left to right: each next-token prediction uses the prefix, and changing an earlier token means regenerating the affected suffix. Autoregressive models can still support bidirectional infilling when trained for **fill-in-the-middle** (FIM), but they generate the inserted span serially. A text-diffusion model can condition on both sides of a gap and refine several positions together, which makes infilling, editing, arbitrary-order generation, and some forms of parallel decoding natural. Early examples such as [LLaDA](https://arxiv.org/abs/2502.09992) make this masked-denoising formulation explicit; later work has explored larger and mixture-of-experts variants, including [LLaDA-MoE](https://arxiv.org/abs/2509.24389).

Predicting several positions at once still leaves the cost of each refinement pass. Some absorbing-mask samplers progressively commit tokens and leave them fixed. Others allow more revision. Autoregressive decoding has a serial dependency across tokens, but can cache earlier keys and values. The table identifies what to measure for each strategy.

| Property | Autoregressive transformer | Text-diffusion model |
|---|---|---|
| Generation order | Usually left to right | Parallel or arbitrary order refinement |
| Context during prediction | Prefix, subject to the attention mask | Often both left and right context |
| Natural strength | Completion and streaming | Infilling and editing |
| Main cost | Many serial token steps | Several full refinement passes |
| Deployment check | Cache memory and time to first token | Pass count and time to finalise a token |

If you need to stream a response, check how soon the first token can be released without revision. If the task is editing a gap, test how well the result fits both sides. Compare end-to-end latency and quality at the same output length. Counting only the positions processed per pass hides the cost of repeated denoising rounds.

### Comparison: VAEs, GANs, Diffusion

The number of sampling steps is a design choice, not a fixed property of every generator. **Consistency models** learn to map points along a noise-to-data path to a consistent output; they can be trained directly or distilled from a pretrained diffusion model and can generate in one or a few evaluations. In the experiments of [Song and colleagues](https://arxiv.org/abs/2303.01469), one-step generation is possible, with additional steps providing another quality–compute trade-off. This does not make every one-step model faster or better than every GAN: compare model size, hardware, output quality, and end-to-end latency.

Pulling the three families together, each makes a different bargain, and the table below is the cheat sheet. VAEs combine an encoder with a likelihood-based objective but can produce blurry reconstructions or suffer posterior collapse. GANs can produce sharp, fast samples but adversarial training can be unstable or drop modes. Diffusion often gives high-quality, diverse samples with a straightforward denoising objective, commonly at the cost of iterative sampling. Results depend on the data, model and sampling method; as latent diffusion shows, these families can also be composed.

| | VAE | GAN | Diffusion |
|---|---|---|---|
| Training stability | Often tractable | Adversarial optimisation can be unstable | Denoising regression avoids an adversarial game |
| Sample quality | Depends on decoder and likelihood | Can be high on image tasks | Often high, task dependent |
| Sample diversity | Depends on latent use and training | Mode collapse is a risk | Depends on training and sampling |
| Sampling | Usually one decoder pass | Usually one generator pass | Often iterative; sampler and model determine the number of evaluations |
| Latent space | Learned encoder; smooth interpolation is not guaranteed | Generator input; inversion needs additional work | Noise space can be mapped by deterministic DDIM |
| Conditioning | Depends on decoder and training | Conditional GANs provide one approach | Several approaches, including classifier-free guidance |
| Candidate use | Latent representation, VAE-based latent diffusion | Image generation, translation and other tasks with adversarial feedback | Conditional generation with a chosen sampler |

To see why the comparison needs a specified workload, suppose a team generates 1,000 synthetic inspection images on the same GPU, using the same output resolution and evaluation set. The times and scores below are **hypothetical**, not benchmark results. The quality metric is [Fréchet Inception Distance](https://arxiv.org/abs/1706.08500) (FID), for which a lower score is preferred under the same evaluation procedure; the team treats a score of at most 30 as a provisional threshold, not a universal definition of quality.

| Candidate | Sampling setting | Time for 1,000 images | FID |
|---|---|---:|---:|
| VAE | One decoder pass | 12 minutes | 50 |
| GAN | One generator pass | 20 minutes | 34 |
| Diffusion | Four denoising steps | 30 minutes | 40 |
| Diffusion | Twenty denoising steps | 90 minutes | 25 |

On these assumptions the twenty-step diffusion candidate is the only one to meet the threshold, but it costs more time. The four-step setting is faster and fails this particular threshold; changing the sampler or model might change that trade-off. FID alone does not establish that the generated defects are representative or useful for training an inspection model, and a 1,000-image estimate has sampling uncertainty. Before choosing, repeat the evaluation with enough samples, inspect defect coverage, test downstream performance on real held-out batches, and measure latency and memory on the actual device. The example compares these candidates only; it does not rank model families in general.

## Frameworks and Ecosystem

To compare frameworks, first agree on what each computation should do. Even two Adam implementations need matching update conventions, hyperparameters, initial state, and gradients to describe the same step. Precision and operation order can still affect rounding. The examples below compare how to express and inspect a computation. Matching shapes alone cannot establish equal predictions.

### PyTorch

In eager PyTorch, operations run as Python reaches them. You can print a tensor's shape between layers or set a breakpoint to inspect a value before a failing operation.

When gradient tracking is enabled, PyTorch builds a graph of differentiable operations as they run. If Python takes a different branch on the next batch, the new graph can reflect that path. A parameter on a skipped branch may have no connection to this batch's loss.

A `torch.Tensor` holds an array. A **leaf** in the differentiation graph is typically a user-created input or parameter. After a forward pass, `loss.backward()` on a scalar loss accumulates gradients in `.grad` by default for participating leaves that require gradients. An intermediate activation can pass gradients backwards while its own `.grad` remains `None`. To inspect that gradient, call `activation.retain_grad()` on the gradient-tracked activation before backward. See [PyTorch's leaf tensor reference](https://docs.pytorch.org/docs/2.14/generated/torch.Tensor.is_leaf.html).

A `torch.nn.Module` registers parameters and defines its computation in `forward`. For one update per batch, clear old gradients with `optimiser.zero_grad()` before the forward pass. Compute the loss, call `loss.backward()`, then use `optimiser.step()` to update the parameters. Clearing between batches matters because gradients otherwise accumulate.

Use `torch.compile()` to try optimising captured regions of a computation. Compilation and recompilation have costs, and graph breaks can limit optimisation. Compare cold-start time and warmed execution on the intended workload. See the [PyTorch compiler troubleshooting guide](https://docs.pytorch.org/docs/stable/torch.compiler_troubleshooting.html).

For deployment, distinguish graph export, compiled runtimes, and serving infrastructure. As of January 2027, [TorchScript is deprecated in favour of `torch.export`](https://docs.pytorch.org/docs/2.9/jit.html); [AOTInductor](https://docs.pytorch.org/docs/2.9/torch.compiler_aot_inductor.html) compiles exported models for deployment outside Python, while [ExecuTorch](https://docs.pytorch.org/executorch/stable/intro-how-it-works.html) targets edge devices. [TorchServe's maintenance notice](https://docs.pytorch.org/serve/) says it is no longer actively maintained and has no planned updates, bug fixes, or security patches, so avoid it for new deployments. For supported large language models, [vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/) provides a dedicated inference server. These tools serve different purposes; choose a path that supports your model's operators and target hardware, then validate the exported model's outputs and performance.

### TensorFlow and Keras

TensorFlow 1 programs often built a graph before running it through `Session.run()`. In TensorFlow 2, eager execution is the default. Use [`tf.function`](https://www.tensorflow.org/guide/intro_to_graphs) to trace selected computations into graphs. Debug a step eagerly first, then compare the traced version on the same inputs.

Keras started life as a standalone library and remains TensorFlow's high-level API, but [Keras 3 also supports JAX and PyTorch backends](https://keras.io/keras_3/). It gives you the sklearn-style training loop — `Model.compile()` to configure the optimiser and loss, `Model.fit()` to train, `Model.evaluate()` to score — that makes the common case trivial. Built-in layers and custom components written with `keras.ops` can work across these backends; backend-specific code still needs review when you switch. Keras carries far less boilerplate than writing a raw training loop by hand. The trade is the usual one: the high-level API is wonderfully concise until you need to do something it did not anticipate, at which point you are reaching under the abstraction.

TensorFlow has established deployment options: [TensorFlow Serving](https://www.tensorflow.org/tfx/guide/serving) serves models behind inference APIs, and [TensorFlow.js](https://www.tensorflow.org/js) runs models in browsers and Node.js. For mobile and edge deployment, use the current name [LiteRT](https://developers.google.com/edge/litert), the successor to TensorFlow Lite. LiteRT supports conversion from TensorFlow, PyTorch, and JAX, so an edge runtime is no longer an exclusive reason to choose TensorFlow for training. The SavedModel format gives you a portable, language-independent serialisation of a trained TensorFlow model. And XLA — Accelerated Linear Algebra, the compiler that fuses and optimises operations for specific hardware — originated here, though it is now shared with JAX. Choose the training framework and deployment runtime together, based on model compatibility and measured performance.

### JAX

JAX transforms numerical functions written with a NumPy-like API. For these examples, write pure functions. The result should depend only on the explicit inputs, with any updated state returned to the caller. Purity alone does not mean that JAX can trace every Python operation in the function.

For real-valued differentiation with floating-point inputs, [`jax.grad`](https://docs.jax.dev/en/latest/_autosummary/jax.grad.html) expects a scalar output. A classifier returns several logits per row. First reduce the prediction errors to one loss, then differentiate that loss with respect to the parameters. Even a one-element array of shape `(1,)` differs from a scalar of shape `()`.

For a twice differentiable function of one scalar returning one scalar, `grad(grad(f))` gives the second derivative. With a vector of parameters the first gradient is itself a vector. To obtain the matrix of second derivatives, use [`jax.hessian`](https://docs.jax.dev/en/latest/_autosummary/jax.hessian.html). For batching, `vmap` maps a single-example computation over an array axis.

Just-in-time compilation with `jax.jit` is optional. During tracing the compiler may know a value's shape and type without knowing its contents. A Python `if` on an unknown array value can therefore fail even in a pure function. Use `jax.lax.cond` for a traced scalar condition or `jax.lax.scan` for a recurrence. Changing shapes, data types, or static arguments can require a new trace and compilation. Measure compilation time separately from repeated execution. See the [JAX JIT guide](https://docs.jax.dev/en/latest/201/jit.html).

Device parallelism adds a placement decision: which parts of the arrays should each device process, and where must devices exchange results? `pmap` maps a function over an array axis and runs replicas on multiple GPUs or TPUs; this differs from `vmap`'s vectorisation within array operations. As of January 2027, the [JAX `pmap` reference](https://docs.jax.dev/en/latest/_autosummary/jax.pmap.html) says it still works but recommends `shard_map` or `smap` for new code. With [`shard_map`](https://docs.jax.dev/en/latest/201/shard-map.html), you describe a device mesh, how arrays are split into per-device blocks, and any collective communication between them. Existing `pmap` code therefore remains relevant, but consult the [migration guide](https://docs.jax.dev/en/latest/migrate_pmap.html) when upgrading or choosing a parallelism API: input sharding and mapped-function shapes need review, rather than just replacing a name.

In the Flax examples, a function receives a tree of parameter arrays explicitly. Other libraries, including Haiku and Optax, help manage model and optimiser state. Ordinary JAX arrays are immutable. Return a new array to represent a change. For randomness, split a pseudo-random number generator key and pass separate keys to independent draws, as in the classifier below.

These transformations can be combined. For example, mapping the gradient of a single-example loss over the batch exposes one gradient per example. Differentiating a mean loss instead gives an aggregate gradient. Choose the form that exposes the quantity you need to inspect.

### Hugging Face {#huggingface}

Hugging Face is a model hub and a library ecosystem, rather than a single deep-learning framework. The [Transformers documentation](https://huggingface.co/docs/transformers/index) describes PyTorch model definitions for text, vision, audio, video, and multimodal tasks; APIs and backend support depend on the installed version. The model hub supplies pretrained weights and related files such as tokenisers. The separate [Diffusers library](https://huggingface.co/docs/diffusers/index) provides diffusion models and pipelines for images, video, and audio. Other libraries include `datasets` for datasets and `accelerate` for training across devices. Check the model card and documentation for the chosen version rather than assuming that switching models or backends needs only one line.

Load the model and tokeniser from the same checkpoint so that the token IDs match the model's vocabulary. Here the [base BERT checkpoint](https://huggingface.co/google-bert/bert-base-uncased) supplies pretrained encoder weights. The sequence classification head needs task-specific training before its predictions are meaningful.

```python
from transformers import AutoModelForSequenceClassification, AutoTokenizer

checkpoint = "bert-base-uncased"
model = AutoModelForSequenceClassification.from_pretrained(checkpoint)
tokenizer = AutoTokenizer.from_pretrained(checkpoint)
```

### Choosing Between Them

The table summarises documented options as of January 2027. Offline CPU runs checked shapes and finite outputs for the CNN, LSTM, attention and classifier examples in PyTorch, Keras and Flax. The routine BERT check used a small synthetic checkpoint. A separate offline run loaded the verified `bert-base-uncased` weights and tokeniser and initialised a fresh classification head. The VAE and diffusion fragments illustrate individual training steps. Training outcomes, prediction quality, hardware compatibility and relative speed require separate tests. Try eager execution to debug a forward pass, Keras for a standard training loop or JAX to combine differentiation and batching. For edge deployment, check operator support in ExecuTorch or LiteRT and test on the target device.

| | PyTorch | TensorFlow/Keras | JAX |
|---|---|---|---|
| Execution model | Eager, optional compilation | Eager in TF2, optional graphs | Array operations, optional JIT |
| Debugging | Inspect eager tensors | Compare eager and traced results | Check shapes and traced branches |
| Gradient inspection | Leaf gradients | Gradient tape | Scalar loss and `grad` |
| Production deployment | `torch.export` + AOTInductor, ExecuTorch; vLLM for supported LLMs | TensorFlow Serving, LiteRT, TensorFlow.js | Model-specific export/serving stack; LiteRT conversion |
| Example hardware | CPU, GPU, Apple Silicon (MPS) | CPU, GPU, TPU | CPU, GPU, TPU |
| High-level API | `torch.nn`, Lightning, Keras 3 | Keras 3 | Flax, Haiku, Keras 3 |
| First skill to practise | Clear and inspect gradients | Configure a loss in Keras | Pass state explicitly |

Each framework implements a classifier for flattened MNIST images with two linear layers and a ReLU between them. Compare the shapes of the logits. The examples draw separate inputs and initialise weights independently, so their numerical predictions can differ.

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class TwoLayerNet(nn.Module):
    def __init__(self, in_features, hidden, num_classes):
        super().__init__()
        self.fc1 = nn.Linear(in_features, hidden)
        self.fc2 = nn.Linear(hidden, num_classes)

    def forward(self, x):
        return self.fc2(F.relu(self.fc1(x)))

model = TwoLayerNet(784, 256, 10)
x = torch.randn(32, 784)   # batch of 32 MNIST images
logits = model(x)          # shape: (32, 10)
```

```{=latex}
\Needspace{10\baselineskip}
```

The same network in TensorFlow with Keras is far less code, because the high-level API absorbs the model definition into a declarative stack of layers:

```python
import tensorflow as tf
from tensorflow import keras

model = keras.Sequential([
    keras.layers.Input(shape=(784,)),
    keras.layers.Dense(256, activation="relu"),
    keras.layers.Dense(10),   # logits; softmax applied in the loss
])

x = tf.random.normal((32, 784))   # batch of 32 MNIST images
logits = model(x)                 # shape: (32, 10)
```

And in JAX with Flax, the model is again a module, but the parameters live outside it. You define the architecture, then call `init` with an explicit random key to produce a parameter tree, and pass that tree into `apply` on every forward pass — the functional, stateless style that makes JAX's transformations compose:

```python
import jax
import jax.numpy as jnp
import flax.linen as nn

class TwoLayerNet(nn.Module):
    hidden: int
    num_classes: int

    @nn.compact
    def __call__(self, x):
        x = nn.relu(nn.Dense(self.hidden)(x))
        return nn.Dense(self.num_classes)(x)

model = TwoLayerNet(hidden=256, num_classes=10)
key = jax.random.PRNGKey(0)
key, input_key, init_key = jax.random.split(key, 3)
x = jax.random.normal(input_key, (32, 784))  # batch of 32 MNIST images
params = model.init(init_key, x)              # parameters live outside the model
logits = model.apply(params, x)         # shape: (32, 10)
```

Splitting the seed key produces distinct pseudorandom keys for the input and parameter initialisation. JAX does not mutate a key when it is used; reusing one can repeat or correlate draws. Retain the new `key` for further splits rather than reusing either consumed subkey; see the [JAX random-number guide](https://docs.jax.dev/en/latest/random-numbers.html).

Compare the three outputs first. All have one row per image and one logit per class. To investigate a discrepancy, inspect the hidden activations in PyTorch, the declared layer shapes in Keras, or the parameter tree passed to Flax. A numerical comparison would also need matched inputs and weights.

## When to Use What

This is the synthesis. Everything up to here has been mechanism — what each architecture is and how it trains. This section is the decision guide: not an exhaustive taxonomy of every model that exists, but the handful of questions you actually ask when you sit down to pick an architecture for a real problem. The questions are roughly in the order you should ask them, because the early ones eliminate whole branches of the tree.

### The First Cut: Structured Versus Unstructured Data

Before anything else, look at your data. For tabular data — rows with individually meaningful columns — compare gradient-boosted trees and a simple linear model before assuming a neural network will help. A [benchmark of medium-sized tabular datasets](https://arxiv.org/abs/2207.08815) found tree-based models highly competitive across the tested tasks; it does not prove they win on every dataset. Compare tuned baselines using the same split, metrics and compute budget. Neural models may still be useful when there is enough data, useful pretraining or structure shared with other modalities.

### Images and Spatial Data

For images, compare convolutional networks and Vision Transformers using the data, pretraining, and hardware available. A ResNet-50 pretrained on ImageNet is one classification baseline. If the task is segmentation, test a promptable model such as SAM (Segment Anything Model). For image–text matching, try CLIP. Check any zero-shot result on representative data before deciding whether to fine-tune. Measure latency and memory for each candidate.

### Sequences and Text

For text and sequences, compare a pretrained transformer with a simple task-specific baseline: BERT-class models can support classification or extraction, while GPT-class models can generate text. Evaluate zero-shot or prompted use where applicable, feature extraction, and fine-tuning against the same held-out data and operational constraints. Train from scratch only if you have both domain-specific requirements that the pretrained models genuinely cannot meet and a dataset large enough to support training a transformer from nothing — a high bar that most projects do not clear. RNNs remain candidates for streaming and edge settings because their recurrent state has a fixed size. Compare their quality, latency, and memory with suitable transformer and state-space alternatives on the target hardware; a fixed state alone does not establish a performance advantage. The best adaptation method depends on the task, available labels, and deployment constraints.

### Generation: Which Generative Model

When the task is generation, compare VAEs, GANs, diffusion models, and other suitable approaches against the task and constraints. The priorities below help identify candidates, but they do not replace measurements of quality, diversity, and cost.

If you want an encoded latent representation for generation or interpolation, evaluate a VAE or a VAE-based latent diffusion model. Prior regularisation encourages useful latent organisation, but it does not guarantee coherent interpolation or disentangled axes. Recovering distinct factors requires additional assumptions or supervision and evaluation; see [Locatello and colleagues](https://proceedings.mlr.press/v97/locatello19a.html).

If low-latency generation matters and adversarial training is acceptable, evaluate a GAN against other fast generators on the target hardware. StyleGAN is one candidate for image generation; single-pass generators can also be evaluated for applications such as real-time avatars, face reenactment, or image translation. The result depends on the model, output resolution, quality target, and device. An adversarial objective can also be combined with a diffusion-derived generator, as the translation example above shows.

If you want high-quality conditional image, audio, or video generation and can afford iterative sampling, diffusion is a strong default to evaluate. Its quality, diversity, and latency depend on the data representation, conditioning method, sampler, and hardware; it does not produce the best result for every task.

For ordinary text completion and streaming output, start with a causal decoder. For infilling, editing, or revisable generation, evaluate a discrete text-diffusion model as well. Compare quality and latency with representative batch sizes, caching, and refinement settings.

### Compute and Data Requirements

Training cost depends on the model, dataset, objective, hardware, implementation and target quality. The table contrasts named published settings with smaller model families; the reported quantities are examples, not minimum requirements or prices for a new project. A parameter count alone does not tell you training time: sequence length, batch size and the number of updates also matter.

| Setting | Data and model scale | Reported compute or practical implication |
|---|---|---|
| Small MLP | Width, depth and dataset size are task-dependent. | A small model can be feasible on a CPU; measure your own run. |
| LSTM | Sequence length, hidden size and dataset size are task-dependent. | Recurrent steps limit parallelism across time; measure the chosen workload. |
| [ResNet-50](https://arxiv.org/abs/1512.03385) | The ImageNet experiment used 1.28 million training images; the [TorchVision ResNet-50 variant](https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.resnet50.html) has about 25.6 million parameters. | The paper reports batch size 256 and up to 600,000 training iterations for its ImageNet setup; this is a setting, not a minimum. |
| [BERT-base](https://arxiv.org/abs/1810.04805) | 110 million parameters; the paper describes BooksCorpus and English Wikipedia totalling 3.3 billion words. | Pretraining and downstream fine-tuning are different costs; measure both for the chosen setup. |
| [GPT-3](https://arxiv.org/abs/2005.14165) | The largest model has 175 billion parameters; the reported training run processed 300 billion tokens. | The paper's model and training scale do not by themselves establish a current monetary price. |
| [DDPM on CIFAR-10](https://arxiv.org/abs/2006.11239) | The paper's CIFAR model has 35.7 million parameters; [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html) has 50,000 training images. | The authors report 10.6 hours for 800,000 steps on a TPU v3-8, with batch size 128. |
| [Latent diffusion](https://arxiv.org/abs/2112.10752) | The data and parameter count depend on the specific autoencoder and denoiser. | Latent-space training reduces spatial computation relative to the pixel-space approach studied in the paper; training and sampling costs still need measurement. |

These comparisons explain why pretraining can be attractive, but they do not imply that every new task needs a model trained at the largest published scale.

Consider a manufacturer with 2,000 labelled inspection images. Before fitting, split by production batch into 1,200 training, 400 validation and 400 untouched test images so near-duplicates do not leak across splits. Suppose the validation set contains 120 defective and 280 good items, and the operating requirement is at least 90% defect recall, at most 20 false alarms on these 280 good items, and at most 50 ms per image on the target device. These figures are illustrative assumptions, not benchmark results.

A simple image-feature classifier finds 90 of the 120 defects, raises 12 false alarms and takes 20 ms: its 75% recall misses the requirement. A pretrained vision model finds 114 defects with 25 false alarms in 80 ms: its 95% recall is better, but it misses both the false-alarm and latency limits. After compression, suppose a candidate finds 108 defects, raises 14 false alarms and takes 35 ms. Its 90% recall meets the stated validation thresholds, so it is the provisional choice. Evaluate the selected configuration once on the untouched test batches and measure uncertainty; the small validation set makes the apparent margin fragile. If a new camera or product batch changes recall, collect representative labels and reassess the threshold and model before deployment. The actual operating limits depend on the cost of missed defects and inspection capacity.

### The Practical Starting Point

A practical starting point is to compare a simple task-specific baseline with an appropriate pretrained model before committing to a costly training run. Measure zero-shot or prompted performance where applicable, then test feature extraction or fine-tuning against the same held-out data and deployment constraints. Check that the model licence, data handling and intended domain are acceptable. Training from scratch may be justified by domain mismatch, control or other requirements, but test those reasons against available baselines and budget for the data and compute. If no candidate meets the quality or operational requirement, improve the data or revisit the problem rather than assuming fine-tuning must succeed.

## Further Reading

This primer gives you the conceptual foundation; the papers give you the detail and the caveats it omits by design.

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — the original transformer paper.
- [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114) — the foundational variational autoencoder paper.
- [Generative Adversarial Nets](https://arxiv.org/abs/1406.2661) — the original generative adversarial network paper.
- [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) — the paper that established the DDPM formulation.
- [Scalable Diffusion Models with Transformers](https://arxiv.org/abs/2212.09748) — the DiT architecture discussed in the diffusion section.
- [Large Language Diffusion Models](https://arxiv.org/abs/2502.09992) — a discrete text-diffusion example.
- [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) — the residual connections that made very deep networks trainable.
- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — GPT-3 and the in-context learning that came with scale.
- [fast.ai](https://course.fast.ai/) — a practical course for applying deep learning.
- [Stanford CS231n](https://cs231n.stanford.edu/) — a reference course for convolutional networks and computer vision.
- [Stanford CS224n](https://web.stanford.edu/class/cs224n/) — a reference course for natural-language processing.
