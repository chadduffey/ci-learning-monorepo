export function renderPage({ apiBaseUrl = "/api", version = "dev" } = {}) {
  return `<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CI Lab</title>
    <style>
      body { font-family: system-ui, sans-serif; margin: 2rem; line-height: 1.5; }
      code { background: #eef2f7; padding: 0.125rem 0.25rem; border-radius: 0.25rem; }
    </style>
  </head>
  <body>
    <h1>CI Lab Web</h1>
    <p>This page was built from the monorepo web service.</p>
    <p>API base URL: <code>${escapeHtml(apiBaseUrl)}</code></p>
    <p>Version: <code>${escapeHtml(version)}</code></p>
  </body>
</html>`;
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}
