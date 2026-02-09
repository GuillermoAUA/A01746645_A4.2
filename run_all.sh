#!/usr/bin/env bash
# Run all three exercises with provided test files (Bash)
# Usage: bash run_all.sh  or chmod +x run_all.sh && ./run_all.sh

PYTHON_CMD=""
if command -v python3 >/dev/null 2>&1; then
  PYTHON_CMD=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON_CMD=python
else
  echo "Python no encontrado en el PATH. Instala Python 3." >&2
  exit 1
fi

echo "Usando: $PYTHON_CMD"

$PYTHON_CMD computeStatistics.py tests/numbers.txt
$PYTHON_CMD convertNumbers.py tests/numbers_for_conversion.txt
$PYTHON_CMD wordCount.py tests/words.txt

echo "Ejecución completa. Revise: StatisticsResults.txt, ConvertionResults.txt, WordCountResults.txt"
