const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const PORT = process.env.PORT || 3000;

const logFile = path.join(__dirname, "../logs/access.log");

function writeLog(req, statusCode) {
  const logEntry = {
    timestamp: new Date().toISOString(),
    level: statusCode >= 400 ? "WARN" : "INFO",
    machine_role: "victim",
    source_ip: req.ip,
    method: req.method,
    path: req.originalUrl,
    status: statusCode,
    user_agent: req.get("user-agent") || "unknown"
  };

  fs.appendFileSync(logFile, JSON.stringify(logEntry) + "\n");
  console.log(JSON.stringify(logEntry));
}

app.use((req, res, next) => {
  res.on("finish", () => {
    writeLog(req, res.statusCode);
  });
  next();
});

app.get("/", (req, res) => {
  res.json({
    lab: "Foundations Safe Home Cybersecurity Lab",
    role: "victim machine",
    status: "running",
    message: "Victim application is reachable"
  });
});

app.get("/health", (req, res) => {
  res.json({
    status: "healthy",
    role: "victim machine"
  });
});

app.get("/login", (req, res) => {
  res.json({
    message: "Login page placeholder",
    warning: "This is intentionally simple for a foundational lab"
  });
});

app.use((req, res) => {
  res.status(404).json({
    error: "Not found",
    path: req.originalUrl
  });
});

app.listen(PORT, "0.0.0.0", () => {
  console.log(`Victim app running on port ${PORT}`);
});
