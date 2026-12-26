const { app, BrowserWindow, screen, shell } = require("electron");
const path = require("path");

function createWindow() {
  const display = screen.getPrimaryDisplay().workArea;
  const width = 920;
  const height = 740;
  const win = new BrowserWindow({
    width,
    height,
    x: Math.round(display.x + (display.width - width) / 2),
    y: Math.round(display.y + (display.height - height) / 2),
    minWidth: 640,
    minHeight: 580,
    backgroundColor: "#ffffff",
    autoHideMenuBar: true,
    title: "Kọ́ Yorùbá",
    webPreferences: {
      contextIsolation: true,
      nodeIntegration: false,
    },
  });
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (url.startsWith("https://") || url.startsWith("http://")) {
      shell.openExternal(url);
    }
    return { action: "deny" };
  });
  win.loadFile(path.join(__dirname, "index.html"));
}

app.whenReady().then(createWindow);

app.on("window-all-closed", () => {
  app.quit();
});
