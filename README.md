# JSON Cleanup Sprint: One Program, Perfect Output

make.fun entry: `main.py` writes one text to `/output/entry.txt`: the
source code of a Node.js 22 program (standard library only) that reads
a JSON array of objects from stdin, keeps the first record for each
`id`, sorts survivors by ascending numeric `id`, and writes the
resulting JSON array to stdout with every field preserved. The entry
text is 846 characters, inside the 1–1000 character gate; a judge
model compares the code pairwise on correctness first, then
efficiency, clarity, and output discipline.

- Reads all of stdin synchronously (`fs.readFileSync(0, "utf8")`) and
  parses the JSON array of records.
- One pass with a `Map` indexes the first record seen for each `id`;
  later duplicates are dropped even if their other fields differ.
  O(n) indexing plus the final sort, no quadratic scans.
- Survivors are sorted by ascending numeric `id` with an explicit
  `<` / `>` comparator instead of subtraction, so negative ids and
  large safe-integer ids order exactly, never as strings.
- Surviving records are the original parsed objects, so every field
  is preserved; stdout is exactly the resulting JSON array plus a
  trailing newline. An empty input array yields `[]`.

Local validation: generated `entry.txt`, checked its character count,
and ran the embedded JavaScript with Node on duplicate-id,
negative-id, large safe-integer, empty-array, and single-record
cases. All passed.

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/meteorkmj/json-cleanup/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/meteorkmj/json-cleanup/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
