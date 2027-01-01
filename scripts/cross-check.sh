#!/bin/sh
# Cross-check: Blood and Rust twins must print the identical report line.
set -eu
cd "$(dirname "$0")/.."

blood_out=$(cd blood && blood run)
rust_out=$(cd rust && cargo run --quiet)

echo "blood: $blood_out"
echo "rust:  $rust_out"
if [ "$blood_out" = "$rust_out" ]; then
  echo "cross-check: MATCH"
else
  echo "cross-check: MISMATCH" >&2
  exit 1
fi
