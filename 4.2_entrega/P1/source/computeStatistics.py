#!/usr/bin/env python3  # pylint: disable=invalid-name
"""
computeStatistics.py

Programa CLI para calcular estadísticas descriptivas (POBLACIONALES)
a partir de un archivo con números.

Invocación mínima:
    python computeStatistics.py fileWithData.txt

Salida:
- Imprime resultados en consola
- Escribe resultados en StatisticsResults.txt

Estadísticas requeridas (poblacionales):
- Media
- Mediana
- Moda
- Varianza poblacional (divide entre N)
- Desviación estándar poblacional (raíz de varianza poblacional)

Reglas:
- Cálculos con algoritmos básicos (sin librerías de estadística).
- Manejo de datos inválidos: reportar en consola y continuar.
- Incluye tiempo transcurrido al final.
- Estilo PEP 8.
"""

from __future__ import annotations

import math
import sys
import time
from typing import List, Tuple


OUTPUT_FILENAME = "StatisticsResults.txt"


def _tokenize(line: str) -> List[str]:
    """Divide una línea en tokens candidatos a número (espacios/comas/punto y coma)."""
    normalized = line.replace(",", " ").replace(";", " ").strip()
    return [token for token in normalized.split() if token]


def read_numbers(file_path: str) -> Tuple[List[float], int]:
    """
    Lee números desde un archivo de texto.

    Devuelve:
        (valores_validos, contador_invalidos)

    Tokens inválidos se reportan a stderr y se ignoran.
    """
    values: List[float] = []
    invalid_count = 0

    with open(file_path, "r", encoding="utf-8") as f:
        for line_no, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            if not line:
                continue

            for token in _tokenize(line):
                try:
                    values.append(float(token))
                except ValueError:
                    invalid_count += 1
                    print(
                        f"[DatoInválido] línea {line_no}: token '{token}' ignorado.",
                        file=sys.stderr,
                    )

    return values, invalid_count


def mean(values: List[float]) -> float:
    """Calcula la media aritmética."""
    total = 0.0
    n = 0
    for v in values:
        total += v
        n += 1
    if n == 0:
        raise ValueError("No se puede calcular la media con un conjunto vacío.")
    return total / n


def median(values: List[float]) -> float:
    """Calcula la mediana (requiere ordenar una copia)."""
    n = len(values)
    if n == 0:
        raise ValueError("No se puede calcular la mediana con un conjunto vacío.")

    sorted_vals = list(values)
    sorted_vals.sort()
    mid = n // 2
    if n % 2 == 1:
        return sorted_vals[mid]
    return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2.0


def mode(values: List[float]) -> Tuple[List[float], int]:
    """
    Calcula la(s) moda(s).

    Devuelve:
        (lista_de_modas, frecuencia)

    Si todas las frecuencias máximas son 1, se considera "sin moda".
    """
    if not values:
        raise ValueError("No se puede calcular la moda con un conjunto vacío.")

    counts = {}
    for v in values:
        counts[v] = counts.get(v, 0) + 1

    max_count = 0
    for c in counts.values():
        max_count = max(max_count, c)

    if max_count <= 1:
        return ([], 1)

    modes = [val for val, c in counts.items() if c == max_count]
    modes.sort()
    return (modes, max_count)


def variance_population(values: List[float]) -> float:
    """
    Varianza poblacional: sum((xi - mu)^2) / N.
    Algoritmo de dos pasadas (más estable que una sola pasada).
    """
    n = len(values)
    if n == 0:
        raise ValueError("No se puede calcular varianza con un conjunto vacío.")

    m = mean(values)
    sse = 0.0
    for v in values:
        diff = v - m
        sse += diff * diff
    return sse / n


def stddev_population(values: List[float]) -> float:
    """Desviación estándar poblacional: sqrt(varianza poblacional)."""
    return math.sqrt(variance_population(values))


def format_results(values: List[float], invalid_count: int, elapsed: float) -> str:
    """Construye el texto de salida (con métricas poblacionales)."""
    n = len(values)
    m = mean(values)
    med = median(values)
    modes, freq = mode(values)
    var_pop = variance_population(values)
    std_pop = math.sqrt(var_pop)

    lines = []
    lines.append("Resultados de Estadística Descriptiva (Poblacional)")
    lines.append("=" * 54)
    lines.append(f"Cantidad (válidos): {n}")
    lines.append(f"Elementos inválidos ignorados: {invalid_count}")
    lines.append("")
    lines.append(f"Media: {m}")
    lines.append(f"Mediana: {med}")
    if modes:
        modes_txt = ", ".join(str(x) for x in modes)
        lines.append(f"Moda(s): {modes_txt} (frecuencia: {freq})")
    else:
        lines.append("Moda: (sin moda)")
    lines.append("")
    lines.append(f"Varianza poblacional: {var_pop}")
    lines.append(f"Desv. estándar poblacional: {std_pop}")
    lines.append("")
    lines.append(f"Tiempo transcurrido (s): {elapsed:.6f}")
    return "\n".join(lines) + "\n"


def write_results(text: str, out_file: str = OUTPUT_FILENAME) -> None:
    """Escribe resultados a un archivo."""
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(text)


def _usage() -> str:
    return (
        "Uso:\n"
        "  python computeStatistics.py fileWithData.txt\n\n"
        "Notas:\n"
        "- Los números pueden estar separados por espacios, comas o punto y coma.\n"
        "- Tokens inválidos se reportan y se ignoran.\n"
        "- Los resultados se guardan en StatisticsResults.txt\n"
    )


def main(argv: List[str]) -> int:
    """Punto de entrada CLI."""
    if len(argv) < 2:
        print(_usage(), file=sys.stderr)
        return 2

    file_path = argv[1]
    start = time.perf_counter()

    try:
        values, invalid_count = read_numbers(file_path)
    except FileNotFoundError:
        print(f"Error: archivo no encontrado: {file_path}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"Error al leer el archivo: {exc}", file=sys.stderr)
        return 2

    if not values:
        print("Error: no se encontraron datos numéricos válidos.", file=sys.stderr)
        return 2

    elapsed = time.perf_counter() - start
    _ = format_results(values, invalid_count, elapsed)
    elapsed = time.perf_counter() - start
    results_text = format_results(values, invalid_count, elapsed)

    print(results_text, end="")
    try:
        write_results(results_text, OUTPUT_FILENAME)
    except OSError as exc:
        print(f"Error al escribir el archivo de salida: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
