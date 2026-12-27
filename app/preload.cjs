// The page talks to the program only through these few functions.
const { contextBridge, ipcRenderer: ipc } = require('electron');
const call = (n, ...a) => ipc.invoke(n, ...a);
let press = null; ipc.on('press', () => press?.());
const on = (n) => (f) => { ipc.on(n, (_e, v) => f(v)); };
const all = { shortcuts: 'granted', overlay: 'granted', 'full-access': 'granted' };
const desktop = {
  install: { state: async () => 'installed' },
  permissions: { state: async (n) => (n ? all[n] || 'unavailable' : all), request: async () => all, manage: async () => {} },
  globalShortcut: {
    unregisterAll: () => call('keys-off'),
    register: (k, f) => { press = f; return call('keys-on', String(k)); },
  },
  window: {
    show: () => call('win-show'), getBounds: () => call('win-get'), setBounds: (b) => call('win-set', b),
    place: (p) => call('win-place', p), setOptions: (o) => call('win-opt', !!o.alwaysOnTop),
  },
  // Always starts the one fixed helper of the program, whatever the page asks.
  childProcess: { spawn: () => {
    const id = Math.random().toString(36).slice(2), l = { data: [], end: [] };
    ipc.on('helper-data', (_e, i, t) => { if (i === id) l.data.forEach((f) => f(t)); });
    ipc.on('helper-end', (_e, i) => { if (i === id) { l.end.forEach((f) => f()); l.end = []; } });
    const started = call('helper-start', id);
    return {
      stdout: { on: (_n, f) => { l.data.push(f); } },
      on: (n, f) => { if (n === 'close') l.end.push(f); },
      stdin: { write: async () => { await started; return call('helper-ask', id); } },
      kill: () => call('helper-stop', id),
    };
  } },
  app: { dock: { setIcon: (u) => call('icon', u) } },
};
contextBridge.exposeInMainWorld('claude', { use: async (n) => (n === 'desktop' ? desktop : null) });
contextBridge.exposeInMainWorld('eggzy', {
  hello: () => call('hello'), refresh: () => call('prices'), restart: () => call('restart'),
  onPrices: on('prices'), onUpdate: on('update'),
});
