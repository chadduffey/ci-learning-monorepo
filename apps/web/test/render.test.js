import assert from "node:assert/strict";
import { test } from "node:test";
import { renderPage } from "../src/render.js";

test("renders service name and version", () => {
  const html = renderPage({ apiBaseUrl: "/backend", version: "test-sha" });

  assert.match(html, /CI Lab Web/);
  assert.match(html, /\/backend/);
  assert.match(html, /test-sha/);
});

test("escapes html values", () => {
  const html = renderPage({ apiBaseUrl: "<script>", version: "dev" });

  assert.doesNotMatch(html, /<script>/);
  assert.match(html, /&lt;script&gt;/);
});
