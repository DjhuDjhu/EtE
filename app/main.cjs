// Eggzy the Exiled, Windows program: one window around the Eggzy page, one keybind, prices and updates from GitHub.
const { app, BrowserWindow, globalShortcut, ipcMain, nativeImage, net, protocol, screen, session, shell } = require('electron');
const { spawn } = require('node:child_process');
const fs = require('node:fs'), path = require('node:path');
const pkg = require('../package.json');
const DEV = !app.isPackaged, PRICES = (DEV && process.env.EGGZY_PRICES) || pkg.eggzyPrices || '';
const HELPER = fs.readFileSync(path.join(__dirname, 'helper.txt'), 'utf8');
let win = null, last = null, ready = null, helper = null;

protocol.registerSchemesAsPrivileged([{ scheme: 'eggzy', privileges: { standard: true, secure: true } }]);
if (!app.requestSingleInstanceLock()) app.quit();
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.show(); } });

const stateFile = () => path.join(app.getPath('userData'), 'window.json');
const send = (n, ...a) => { if (win && !win.isDestroyed()) win.webContents.send(n, ...a); };

// the normal window before it became the small price window: size, place, and if it filled the screen
let big = null;
const now = () => ({ ...win.getNormalBounds(), max: win.isMaximized() });

function open() {
  let b = {}; try { b = JSON.parse(fs.readFileSync(stateFile(), 'utf8')); } catch {}
  const seen = Number.isFinite(b.x) && screen.getAllDisplays().some((d) => b.x < d.workArea.x + d.workArea.width - 80 && b.x + b.width > d.workArea.x + 80 && b.y >= d.workArea.y - 10 && b.y < d.workArea.y + d.workArea.height - 60);
  win = new BrowserWindow({
    width: b.width || 1280, height: b.height || 860, ...(seen ? { x: b.x, y: b.y } : {}), minWidth: 320, minHeight: 400,
    title: 'Eggzy the Exiled', backgroundColor: '#0a0a0a', autoHideMenuBar: true, show: false, icon: path.join(__dirname, 'icon.png'),
    webPreferences: { preload: path.join(__dirname, 'preload.cjs'), contextIsolation: true, sandbox: true, nodeIntegration: false, backgroundThrottling: false, devTools: DEV },
  });
  win.removeMenu();
  win.once('ready-to-show', () => { if (b.max) win.maximize(); win.show(); });
  win.on('page-title-updated', (e) => e.preventDefault());
  // the small price window is not remembered as the normal size
  win.on('close', () => { const r = big || now(); if (r.max || r.width > 420) try { fs.writeFileSync(stateFile(), JSON.stringify(r)); } catch {} });
  win.on('closed', () => { win = null; });
  const out = (u) => { if (/^https:\/\//i.test(u)) shell.openExternal(u); };
  win.webContents.setWindowOpenHandler(({ url }) => { out(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, u) => { if (!u.startsWith('eggzy://app/')) { e.preventDefault(); out(u); } });
  win.loadURL('eggzy://app/index.html');
}

const FILES = { '/index.html': 'text/html; charset=utf-8' };
const CSP = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; font-src data:; media-src data: blob:; base-uri 'none'; form-action 'none'";

// ---- prices: one small file made by GitHub every hour
async function prices() {
  if (!PRICES) return 'error';
  const c = new AbortController(), t = setTimeout(() => c.abort(), 20000);
  try {
    const r = await net.fetch(PRICES, { cache: 'no-cache', signal: c.signal }); if (!r.ok) return 'error';
    const s = await r.text(); if (s.length > 2e6) return 'error';
    const d = JSON.parse(s); if (typeof d.z !== 'string' || !(new Date(d.at) > 0)) return 'error';
    const isNew = !last || new Date(d.at) > new Date(last.at);
    if (isNew) { last = { at: d.at, z: d.z }; try { fs.writeFileSync(path.join(app.getPath('userData'), 'prices.json'), JSON.stringify(last)); } catch {} send('prices', last); }
    return isNew ? 'new' : 'same';
  } catch { return 'error'; } finally { clearTimeout(t); }
}

// ---- new versions of the program
function updates() {
  if (DEV) return;
  const { autoUpdater } = require('electron-updater');
  autoUpdater.autoDownload = true; autoUpdater.autoInstallOnAppQuit = true;
  autoUpdater.on('update-downloaded', (i) => { ready = i.version; send('update', ready); });
  autoUpdater.on('error', (e) => console.warn('update', e?.message));
  const look = () => autoUpdater.checkForUpdates().catch(() => {});
  look(); setInterval(look, 4 * 36e5);
  ipcMain.handle('restart', (e) => { if (mine(e) && ready) autoUpdater.quitAndInstall(true, true); });
}

// ---- requests from the page
const mine = (e) => win && e.sender === win.webContents && e.senderFrame?.url.startsWith('eggzy://app/');
const on = (n, f) => ipcMain.handle(n, (e, ...a) => { if (!mine(e)) throw new Error('refused'); return f(...a); });
const num = (v, lo, hi) => Math.round(Math.min(hi, Math.max(lo, Number(v) || 0)));
on('hello', () => { if (last) send('prices', last); if (ready) send('update', ready); return app.getVersion(); });
on('prices', prices);
on('keys-off', () => globalShortcut.unregisterAll());
on('keys-on', (k) => { if (!/^(Control|Alt)\+Shift\+([A-Z0-9]|F\d\d?)$/.test(k)) return false; return globalShortcut.register(k, () => send('press')); });
on('win-show', () => { if (win.isMinimized()) win.restore(); win.show(); win.focus(); });
on('win-get', now);
on('win-set', (b) => { const o = {}; for (const k of ['x', 'y', 'width', 'height']) if (Number.isFinite(b?.[k])) o[k] = Math.round(b[k]); if (win.isMaximized()) win.unmaximize(); win.setBounds(o); if (b?.max === true) win.maximize(); big = null; });
on('win-place', (p) => {
  if (!big) big = now();
  if (win.isMaximized()) win.unmaximize();
  const a = screen.getDisplayMatching(win.getBounds()).workArea, m = num(p?.margin, 0, 200), w = num(p?.width, 320, a.width), h = num(p?.height, 400, a.height - 2 * m);
  win.setBounds({ x: /left/.test(p?.anchor) ? a.x + m : a.x + a.width - w - m, y: a.y + m, width: w, height: h });
  const r = win.getBounds(); return { width: r.width, height: r.height };
});
on('win-opt', (top) => { win.setAlwaysOnTop(top === true); return { applied: 'now', reloading: false, options: { alwaysOnTop: top === true } }; });
on('icon', (u) => { if (typeof u !== 'string' || !u.startsWith('data:image/png;base64,') || u.length > 4e5) return { written: false }; const i = nativeImage.createFromDataURL(u); if (!i.isEmpty()) win.setIcon(i); return { written: true }; });
// The helper waits for a press. With the game in front it sends one Ctrl+C, and gives back the text only for an item, a market page or a build code.
on('helper-start', (id) => {
  stop(); if (process.platform !== 'win32') { setTimeout(() => send('helper-end', id), 50); return; }
  const p = spawn('powershell.exe', ['-NoProfile', '-NonInteractive', '-Command', HELPER], { windowsHide: true, stdio: ['pipe', 'pipe', 'ignore'] });
  helper = { id, p }; const end = () => { if (helper?.p === p) helper = null; send('helper-end', id); };
  p.stdout.setEncoding('utf8'); p.stdout.on('data', (t) => send('helper-data', id, t)); p.stdin.on('error', () => {}); p.on('error', end); p.on('close', end);
});
on('helper-ask', (id) => { if (helper?.id === id) helper.p.stdin.write('1\n'); });
on('helper-stop', (id) => { if (helper?.id === id) stop(); });
function stop() { const h = helper; helper = null; try { h?.p.kill(); } catch {} }

app.whenReady().then(() => {
  protocol.handle('eggzy', (q) => {
    const u = new URL(q.url), t = FILES[u.pathname];
    if (u.host !== 'app' || !t) return new Response('', { status: 404 });
    return new Response(fs.readFileSync(path.join(__dirname, u.pathname.slice(1))), { headers: { 'content-type': t, 'content-security-policy': CSP } });
  });
  session.defaultSession.setPermissionRequestHandler((_w, _p, cb) => cb(false));
  try { const d = JSON.parse(fs.readFileSync(path.join(app.getPath('userData'), 'prices.json'), 'utf8')); if (typeof d.z === 'string') last = d; } catch {}
  open(); updates(); prices(); setInterval(prices, 20 * 6e4);
});
app.on('will-quit', () => { globalShortcut.unregisterAll(); stop(); });
app.on('window-all-closed', () => app.quit());
