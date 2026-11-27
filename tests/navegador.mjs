// Teste da página-exemplo num navegador real (Playwright/Chromium), com relógio acelerado.
// Uso: PLAYWRIGHT_DIR=<.../node_modules/playwright> node tests/navegador.mjs [pasta-para-prints]
// Confere: começa e para uma tarefa, a soma por tipo aparece, a lista "dá para a IA fazer" pega a
// tarefa repetida, os dados sobrevivem a recarregar a página e o aviso de pausa dispara.
import { createRequire } from "module";
import { fileURLToPath } from "url";
import path from "path";
const require = createRequire(import.meta.url);
const { chromium } = require(process.env.PLAYWRIGHT_DIR || "playwright");
const aqui = path.dirname(fileURLToPath(import.meta.url));
const pagina = "file://" + path.join(aqui, "..", "exemplos", "onde-foi-meu-tempo.html");
const saida = process.argv[2] || ".";

const nav = await chromium.launch();
const ctx = await nav.newContext({ viewport: { width: 760, height: 900 } });
await ctx.grantPermissions(["notifications"]);
const p = await ctx.newPage();
const erros = [];
p.on("pageerror", (e) => erros.push(String(e)));
await p.addInitScript(() => {
  window.__avisos = [];
  const N = function (t, o) { window.__avisos.push(t + " | " + (o && o.body)); };
  N.permission = "granted"; N.requestPermission = () => Promise.resolve("granted");
  window.Notification = N;
});
await p.clock.install();
await p.goto(pagina);

const falhas = [];
const ok = (c, msg) => { console.log((c ? "ok   " : "FALHA") + " " + msg); if (!c) falhas.push(msg); };

await p.fill("#foco", "10");
await p.fill("#tarefa", "Responder clientes no e-mail");
await p.selectOption("#tipo", "Tarefa repetida");
await p.click("#iniciar");
await p.clock.runFor(11 * 60 * 1000);
const avisos = await p.evaluate(() => window.__avisos);
ok(avisos.length === 1 && avisos[0].startsWith("Hora da pausa"), "aviso de pausa depois de 10 min: " + JSON.stringify(avisos));

await p.fill("#tarefa", "Editar vídeo");
await p.selectOption("#tipo", "Criar");
await p.click("#iniciar");            // começar outra fecha a anterior
await p.clock.runFor(25 * 60 * 1000);
await p.click("#parar");

const tipos = await p.locator("#porTipo .barra b").allTextContents();
ok(tipos.includes("Criar") && tipos.includes("Tarefa repetida"), "soma por tipo: " + tipos.join(", "));
const cand = await p.locator("#candidatos li").allTextContents();
ok(cand.length === 1 && cand[0].includes("Responder clientes"), "lista para a IA: " + cand.join(" / "));
await p.screenshot({ path: path.join(saida, "exemplo-tempo.png"), fullPage: true });

await p.reload();
const depois = await p.locator("#porTipo .barra b").allTextContents();
ok(depois.length === 2, "dados continuam depois de recarregar: " + depois.join(", "));
ok(erros.length === 0, "sem erro de JavaScript " + erros.join(" | "));
await nav.close();
console.log(falhas.length ? `\n${falhas.length} falha(s)` : "\ntudo ok");
process.exit(falhas.length ? 1 : 0);
