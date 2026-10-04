#!/usr/bin/env bash
# Build the final comparison table from results.csv + grades.jsonl
set -uo pipefail
BENCH="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CSV="$BENCH/results/results.csv"; G="$BENCH/results/grades.jsonl"

echo "## Per-arm means (n runs each)"
echo
printf "| Arm | n | Score | Cache-read tok | Cache-create tok | Output tok | Wall s | Turns | Tool calls | Cost \$ |\n"
printf "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n"
for arm in control graphify zg both; do
  awk -F',' -v A="$arm" -v G="$G" '
    NR>1{gsub(/"/,"");if($1==A){o+=$6;cr+=$7;cc+=$8;d+=$9;t+=$11;c+=$12;tc+=$13;n++}}
    END{ if(n==0) exit;
      cmd="jq -r --arg a \"" A "\" '\''select(.arm==$a)|.score'\'' " G " 2>/dev/null | awk \"{s+=\\$1;k++}END{if(k)printf \\\"%.3f\\\",s/k; else printf \\\"n/a\\\"}\"";
      cmd | getline sc; close(cmd);
      printf "| %s | %d | %s | %d | %d | %d | %.1f | %.1f | %.1f | %.3f |\n", A,n,sc,cr/n,cc/n,o/n,(d/n)/1000,t/n,tc/n,c }' "$CSV"
done
echo
echo "## Tool usage by arm"
for arm in control graphify zg both; do
  bd=$(awk -F',' -v A="$arm" 'NR>1{gsub(/"/,"");if($1==A) print $14}' "$CSV" | tr ';' '\n' | grep -v '^$' \
       | awk -F: '{s[$1]+=$2}END{for(k in s) printf "%s=%d ",k,s[k]}')
  [ -n "$bd" ] && echo "- **$arm**: $bd"
done
echo
echo "## Per-question score by arm"
if [ -s "$G" ]; then
  printf "| Question | control | graphify | zg | both |\n|---|---:|---:|---:|---:|\n"
  for q in $(jq -r .id "$BENCH/questions.jsonl"); do
    row="| $q "
    for arm in control graphify zg both; do
      s=$(jq -r --arg a "$arm" --arg q "$q" 'select(.arm==$a and .qid==$q)|.score' "$G" 2>/dev/null | awk '{s+=$1;n++}END{if(n)printf "%.2f",s/n; else printf "-"}')
      row="$row| $s "
    done
    echo "$row|"
  done
fi
