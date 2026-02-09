"""Tests para convertNumbers.py usando los TC provistos."""
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "source", "convertNumbers.py")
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


class TestConvertNumbersTC1(unittest.TestCase):
    """TC1: 200 enteros grandes positivos."""

    def test_tc1(self):
        proc = _run(os.path.join(TC_DIR, "TC1.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Count (valid): 200", proc.stdout)
        self.assertIn("Invalid items skipped: 0", proc.stdout)
        self.assertIn("6980368\t11010101000001100010000\t6A8310", proc.stdout)


class TestConvertNumbersTC2(unittest.TestCase):
    """TC2: 200 enteros grandes positivos (otro conjunto)."""

    def test_tc2(self):
        proc = _run(os.path.join(TC_DIR, "TC2.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Count (valid): 200", proc.stdout)
        self.assertIn("7116776\t11011001001011111101000\t6C97E8", proc.stdout)
        self.assertIn("39\t100111\t27", proc.stdout)


class TestConvertNumbersTC3(unittest.TestCase):
    """TC3: 200 enteros con negativos (complemento a 2)."""

    def test_tc3(self):
        proc = _run(os.path.join(TC_DIR, "TC3.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Count (valid): 200", proc.stdout)
        self.assertIn("Invalid items skipped: 0", proc.stdout)
        self.assertIn("-39\t1111011001\tFFFFFFFFD9", proc.stdout)
        self.assertIn("-36\t1111011100\tFFFFFFFFDC", proc.stdout)
        self.assertIn("8\t1000\t8", proc.stdout)


class TestConvertNumbersTC4(unittest.TestCase):
    """TC4: enteros con negativos y 3 tokens inválidos (ABC, ERR, VAL)."""

    def test_tc4(self):
        proc = _run(os.path.join(TC_DIR, "TC4.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Count (valid): 38", proc.stdout)
        self.assertIn("Invalid items skipped: 3", proc.stdout)
        self.assertIn("DatoInválido", proc.stderr)
        self.assertIn("-6\t1111111010\tFFFFFFFFFA", proc.stdout)


class TestConvertNumbersZero(unittest.TestCase):
    """TC5: valor cero y valores pequeños."""

    def test_zero_and_small(self):
        with tempfile.TemporaryDirectory() as tmpd:
            data_path = os.path.join(tmpd, "data.txt")
            with open(data_path, "w", encoding="utf-8") as f:
                f.write("0\n1\n255\n")
            proc = _run(data_path, cwd=tmpd)
            self.assertEqual(proc.returncode, 0)
            self.assertIn("0\t0\t0", proc.stdout)
            self.assertIn("1\t1\t1", proc.stdout)
            self.assertIn("255\t11111111\tFF", proc.stdout)


class TestConvertNumbersNegativeSingle(unittest.TestCase):
    """TC6: un solo número negativo."""

    def test_negative_single(self):
        with tempfile.TemporaryDirectory() as tmpd:
            data_path = os.path.join(tmpd, "data.txt")
            with open(data_path, "w", encoding="utf-8") as f:
                f.write("-1\n")
            proc = _run(data_path, cwd=tmpd)
            self.assertEqual(proc.returncode, 0)
            self.assertIn("-1\t1111111111\tFFFFFFFFFF", proc.stdout)


class TestConvertNumbersAllInvalid(unittest.TestCase):
    """TC7: archivo con solo datos inválidos (debe fallar)."""

    def test_all_invalid(self):
        with tempfile.TemporaryDirectory() as tmpd:
            data_path = os.path.join(tmpd, "data.txt")
            with open(data_path, "w", encoding="utf-8") as f:
                f.write("abc\nhello\n3.14\n")
            proc = _run(data_path, cwd=tmpd)
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("DatoInválido", proc.stderr)


if __name__ == "__main__":
    unittest.main()
