import { readFile } from "node:fs/promises";
import { dirname, relative, resolve } from "node:path";
import { readdir } from "node:fs/promises";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const files = await listFiles(root);
const problems = [];

for (const file of files) {
  if (!/\.(js|json|md)$/.test(file)) {
    continue;
  }

  const content = await readFile(file, "utf8");
  const lines = content.split("\n");
  lines.forEach((line, index) => {
    if (/\s+$/.test(line)) {
      problems.push(`${relative(root, file)}:${index + 1} trailing whitespace`);
    }
    if (line.includes("\t")) {
      problems.push(`${relative(root, file)}:${index + 1} tab character`);
    }
  });
}

if (problems.length > 0) {
  console.error(problems.join("\n"));
  process.exit(1);
}

console.log(`Lint OK: ${files.length} files checked.`);

async function listFiles(directory) {
  const entries = await readdir(directory, { withFileTypes: true });
  const nested = await Promise.all(
    entries.map(async (entry) => {
      const fullPath = resolve(directory, entry.name);
      if (entry.name === "node_modules" || entry.name === "dist") {
        return [];
      }
      if (entry.isDirectory()) {
        return listFiles(fullPath);
      }
      return [fullPath];
    })
  );
  return nested.flat();
}
