#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/ConvertedLatex(EN)/${1:?Usage: bash build.sh GTM001}"
mkdir -p build
for pass in 1 2; do
  xelatex -no-shell-escape -interaction=nonstopmode -file-line-error -halt-on-error -output-directory=build main.tex > "build/pass-$pass.log" || { tail -40 "build/pass-$pass.log"; exit 1; }
done
echo "$PWD/build/main.pdf"
