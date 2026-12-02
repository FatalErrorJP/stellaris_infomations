import fs from "node:fs";
import path from "node:path";

const GENERATED_DIR = path.resolve("src/generated");

function collectHtml(dir, base = "") {
  if (!fs.existsSync(dir)) return [];
  let items = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const rel = base ? `${base}/${entry.name}` : entry.name;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      items = items.concat(collectHtml(full, rel));
    } else if (entry.name.endsWith(".html")) {
      // 例: "index.html" -> "index.html", "guides/foo.html" -> "guides/foo.html"
      items.push({
        sourcePath: `src/generated/${rel.replace(/\\/g, "/")}`,
        permalink: `/${rel.replace(/\\/g, "/")}`,
      });
    }
  }
  return items;
}

export default function () {
  return collectHtml(GENERATED_DIR);
}