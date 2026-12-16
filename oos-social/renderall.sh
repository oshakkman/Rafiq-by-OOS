#!/bin/bash
cd "$(dirname "$0")"
for job in "r1 en" "r1 ar" "r2 en" "r2 ar"; do node render.js video $job & done; wait
for job in "r3 en" "r3 ar" "lv en" "lv ar"; do node render.js video $job & done; wait
