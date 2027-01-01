"""Check CPU runtimes and run the deep learning primer's extracted listings."""

import argparse
from importlib.metadata import version
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

import numpy as np


def check_runtime(profile):
    assert sys.version_info[:3] == (3, 12, 15), sys.version
    subprocess.run([sys.executable, "-m", "pip", "check"], check=True)
    if profile == "tensorflow":
        import keras
        import tensorflow as tf

        assert keras.__version__ == "3.12.0"
        assert tf.__version__ == version("tensorflow-cpu") == "2.20.0"
        assert keras.backend.backend() == "tensorflow"
        assert tf.config.list_physical_devices("CPU")
        assert not tf.config.list_physical_devices("GPU")
        tf.keras.utils.set_random_seed(42)
        print(f"TensorFlow CPU {tf.__version__}, Keras {keras.__version__}")
    elif profile == "flax":
        import flax
        import jax
        import jaxlib

        assert jax.__version__ == jaxlib.__version__ == "0.8.1"
        assert flax.__version__ == "0.12.2"
        assert jax.default_backend() == "cpu"
        print(f"JAX CPU {jax.__version__}, jaxlib {jaxlib.__version__}, Flax {flax.__version__}")
    else:
        import torch

        assert torch.__version__ == "2.14.1+cpu"
        assert torch.version.cuda is None
        torch.set_num_threads(1)
        torch.manual_seed(42)
        print(f"PyTorch {torch.__version__}")
        if profile == "transformers":
            import transformers

            assert transformers.__version__ == "4.57.3"
            print(f"Transformers {transformers.__version__}")


def check_output(output, shape):
    if hasattr(output, "detach"):
        output = output.detach()
    values = np.asarray(output)
    assert values.shape == shape, (values.shape, shape)
    assert np.isfinite(values).all()
    return values


def check_networks(profile, listings):
    cnn_input = (1, 28, 28) if profile == "torch" else (28, 28, 1)
    cases = {
        "cnn": ((8, 10), cnn_input),
        "lstm": ((8, 5), (12, 16)),
        "attention": ((8, 10, 16), (6, 32)),
        "classifier": ((32, 10), (784,)),
    }
    rng = np.random.default_rng(42)
    for name, (shape, input_shape) in cases.items():
        listing = listings / f"{profile}-{name}.py"
        namespace = runpy.run_path(str(listing))
        result = "logits" if name == "classifier" else "out"
        check_output(namespace[result], shape)

        # Reuse the listing's weights with a different batch and, where
        # supported, a different sequence length. Test that inputs matter.
        network = namespace["attn" if name == "attention" else "model"]
        inputs = rng.standard_normal((3, *input_shape), dtype=np.float32)
        if profile == "flax":
            output = network.apply(namespace["params"], inputs)
        elif profile == "torch":
            import torch

            output = network(torch.from_numpy(inputs))
        else:
            output = network(inputs)
        expected = (3, 6, 16) if name == "attention" else (3, shape[-1])
        values = check_output(output, expected)
        assert not np.allclose(values[0], values[1]), listing
        print(f"{listing.name} passed with shapes {shape} and {expected}")


def check_bert(listings):
    import torch
    from transformers import BertConfig, BertForSequenceClassification, BertTokenizerFast

    # The published loader uses a relative checkpoint name. Supply a tiny
    # seeded local fixture under that name for the lifetime of the check.
    with tempfile.TemporaryDirectory() as scratch:
        original = Path.cwd()
        try:
            os.chdir(scratch)
            checkpoint = Path("bert-base-uncased")
            checkpoint.mkdir()
            tokens = ["[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]", "red", "blue", "ball"]
            vocab = checkpoint / "vocab.txt"
            vocab.write_text("\n".join(tokens) + "\n", encoding="utf-8")
            BertTokenizerFast(vocab_file=str(vocab)).save_pretrained(checkpoint)
            config = BertConfig(
                vocab_size=len(tokens), hidden_size=16, num_hidden_layers=1,
                num_attention_heads=2, intermediate_size=32, num_labels=2,
            )
            reference = BertForSequenceClassification(config).eval()
            reference.save_pretrained(checkpoint)
            namespace = runpy.run_path(str(listings / "transformers-bert.py"))
            model = namespace["model"]
            tokenizer = namespace["tokenizer"]
            assert isinstance(model, BertForSequenceClassification)
            assert not model.training
            batch = tokenizer(["Red ball", "blue"], padding=True, return_tensors="pt")
            assert batch.input_ids.tolist() == [[2, 5, 7, 3], [2, 6, 3, 0]]
            assert batch.attention_mask.tolist() == [[1, 1, 1, 1], [1, 1, 1, 0]]
            with torch.inference_mode():
                logits = model(**batch).logits
                check_output(logits, (2, 2))
                torch.testing.assert_close(logits, reference(**batch).logits)
        finally:
            os.chdir(original)
    print("transformers-bert.py passed with a seeded local fixture and logits (2, 2)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("listings", type=Path, nargs="?")
    parser.add_argument("--profile", required=True, choices=("tensorflow", "flax", "transformers", "torch"))
    args = parser.parse_args()
    check_runtime(args.profile)
    if args.listings is not None:
        listings = args.listings.resolve(strict=True)
        if args.profile == "transformers":
            check_bert(listings)
        else:
            check_networks(args.profile, listings)


if __name__ == "__main__":
    main()
