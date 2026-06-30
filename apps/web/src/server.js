import http from "node:http";
import { renderPage } from "./render.js";

const port = Number.parseInt(process.env.PORT ?? "8080", 10);

const server = http.createServer((request, response) => {
  if (request.url === "/healthz") {
    sendJson(response, 200, {
      status: "ok",
      service: "web",
      version: process.env.APP_VERSION ?? "dev"
    });
    return;
  }

  if (request.url === "/" || request.url === "/index.html") {
    const body = renderPage({
      apiBaseUrl: process.env.API_BASE_URL ?? "/api",
      version: process.env.APP_VERSION ?? "dev"
    });
    response.writeHead(200, {
      "content-type": "text/html; charset=utf-8",
      "content-length": Buffer.byteLength(body)
    });
    response.end(body);
    return;
  }

  sendJson(response, 404, { error: "not_found" });
});

server.listen(port, "0.0.0.0", () => {
  console.log(`web listening on :${port}`);
});

function sendJson(response, statusCode, payload) {
  const body = JSON.stringify(payload);
  response.writeHead(statusCode, {
    "content-type": "application/json",
    "content-length": Buffer.byteLength(body)
  });
  response.end(body);
}
