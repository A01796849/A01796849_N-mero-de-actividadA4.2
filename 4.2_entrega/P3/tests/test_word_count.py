"""Tests para wordCount.py usando los TC provistos."""
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "source", "wordCount.py")
)
TC_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "data")
)


def _run(data_path, cwd=None):
    """Ejecuta el script y devuelve el proceso."""
    if cwd is None:
        cwd = tempfile.mkdtemp()
    return subprocess.run(
        [sys.executable, SCRIPT, data_path],
        cwd=cwd,
        capture_output=True,
        text=True,
    )


class TestWordCountTC1(unittest.TestCase):
    """TC1: 100 palabras, 99 distintas, 'conservative' aparece 2 veces."""

    def test_tc1(self):
        proc = _run(os.path.join(TC_DIR, "TC1.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Distinct words: 99", proc.stdout)
        self.assertIn("Invalid tokens skipped: 0", proc.stdout)
        self.assertIn("conservative\t2", proc.stdout)


class TestWordCountTC2(unittest.TestCase):
    """TC2: 144 palabras distintas, 'amongst' con frecuencia 4."""

    def test_tc2(self):
        proc = _run(os.path.join(TC_DIR, "TC2.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Distinct words: 144", proc.stdout)
        self.assertIn("amongst\t4", proc.stdout)
        self.assertIn("brass\t4", proc.stdout)


class TestWordCountTC3(unittest.TestCase):
    """TC3: 487 palabras distintas, 'notice' con frecuencia 3."""

    def test_tc3(self):
        proc = _run(os.path.join(TC_DIR, "TC3.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Distinct words: 487", proc.stdout)
        self.assertIn("notice\t3", proc.stdout)


class TestWordCountTC4(unittest.TestCase):
    """TC4: 949 palabras distintas, 'started' con frecuencia 3."""

    def test_tc4(self):
        proc = _run(os.path.join(TC_DIR, "TC4.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Distinct words: 949", proc.stdout)
        self.assertIn("started\t3", proc.stdout)


class TestWordCountTC5(unittest.TestCase):
    """TC5: 3750 palabras distintas, archivo grande."""

    def test_tc5(self):
        proc = _run(os.path.join(TC_DIR, "TC5.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Distinct words: 3750", proc.stdout)
        self.assertIn("kg\t5", proc.stdout)


class TestWordCountInvalidTokens(unittest.TestCase):
    """TC6: archivo con tokens inválidos (números, puntuación)."""

    def test_invalid_tokens(self):
        with tempfile.TemporaryDirectory() as tmpd:
            data_path = os.path.join(tmpd, "data.txt")
            with open(data_path, "w", encoding="utf-8") as f:
                f.write("hello world 123 --- !!!\n")
                f.write("hello again\n")
            proc = _run(data_path, cwd=tmpd)
            self.assertEqual(proc.returncode, 0)
            self.assertIn("Distinct words: 3", proc.stdout)
            self.assertIn("hello\t2", proc.stdout)
            self.assertIn("Invalid tokens skipped: 3", proc.stdout)


class TestWordCountCaseInsensitive(unittest.TestCase):
    """TC7: verifica que las palabras se normalizan a minúsculas."""

    def test_case_insensitive(self):
        with tempfile.TemporaryDirectory() as tmpd:
            data_path = os.path.join(tmpd, "data.txt")
            with open(data_path, "w", encoding="utf-8") as f:
                f.write("Hello HELLO hElLo World world\n")
            proc = _run(data_path, cwd=tmpd)
            self.assertEqual(proc.returncode, 0)
            self.assertIn("Distinct words: 2", proc.stdout)
            self.assertIn("hello\t3", proc.stdout)
            self.assertIn("world\t2", proc.stdout)


if __name__ == "__main__":
    unittest.main()
