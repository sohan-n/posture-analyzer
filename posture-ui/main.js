const { app, BrowserWindow, Tray, Menu, nativeImage, Notification } = require("electron");
const path = require("path");
const axios = require("axios");

let mainWindow;
let tray;

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 900,
    height: 700,
    webPreferences: {
      preload: path.join(__dirname, "preload.js"),
      nodeIntegration: true,
      contextIsolation: false,
    },
  });

  mainWindow.loadFile(path.join(__dirname, "ui", "index.html"));
}

function createTray() {
  tray = new Tray(nativeImage.createFromPath(path.join(__dirname, "icon.png")));
  const contextMenu = Menu.buildFromTemplate([
    {
      label: "Open Posture App",
      click: () => mainWindow.show(),
    },
    { type: "separator" },
    {
      label: "Start Tracking",
      click: () => axios.post("http://localhost:8000/start"),
    },
    {
      label: "Stop Tracking",
      click: () => axios.post("http://localhost:8000/stop"),
    },
    { type: "separator" },
    {
      label: "Quit",
      click: () => app.quit(),
    },
  ]);
  tray.setToolTip("Posture Monitor");
  tray.setContextMenu(contextMenu);
}

app.whenReady().then(() => {
  createWindow();
  createTray();
});

// Optional: ping backend health on start
app.whenReady().then(async () => {
  try {
    await axios.get("http://localhost:8000/health");
    console.log("Backend reachable");
  } catch (err) {
    console.warn("Backend not reachable at startup:", err?.message);
  }
});

app.on("window-all-closed", () => {
  if (process.platform !== "darwin") {
    app.quit();
  }
});

app.on("activate", () => {
  if (BrowserWindow.getAllWindows().length === 0) {
    createWindow();
  }
});

