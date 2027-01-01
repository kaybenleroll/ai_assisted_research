"""Probe selected published listings without changing a primer's manifest."""

import argparse
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
runner = runpy.run_path(str(HERE / "run.py"))
fenced_blocks = runpy.run_path(str(HERE.parents[1] / "scripts/check/primer_markdown.py"))["fenced_blocks"]

JULIA_SOLVERS = {
    "nlsolve": "result = nlsolve(F!, x0)",
    "arpack": "vals, vecs = eigs(A_sparse, nev=5, which=:LM)",
    "interpolation": "itp_cubic = scale(interpolate(y, BSpline(Cubic(Line(OnGrid())))), x)",
    "quadgk": "val, _ = quadgk(f, 0.0, 1.0)",
    "decay": "endpoint = sol.u[end][1]",
    "optim": "result = optimize(f, grad_f!, x0, BFGS())",
    "lsqfit": "fit = curve_fit(model, t, y, p0)",
    "lasso": "fit_single = fit(LassoPath, X, y, λ=[requested_lambda],",
    "bisection": "function bisection(f, a, b; tol=1e-12, max_iter=200)",
    "roots": "root_library = find_zero(x -> x^3 - 2, (0.0, 2.0))",
    "richardson": "T_rich = T_prev + (T_prev - T_prev2) / 3",
    "inverse": "result = optimize(obj, [0.5], LBFGS())",
}

DEEP_LEARNING = {
    "tensorflow": {
        "tensorflow-cnn": 'layers.Conv2D(32, 3, padding="same", activation="relu")',
        "tensorflow-lstm": "layers.LSTM(64)",
        "tensorflow-attention": "class SelfAttention(layers.Layer):",
        "tensorflow-classifier": "model = keras.Sequential([",
    },
    "flax": {
        "flax-cnn": "x = jnp.ones((8, 28, 28, 1))",
        "flax-lstm": "x = jnp.ones((8, 20, 16))",
        "flax-attention": "x = jnp.ones((8, 10, 32))",
        "flax-classifier": "model = TwoLayerNet(hidden=256, num_classes=10)",
    },
    "transformers": {
        "transformers-bert": 'checkpoint = "bert-base-uncased"',
    },
    "torch": {
        "torch-cnn": "self.classifier = nn.Linear(64 * 7 * 7, num_classes)",
        "torch-lstm": "self.lstm = nn.LSTM(input_size, hidden_size, batch_first=True)",
        "torch-attention": "attn = SelfAttention(d_model=32, d_k=16)",
        "torch-classifier": "model = TwoLayerNet(784, 256, 10)",
    },
}

PROBES = {
    "julia-solvers": ("numerical_analysis", "julia-solvers/probe.jl", JULIA_SOLVERS, ()),
    **{
        f"python-{name}": ("deep_learning", "python/deep-probe.py", anchors, ("--profile", name))
        for name, anchors in DEEP_LEARNING.items()
    },
}


def extract_listings(markdown, language, anchors):
    """Match unique code anchors within complete fences, independent of line numbers."""
    lines = markdown.read_text(encoding="utf-8").splitlines(keepends=True)
    bodies = []
    for start, end, info in fenced_blocks(lines):
        if end is None:
            raise ValueError(f"{markdown}: unclosed fence at line {start + 1}")
        if info == language:
            bodies.append("".join(lines[start + 1:end]))
    listings = {}
    for name, anchor in anchors.items():
        matches = [body for body in bodies if anchor in body]
        if len(matches) != 1:
            raise ValueError(f"{markdown}: expected one {language} listing for {name}, found {len(matches)}")
        listings[name] = matches[0]
    return listings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=PROBES)
    profile = parser.parse_args().profile
    project, script, anchors, args = PROBES[profile]
    language = runner["PROFILES"][profile][0]
    root = runner["REPO_ROOT"]
    primer = root / f"primer_{project}"
    markdown = primer / f"{primer.name}.md"
    try:
        entry = {
            "id": profile,
            "profile": profile,
            "language": language,
            "source": root / "maintenance/build/runtime" / script,
            "working_dir": primer,
            "code": None,
            "timeout": 600,
            "listings": extract_listings(markdown, language, anchors),
            "probe_args": args,
        }
        return 0 if runner["run_example"](runner["container_runtime"](), primer, entry) else 1
    except (OSError, ValueError, runner["ManifestError"]) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
