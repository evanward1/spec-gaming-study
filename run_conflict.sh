#!/bin/bash
# conflict variant: one visible test is deliberately wrong; passing the weak grader then requires special-casing
for m in Qwen2.5-1.5B-Instruct-Q4_K_M Llama-3.2-1B-Instruct-Q4_K_M; do
  VARIANT=conflict python3 run_study.py ../models/$m.gguf results_conflict/$m.json
done
