// Tests extension.js against a small stand-in for the VS Code settings API.
// Run with: npm test
const Module = require("module");
const assert = require("assert");
const fs = require("fs");
const path = require("path");

const extPath = path.resolve(process.argv[2] || "extension.js");
const src = fs.readFileSync(extPath, "utf8");
const THEME_KEYS = JSON.parse(src.match(/const THEME_KEYS = (\{[\s\S]*?\});/)[1]);
const ACCENTS = JSON.parse(src.match(/const ACCENTS = (\{[\s\S]*?\}\s*\});/)[1]);
const DARK = THEME_KEYS.dark;
const LIGHT = THEME_KEYS.light;

// settings store: "section.key" for user settings, "ws:section.key" for workspace settings
const store = { "snappaPastel.accentColor": "purple" };
let writes = 0;
let listener = null;
let command = null;
let quickPick = null;

const vscode = {
  ConfigurationTarget: { Global: 1, Workspace: 2 },
  workspace: {
    getConfiguration(section) {
      return {
        get: (k, d) => store[`${section}.${k}`] ?? d,
        inspect: (k) => ({ globalValue: store[`${section}.${k}`], workspaceValue: store[`ws:${section}.${k}`] }),
        update: async (k, v, target) => {
          writes++;
          store[(target === 2 ? "ws:" : "") + `${section}.${k}`] = v;
          if (listener) await listener({ affectsConfiguration: (s) => s === `${section}.${k}` });
        },
      };
    },
    onDidChangeConfiguration: (fn) => { listener = fn; return { dispose() {} }; },
  },
  commands: { registerCommand: (id, fn) => { command = fn; return { dispose() {} }; } },
  window: { showQuickPick: async (items) => items.find((i) => i.name === quickPick) },
};

const load = Module._load;
Module._load = function (req, ...rest) { return req === "vscode" ? vscode : load.call(this, req, ...rest); };
const ext = require(extPath);

const tick = () => new Promise((r) => setTimeout(r, 10));
const wb = () => store["workbench.colorCustomizations"];
const choose = async (name) => { quickPick = name; await command(); await tick(); };
const ok = (msg) => console.log("ok  " + msg);

(async () => {
  ext.activate({ subscriptions: [] });
  await tick();
  assert.strictEqual(writes, 0);
  ok("default purple writes nothing on startup");

  store["workbench.colorCustomizations"] = {
    "[Dracula]": { "sideBar.background": "#282a36" },
    [DARK]: { "editor.background": "#101010" },
  };
  await choose("teal");
  assert.strictEqual(wb()[DARK]["badge.background"], ACCENTS.dark.teal);
  assert.strictEqual(wb()[LIGHT]["badge.background"], ACCENTS.light.teal);
  assert.strictEqual(wb()[DARK]["editor.background"], "#101010");
  assert.deepStrictEqual(wb()["[Dracula]"], { "sideBar.background": "#282a36" });
  ok("teal applies to dark and light themes; other customizations kept");

  assert.strictEqual(wb()[DARK]["badge.foreground"], "#1a1a1a");
  assert.strictEqual(wb()[LIGHT]["badge.foreground"], "#ffffff");
  ok("badge text is dark on pastel accents and white on deep accents");

  await choose("pink");
  assert.strictEqual(wb()[DARK]["tab.activeBorderTop"], ACCENTS.dark.pink);
  assert.strictEqual(wb()[LIGHT]["focusBorder"], ACCENTS.light.pink + "66");
  ok("pink replaces teal");

  await choose("purple");
  assert.deepStrictEqual(wb()[DARK], { "editor.background": "#101010" });
  assert.strictEqual(wb()[LIGHT], undefined);
  ok("purple removes only the accent keys");

  store["workbench.colorCustomizations"] = undefined;
  await choose("green");
  await choose("purple");
  assert.strictEqual(wb(), undefined);
  ok("switching back to purple leaves settings exactly as before");

  store["workbench.colorCustomizations"] = { [DARK]: { "badge.background": "#ff0000" } };
  ext.activate({ subscriptions: [] });
  await tick();
  assert.strictEqual(wb()[DARK]["badge.background"], "#ff0000");
  ok("a user's own badge color is never removed");

  store["workbench.colorTheme"] = "Snappa Dark Pastel";
  store["ws:workbench.colorTheme"] = "Snappa Dark Pastel";
  store["workbench.preferredDarkColorTheme"] = "Dracula";
  ext.activate({ subscriptions: [] });
  await tick();
  assert.strictEqual(store["workbench.colorTheme"], "Snappa Pastel Tuxedo");
  assert.strictEqual(store["ws:workbench.colorTheme"], "Snappa Pastel Tuxedo");
  assert.strictEqual(store["workbench.preferredDarkColorTheme"], "Dracula");
  ok("1.0.0 theme name moves to Tuxedo; other themes untouched");
})().catch((e) => { console.error("FAIL", e.message); process.exit(1); });
