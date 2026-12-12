#!/bin/bash
set -euo pipefail
out=$1
mkdir -p "$out"
nvcc -O3 -arch=sm_86 -ccbin g++-11 wilson.cu -o "$out/wilson"
sample() {
   local id=$1; shift
   "$out/wilson" "$@" >"$out/$id" 2>"$out/$id.log"
}
sample l6 6 36 10.788 4 5812301 1800 4800 10
sample l8 8 48 11.078 4 6280331 2100 2500 12
sample l10 10 60 11.339 2 1447353 3200 1600 16
sample long6 6 60 10.788 4 9184273 1800 2400 10
sample repeat10 10 60 11.339 2 29978203 4800 800 48
