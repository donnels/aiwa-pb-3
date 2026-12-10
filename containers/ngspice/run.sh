#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
mkdir -p "${repo_root}/results/circuit"

docker build -t aiwa-pb3-ngspice "${repo_root}/containers/ngspice"
docker run --rm \
  -v "${repo_root}/kicad:/work:ro" \
  -v "${repo_root}/results/circuit:/results" \
  aiwa-pb3-ngspice \
  -b -o /results/pb3-architecture-sizing.raw.log /work/pb3-architecture-sizing.cir

grep -E '^(vout_avg|vout_min|vout_max|vbat[[:space:]]|load_current)' \
  "${repo_root}/results/circuit/pb3-architecture-sizing.raw.log" \
  > "${repo_root}/results/circuit/pb3-architecture-sizing.log"
rm "${repo_root}/results/circuit/pb3-architecture-sizing.raw.log"
