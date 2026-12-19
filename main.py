import os

ENTRY = """// Keep the first record for each id, then sort by numeric id.
const fs = require("node:fs");

const text = fs.readFileSync(0, "utf8").trim();
const records = text === "" ? [] : JSON.parse(text);

// One pass: a Map keyed by id remembers only the first record seen,
// with every field of that record left exactly as parsed.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids with < and > rather than subtraction, so negative ids
// and large safe integers order numerically, never as strings.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

process.stdout.write(JSON.stringify(sorted) + "\\n");
"""


def main():
    # grade-local hands over the output directory through the
    # environment; the sealed grader mounts it at /output. An empty
    # variable counts as unset, so fall back the same way.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
