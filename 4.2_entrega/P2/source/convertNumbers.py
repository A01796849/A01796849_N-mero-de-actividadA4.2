#!/usr/bin/env python3  # pylint: disable=invalid-name
"""
convertNumbers.py

Programa CLI para convertir números a:
- binario (base 2)
- hexadecimal (base 16)

Invocación mínima:
    python convertNumbers.py fileWithData.txt

Salida:
- Imprime resultados en consola
- Escribe resultados en ConvertionResults.txt (según enunciado)

Reglas:
- Conversión con algoritmos básicos (sin bin(), hex(), format(), etc.).
- Manejo de datos inválidos: reportar en consola y continuar.
- Incluye tiempo transcurrido al final.
- Estilo PEP 8.
"""

from __future__ import annotations

import sys
import time
from typing import List, Tuple


OUTPUT_FILENAME = "ConvertionResults.txt"
HEX_DIGITS = "0123456789ABCDEF"


def _tokenize(line: str) -> List[str]:
    """Divide una línea en tokens candidatos a número (espacios/comas/punto y coma)."""
    normalized = line.replace(",", " ").replace(";", " ").strip()
    return [token for token in normalized.split() if token]


def read_integers(file_path: str) -> Tuple[List[int], int]:
    """
    Lee enteros desde un archivo.

    Nota: Para este ejercicio, solo se aceptan enteros. Decimales se tratan
    como inválidos.
    """
    values: List[int] = []
    invalid_count = 0

    with open(file_path, "r", encoding="utf-8") as f:
        for line_no, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            if not line:
                continue

            for token in _tokenize(line):
                try:
                    if "." in token or "e" in token.lower():
                        raise ValueError
                    values.append(int(token))
                except ValueError:
                    invalid_count += 1
                    print(
                        f"[DatoInválido] línea {line_no}: token '{token}' ignorado.",
                        file=sys.stderr,
                    )

    return values, invalid_count


def _convert_positive_to_base(n: int, base: int) -> str:
    """Convierte n>=0 a base indicada usando divisiones sucesivas."""
    if n == 0:
        return "0"

    digits: List[str] = []
    current = n
    while current > 0:
        remainder = current % base
        digits.append(HEX_DIGITS[remainder])
        current //= base

    result_chars: List[str] = []
    i = len(digits) - 1
    while i >= 0:
        result_chars.append(digits[i])
        i -= 1
    return "".join(result_chars)


def to_binary(n: int) -> str:
    """Convierte entero a binario (complemento a 2 de 10 bits para negativos)."""
    if n < 0:
        twos = (1 << 10) + n
        return _convert_positive_to_base(twos, 2)
    return _convert_positive_to_base(n, 2)


def to_hex(n: int) -> str:
    """Convierte entero a hexadecimal (complemento a 2 de 40 bits para negativos)."""
    if n < 0:
        twos = (1 << 40) + n
        return _convert_positive_to_base(twos, 16)
    return _convert_positive_to_base(n, 16)


def format_results(values: List[int], invalid_count: int, elapsed: float) -> str:
    """Construye el texto de salida con las conversiones."""
    lines: List[str] = []
    lines.append("Conversion Results (Binary / Hexadecimal)")
    lines.append("=" * 44)
    lines.append(f"Count (valid): {len(values)}")
    lines.append(f"Invalid items skipped: {invalid_count}")
    lines.append("")
    lines.append("Decimal\tBinary\tHex")
    lines.append("-" * 44)

    for v in values:
        lines.append(f"{v}\t{to_binary(v)}\t{to_hex(v)}")

    lines.append("")
    lines.append(f"Elapsed time (s): {elapsed:.6f}")
    return "\n".join(lines) + "\n"


def write_results(text: str, out_file: str = OUTPUT_FILENAME) -> None:
    """Escribe resultados a un archivo."""
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(text)


def _usage() -> str:
    return (
        "Usage:\n"
        "  python convertNumbers.py fileWithData.txt\n\n"
        "Notes:\n"
        "- Input numbers must be integers.\n"
        "- Numbers may be separated by whitespace, commas, or semicolons.\n"
        "- Invalid tokens are reported and skipped.\n"
        "- Results are written to ConvertionResults.txt\n"
    )


def main(argv: List[str]) -> int:
    """Punto de entrada CLI."""
    if len(argv) < 2:
        print(_usage(), file=sys.stderr)
        return 2

    file_path = argv[1]
    start = time.perf_counter()

    try:
        values, invalid_count = read_integers(file_path)
    except FileNotFoundError:
        print(f"Error: file not found: {file_path}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"Error reading file: {exc}", file=sys.stderr)
        return 2

    if not values:
        print("Error: no valid integer data found in the file.", file=sys.stderr)
        return 2

    elapsed = time.perf_counter() - start
    _ = format_results(values, invalid_count, elapsed)
    elapsed = time.perf_counter() - start
    results_text = format_results(values, invalid_count, elapsed)

    print(results_text, end="")
    try:
        write_results(results_text, OUTPUT_FILENAME)
    except OSError as exc:
        print(f"Error writing output file: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
