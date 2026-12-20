const http = require("http");

const PORT = process.env.PORT || 3000;
const VERSION = process.env.APP_VERSION || "unknown";

const server = http.createServer((req, res) => {
  res.writeHead(200, { "Content-Type": "application/json" });
  res.end(
    JSON.stringify({
      message: "Hello from Task 11 - Registry and Image Tags",
      version: VERSION,
      time: new Date().toISOString(),
    })
  );
});

server.listen(PORT, () => {
  console.log(`App v${VERSION} listening on port ${PORT}`);
});