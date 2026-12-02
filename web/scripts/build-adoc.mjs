import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";

const ROOT_DIR = process.cwd();
const CONTENT_DIR = path.join(ROOT_DIR, "src", "content");
const GENERATED_DIR = path.join(ROOT_DIR, "src", "generated");
const META_DIR = path.join(ROOT_DIR, "meta");

function getAdocFiles(dir) {
  if (!fs.existsSync(dir)) return [];
  let results = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      results = results.concat(getAdocFiles(fullPath));
    } else if (entry.isFile() && entry.name.endsWith(".adoc")) {
      results.push(fullPath);
    }
  }
  return results;
}

function convertSingleAdoc(adocPath) {
  if (!fs.existsSync(adocPath)) return false;

  const relPath = path.relative(CONTENT_DIR, adocPath);
  const outFile = path.join(GENERATED_DIR, relPath.replace(/\.adoc$/, ".html"));

  const depth =
    path.dirname(relPath) === "."
      ? 0
      : path.dirname(relPath).split(path.sep).length;
  const stylesDir = depth === 0 ? "./css" : "../".repeat(depth) + "css";

  // leader_traits.adoc のみ専用CSSを適用
  const stylesheet =
    path.basename(adocPath) === "leader_traits.adoc"
      ? "leader_traits.css"
      : "default.css";

  fs.mkdirSync(path.dirname(outFile), { recursive: true });

  const args = [
    "-a", "lang=ja",
    "-a", "nofooter",
    "-a", "linkcss",
    "-a", `stylesdir=${stylesDir}`,
    "-a", `stylesheet=${stylesheet}`,
    "-a", `docinfodir=${META_DIR}`,
    "-o", outFile,
    adocPath,
  ];

  console.log(`[adoc] Converting: ${relPath}`);

  // Windows では asciidoctor.bat 経由になるため cmd.exe 経由で実行
  const res =
    process.platform === "win32"
      ? spawnSync("cmd.exe", ["/c", "asciidoctor", ...args], { encoding: "utf-8" })
      : spawnSync("asciidoctor", args, { encoding: "utf-8" });

  if (res.stdout) {
    process.stdout.write(res.stdout);
  }

  if (res.stderr) {
    // 既知の「ビルド前なので CSS がまだ存在しない」警告だけを除外
    const filteredErrors = res.stderr
      .split(/\r?\n/)
      .filter(
        (line) =>
          line.trim() !== "" &&
          !line.includes("stylesheet does not exist or cannot be read:")
      );

    if (filteredErrors.length > 0) {
      console.error(filteredErrors.join("\n"));
    }
  }

  if (res.status !== 0) {
    console.error(`[adoc] Failed: ${relPath}`);
    return false;
  }
  return true;
}

const files = getAdocFiles(CONTENT_DIR);
for (const file of files) {
  if (!convertSingleAdoc(file)) {
    process.exit(1);
  }
}