"""Tests para computeStatistics.py usando los TC provistos."""
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "source", "computeStatistics.py")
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


class TestComputeStatisticsTC1(unittest.TestCase):
    """TC1: 400 enteros, sin datos inválidos."""

    def test_tc1(self):
        proc = _run(os.path.join(TC_DIR, "TC1.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Cantidad (válidos): 400", proc.stdout)
        self.assertIn("Elementos inválidos ignorados: 0", proc.stdout)
        self.assertIn("Media: 242.32", proc.stdout)
        self.assertIn("Mediana: 239.5", proc.stdout)
        self.assertIn("Moda(s):", proc.stdout)


class TestComputeStatisticsTC2(unittest.TestCase):
    """TC2: 1977 enteros, sin datos inválidos."""

    def test_tc2(self):
        proc = _run(os.path.join(TC_DIR, "TC2.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Cantidad (válidos): 1977", proc.stdout)
        self.assertIn("Elementos inválidos ignorados: 0", proc.stdout)
        self.assertIn("Media: 250.784", proc.stdout)
        self.assertIn("Mediana: 247.0", proc.stdout)


class TestComputeStatisticsTC3(unittest.TestCase):
    """TC3: 12624 enteros, sin datos inválidos."""

    def test_tc3(self):
        proc = _run(os.path.join(TC_DIR, "TC3.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Cantidad (válidos): 12624", proc.stdout)
        self.assertIn("Mediana: 249.0", proc.stdout)


class TestComputeStatisticsTC4(unittest.TestCase):
    """TC4: 12624 números decimales, sin datos inválidos."""

    def test_tc4(self):
        proc = _run(os.path.join(TC_DIR, "TC4.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Cantidad (válidos): 12624", proc.stdout)
        self.assertIn("Mediana: 147.75", proc.stdout)


class TestComputeStatisticsTC5(unittest.TestCase):
    """TC5: 311 válidos, 2 inválidos (ABA, ll)."""

    def test_tc5(self):
        proc = _run(os.path.join(TC_DIR, "TC5.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Cantidad (válidos): 311", proc.stdout)
        self.assertIn("Elementos inválidos ignorados: 2", proc.stdout)
        self.assertIn("DatoInválido", proc.stderr)


class TestComputeStatisticsTC6(unittest.TestCase):
    """TC6: 3000 números muy grandes, sin moda."""

    def test_tc6(self):
        proc = _run(os.path.join(TC_DIR, "TC6.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Cantidad (válidos): 3000", proc.stdout)
        self.assertIn("Moda: (sin moda)", proc.stdout)


class TestComputeStatisticsTC7(unittest.TestCase):
    """TC7: 12767 números grandes válidos, 2 inválidos, sin moda."""

    def test_tc7(self):
        proc = _run(os.path.join(TC_DIR, "TC7.txt"))
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Cantidad (válidos): 12767", proc.stdout)
        self.assertIn("Elementos inválidos ignorados: 2", proc.stdout)
        self.assertIn("Moda: (sin moda)", proc.stdout)
        self.assertIn("DatoInválido", proc.stderr)


if __name__ == "__main__":
    unittest.main()
