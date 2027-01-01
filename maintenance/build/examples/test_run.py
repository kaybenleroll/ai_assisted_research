"""Focused validation and command tests for the example runner."""

import importlib.util
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch


MODULE = Path(__file__).with_name("run.py")
SPEC = importlib.util.spec_from_file_location("example_runner", MODULE)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)
FIXTURE = Path(__file__).parent / "fixtures/primer_runner"


class RunnerTests(unittest.TestCase):
    def test_probe_extracts_only_unique_labelled_fences(self):
        probe = runpy.run_path(str(MODULE.with_name("probe.py")))
        extract = probe["extract_listings"]
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "sample.md"
            source.write_text("answer = 42\n~~~python\nanswer = 42\n~~~\n~~~julia\nanswer = 42\n~~~\n")
            anchors = {"answer": "answer = 42"}
            self.assertEqual(extract(source, "julia", anchors), {"answer": "answer = 42\n"})
            with self.assertRaisesRegex(ValueError, "found 0"):
                extract(source, "julia", {"other": "answer = 0"})
            source.write_text(source.read_text() + "~~~julia\nanswer = 42\n~~~\n")
            with self.assertRaisesRegex(ValueError, "found 2"):
                extract(source, "julia", anchors)

    def test_probe_supplies_listings_only_in_temporary_output(self):
        entry = runner.load_manifest(FIXTURE)[2]
        entry.update(profile="julia-solvers", listings={"case": "println(42)\n"})
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            command = runner.container_command("docker", FIXTURE, entry, output)
            self.assertIn("localhost/primers-julia-solvers:1.12.7", command)
            self.assertIn("--network=none", command)
            self.assertEqual(command[-1], "/out")
            self.assertEqual((output / "case.jl").read_text(), "println(42)\n")
            entry["listings"] = {"../escape": "println(42)\n"}
            with self.assertRaises(runner.ManifestError):
                runner.container_command("docker", FIXTURE, entry, output)

    def test_python_data_profile_command_and_manifest(self):
        with tempfile.TemporaryDirectory(dir=runner.REPO_ROOT) as directory:
            primer = Path(directory)
            (primer / "examples").mkdir()
            (primer / "examples/manifest.toml").write_text(
                'schema_version = 1\n[[examples]]\nid = "table"\n'
                'language = "python"\nprofile = "python-data"\nscript = "examples/table.py"\n'
            )
            (primer / "examples/table.py").write_text("import pandas\n")
            entry = runner.load_manifest(primer)[0]
            with tempfile.TemporaryDirectory() as output, patch.dict(
                "os.environ", {"PYTHON_DATA_RUNTIME_IMAGE": "example/data:test"}
            ):
                command = runner.container_command("docker", primer, entry, Path(output))
            self.assertIn("example/data:test", command)
            self.assertIn("--network=none", command)
            self.assertEqual(command[command.index("--entrypoint") + 1], "python")

    def test_discovers_manifested_primers_in_order(self):
        primers = runner.discover_primers(runner.REPO_ROOT)
        self.assertEqual(primers, sorted(primers))
        self.assertEqual({path.name for path in primers}, {
            "primer_accounting",
            "primer_actuarial_general_insurance",
            "primer_actuarial_health_insurance",
            "primer_actuarial_life_insurance",
            "primer_digital_signal_processing",
            "primer_fluid_mechanics",
            "primer_glm",
            "primer_knowledge_graph",
            "primer_complex_analysis",
            "primer_evaluation_loop",
            "primer_information_theory",
            "primer_ml_optimisation",
            "primer_numerical_analysis",
            "primer_python_for_r_users",
            "primer_spectral_graph_theory",
        })

    def test_knowledge_graph_duckdb_profile_and_manifest(self):
        self.assertEqual(runner.PROFILES["python-duckdb"][1:3], (
            "PYTHON_DUCKDB_RUNTIME_IMAGE", "localhost/knowledge-graph-python:1.4.3"
        ))
        primer = runner.REPO_ROOT / "primer_knowledge_graph"
        entries = runner.load_manifest(primer)
        entry = next(item for item in entries if item["id"] == "knowledge-graph-python")
        self.assertEqual((entry["language"], entry["profile"]), ("python", "python-duckdb"))
        with tempfile.TemporaryDirectory() as directory, patch.dict(
            "os.environ", {"PYTHON_DUCKDB_RUNTIME_IMAGE": "example/duckdb:test"}
        ):
            command = runner.container_command("docker", primer, entry, Path(directory))
        self.assertIn("example/duckdb:test", command)
        self.assertIn("--network=none", command)
        self.assertEqual(command[command.index("--entrypoint") + 1], "python")
        self.assertTrue(command[-1].endswith("/examples/python/knowledge_graph.py"))

    def test_fixture_loads_only_listed_examples(self):
        entries = runner.load_manifest(FIXTURE)
        self.assertEqual([entry["id"] for entry in entries], [
            "python-script", "r-script", "julia-script", "python-fence", "failing-assertion"
        ])
        self.assertIn("sum((1, 2, 3))", entries[3]["code"])
        self.assertNotIn("illustrative-only", entries[3]["code"])

    def test_command_overrides_probe_and_isolates_io(self):
        entry = runner.load_manifest(FIXTURE)[3]
        with tempfile.TemporaryDirectory() as directory:
            command = runner.container_command("podman", FIXTURE, entry, Path(directory))
            self.assertEqual(command[command.index("--entrypoint") + 1], "python")
            self.assertEqual(command[command.index("--network=none")], "--network=none")
            self.assertIn(f"{runner.REPO_ROOT}:/repo:ro,z", command)
            self.assertIn(f"{directory}:/out:rw,z", command)
            self.assertIn("EXAMPLE_OUT=/out", command)
            self.assertTrue(command[-1].startswith("/out/"))
            self.assertTrue((Path(directory) / "python-fence.py").is_file())
        julia = runner.load_manifest(FIXTURE)[2]
        with tempfile.TemporaryDirectory() as directory:
            command = runner.container_command("docker", FIXTURE, julia, Path(directory))
            self.assertEqual(command[command.index("--entrypoint") + 1], "julia")
            self.assertEqual(command[-2], "--project=/opt/primer-julia")

    def test_invalid_manifests_fail_closed(self):
        cases = [
            ('schema_version = 2\n[[examples]]\n', "schema_version"),
            ('schema_version = 1\n[[examples]]\nid = "x"\nlanguage = "python"\nprofile = "python-base"\nscript = "../bad.py"\n', "traversal"),
            ('schema_version = 1\n[[examples]]\nid = "x"\nlanguage = "ruby"\nprofile = "python-base"\nscript = "examples/check.py"\n', "language/profile"),
            ('schema_version = 1\n[[examples]]\nid = "x"\nlanguage = "python"\nprofile = "python-base"\nscript = "examples/check.py"\nextra = 1\n', "unknown example fields"),
            ('schema_version = 1\n[[examples]]\nid = "x"\nlanguage = "python"\nprofile = "python-base"\nscript = "examples/check.py"\n[[examples]]\nid = "x"\nlanguage = "python"\nprofile = "python-base"\nscript = "examples/check.py"\n', "duplicate"),
        ]
        for content, message in cases:
            with self.subTest(message=message), tempfile.TemporaryDirectory(dir=runner.REPO_ROOT) as directory:
                primer = Path(directory)
                (primer / "examples").mkdir()
                (primer / "examples/manifest.toml").write_text(content)
                (primer / "examples/check.py").write_text("assert True\n")
                with self.assertRaisesRegex(runner.ManifestError, message):
                    runner.load_manifest(primer)

    def test_symlink_escape_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=runner.REPO_ROOT) as directory:
            primer = Path(directory)
            (primer / "examples").mkdir()
            (primer / "examples/manifest.toml").write_text(
                'schema_version = 1\n[[examples]]\nid = "x"\nlanguage = "python"\n'
                'profile = "python-base"\nscript = "examples/link.py"\n'
            )
            (primer / "examples/link.py").symlink_to(FIXTURE / "examples/check.py")
            with self.assertRaisesRegex(runner.ManifestError, "symlink"):
                runner.load_manifest(primer)

    def test_working_directory_is_contained_and_mounted(self):
        with tempfile.TemporaryDirectory(dir=runner.REPO_ROOT) as directory:
            primer = Path(directory)
            (primer / "examples/nested").mkdir(parents=True)
            (primer / "examples/manifest.toml").write_text(
                'schema_version = 1\n[[examples]]\nid = "x"\nlanguage = "python"\n'
                'profile = "python-base"\nscript = "examples/check.py"\nworking_dir = "examples/nested"\n'
            )
            (primer / "examples/check.py").write_text("assert True\n")
            entry = runner.load_manifest(primer)[0]
            command = runner.container_command("podman", primer, entry, primer / "out", runner.REPO_ROOT)
            self.assertIn("/repo/" + primer.relative_to(runner.REPO_ROOT).as_posix() + "/examples/nested", command)

    def test_failure_reports_captured_output(self):
        entry = runner.load_manifest(FIXTURE)[-1]
        completed = __import__("subprocess").CompletedProcess([], 1, "some output", "AssertionError: deliberate fixture failure")
        with patch.object(runner.subprocess, "run", return_value=completed), patch("sys.stderr") as stderr:
            self.assertFalse(runner.run_example("podman", FIXTURE, entry))
            printed = " ".join(str(call) for call in stderr.write.call_args_list)
            self.assertIn("AssertionError", printed)
            self.assertIn("maintenance/build/examples/fixtures/primer_runner/failing-assertion [python]", printed)


if __name__ == "__main__":
    unittest.main()
