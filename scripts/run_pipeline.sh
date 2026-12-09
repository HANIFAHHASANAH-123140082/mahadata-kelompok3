#!/usr/bin/env bash
set -e

export PYTHONPATH=.
python src/ingesti.py
python src/pemrosesan.py
python src/pemodelan.py
python src/penyimpanan_nosql.py