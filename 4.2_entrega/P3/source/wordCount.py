#!/usr/bin/env python3  # pylint: disable=invalid-name
"""
wordCount.py

Programa CLI para contar palabras distintas y su frecuencia en un archivo.

Invocación mínima:
    python wordCount.py fileWithData.txt

Salida:
- Imprime resultados en consola
- Escribe resultados en WordCountResults.txt

Reglas:
- Cálculo con algoritmos básicos (sin librerías de NLP).
- Manejo de datos inválidos: reportar en consola y continuar.
- Incluye tiempo transcurrido al final.
- Estilo PEP 8.
"""

from __future__ import annotations

import string
import sys
import time
from typing import Dict, List, Tuple


OUTPUT_FILENAME = "WordCountResults.txt"
PUNCT_TO_STRIP = string.punctuation


def _tokenize_words(line: str) -> List[str]:
    """Divide una línea por espacios (múltiples) en tokens candidatos a palabra."""
    return [token for token in line.strip().split() if token]


def _normalize_word(token: str) -> str:
    """Normaliza: minúsculas y quita puntuación al inicio/fin."""
    return token.strip(PUNCT_TO_STRIP).lower()


def read_words(file_path: str) -> Tuple[List[str], int]:
    """
    Lee palabras desde un archivo.

    Consideramos inválido:
    - token que, tras normalizar, queda vacío
    - token que no contiene ninguna letra (ej. '123', '---')
    """
    words: List[str] = []
    invalid_count = 0

    with open(file_path, "r", encoding="utf-8") as f:
        for line_no, raw_line in enumerate(f, start=1):
            if not raw_line.strip():
                continue

            for token in _tokenize_words(raw_line):
                w = _normalize_word(token)
                if not w:
                    invalid_count += 1
                    print(
                        f"[DatoInválido] línea {line_no}: token '{token}' ignorado (vacío).",
                        file=sys.stderr,
                    )
                    continue

                has_letter = False
                for ch in w:
                    if ch.isalpha():
                        has_letter = True
                        break

                if not has_letter:
                    invalid_count += 1
                    print(
                        f"[DatoInválido] línea {line_no}: token '{token}' ignorado (sin letras).",
                        file=sys.stderr,
                    )
                    continue

                words.append(w)

    return words, invalid_count


def count_frequencies(words: List[str]) -> Dict[str, int]:
    """Cuenta frecuencias con un diccionario."""
    counts: Dict[str, int] = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts


def format_results(counts: Dict[str, int], invalid_count: int, elapsed: float) -> str:
    """Formatea resultados ordenando por frecuencia desc y luego alfabético."""
    items = list(counts.items())
    items.sort(key=lambda x: (-x[1], x[0]))

    lines: List[str] = []
    lines.append("Word Count Results")
    lines.append("=" * 18)
    lines.append(f"Distinct words: {len(counts)}")
    lines.append(f"Invalid tokens skipped: {invalid_count}")
    lines.append("")
    lines.append("Word\tFrequency")
    lines.append("-" * 18)

    for word, freq in items:
        lines.append(f"{word}\t{freq}")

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
        "  python wordCount.py fileWithData.txt\n\n"
        "Notes:\n"
        "- Words are separated by whitespace.\n"
        "- Some punctuation is stripped from the ends of words.\n"
        "- Invalid tokens are reported and skipped.\n"
        "- Results are written to WordCountResults.txt\n"
    )


def main(argv: List[str]) -> int:
    """Punto de entrada CLI."""
    if len(argv) < 2:
        print(_usage(), file=sys.stderr)
        return 2

    file_path = argv[1]
    start = time.perf_counter()

    try:
        words, invalid_count = read_words(file_path)
    except FileNotFoundError:
        print(f"Error: file not found: {file_path}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"Error reading file: {exc}", file=sys.stderr)
        return 2

    if not words:
        print("Error: no valid words found in the file.", file=sys.stderr)
        return 2

    counts = count_frequencies(words)

    elapsed = time.perf_counter() - start
    _ = format_results(counts, invalid_count, elapsed)
    elapsed = time.perf_counter() - start
    results_text = format_results(counts, invalid_count, elapsed)

    print(results_text, end="")
    try:
        write_results(results_text, OUTPUT_FILENAME)
    except OSError as exc:
        print(f"Error writing output file: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
