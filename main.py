"""make.fun entry: writes the entry text to /output/entry.txt.

The entry text is itself a Node.js 22 program (standard library only)
that reads a JSON array of objects from stdin, keeps the first record
for each id, sorts survivors by ascending numeric id, and writes the
resulting JSON array to stdout with every field preserved.
"""
import os

ENTRY = """\
// JSON Cleanup: keep the first record per id, sort by numeric id.
// Node.js 22, standard library only.
const fs = require("node:fs");

// Read all of stdin, then parse the JSON array of records.
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: index the first record seen for each id.
// Later duplicates (even with different fields) are dropped.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Numeric ascending order. Compare instead of subtracting so
// large safe-integer ids (and negatives) order exactly.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Every field of each surviving record is preserved as parsed.
process.stdout.write(JSON.stringify(sorted) + "\\n");
"""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
