import { mkdir, writeFile } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { renderPage } from "../src/render.js";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const output = resolve(root, "dist", "index.html");

await mkdir(dirname(output), { recursive: true });
await writeFile(
  output,
  renderPage({
    apiBaseUrl: process.env.API_BASE_URL ?? "/api",
    version: process.env.APP_VERSION ?? "local"
  })
);

console.log(`Built ${output}`);
