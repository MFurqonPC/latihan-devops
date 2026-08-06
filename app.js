const http = require("http");

const server = http.createServer((req, res) => {
  res.end("Hello DevOps!");
});

server.listen(3000, () => {
  console.log("Server jalan di port 3000");
});