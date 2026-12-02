#!/usr/bin/env bash
# Re-run everything: top 500 list -> trimmed person pages -> composers.md
set -e; cd "$(dirname "$0")"; mkdir -p raw persons
for i in 0 50 100 150 200 250 300 350 400 450; do
  curl -s --compressed -A "Mozilla/5.0" "https://myanimelist.net/people.php?limit=$i" -o raw/people_$i.html; sleep 1; done
python3 -I parse_top.py raw/people_*.html > top500.tsv
# gzip transfer + keep only the "Anime Staff Positions" section (~118 KB down, ~45 KB kept per person)
cut -f2,5 top500.tsv | while IFS=$'\t' read id url; do
  [ -s persons/$id.html ] || { curl -s -m 30 --compressed -A "Mozilla/5.0" "$url" | python3 -I trim.py > persons/$id.html; sleep 1; }; done
python3 -I finalize.py . > composers_table.md
rm -rf raw persons
