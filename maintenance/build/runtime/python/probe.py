#!/usr/local/bin/python
"""Fail-closed probe for the shared executable-example Python images."""

from __future__ import annotations

import argparse
import importlib.metadata
import platform
import subprocess
import sys


def version(distribution: str) -> str:
    return importlib.metadata.version(distribution)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=("base", "torch"), default="base")
    args = parser.parse_args()

    assert sys.version_info[:2] == (3, 12), sys.version
    subprocess.run([sys.executable, "-m", "pip", "check"], check=True)
    import numpy as np
    import scipy

    assert np.allclose(np.array([1.0, 2.0]) @ np.array([[1.0], [2.0]]), [5.0])
    assert scipy.__version__ == version("scipy")
    packages = {
        "numpy": version("numpy"),
        "scipy": version("scipy"),
        "matplotlib": version("matplotlib"),
    }

    if args.profile == "torch":
        import torch

        assert torch.__version__.split("+")[0] == version("torch").split("+")[0]
        x = torch.tensor(3.0, requires_grad=True)
        value = x**2
        value.backward()
        assert torch.equal(x.grad, torch.tensor(6.0))
        from torch.func import grad, jvp, vjp

        matrix = torch.tensor([[1.0, 1.0], [1.0, -2.0]], dtype=torch.float64)
        point = torch.tensor([0.2, -0.3], dtype=torch.float64)
        tangent = torch.tensor([0.4, -0.2], dtype=torch.float64)
        cotangent = torch.tensor([0.3, 0.7], dtype=torch.float64)

        def linear(t):
            return matrix @ t

        def quadratic(t):
            return (t @ t) / 2

        _, jv = jvp(linear, (point,), (tangent,))
        _, pullback = vjp(linear, point)
        (jtu,) = pullback(cotangent)
        _, hv = jvp(grad(quadratic), (point,), (tangent,))
        assert torch.allclose(jv, torch.tensor([0.2, 0.8], dtype=torch.float64))
        assert torch.allclose(jtu, torch.tensor([1.0, -1.1], dtype=torch.float64))
        assert torch.allclose(hv, tangent)
        assert torch.allclose(cotangent @ jv, jtu @ tangent)
        packages["torch"] = version("torch")

    print(
        "primer-python-probe: "
        f"profile={args.profile} python={platform.python_version()} packages={packages}"
    )


if __name__ == "__main__":
    main()
