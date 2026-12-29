// Does the examiner grade prepared answers correctly?
// OPENROUTER_API_KEY=... node tests/test_grading.js openai/gpt-6-luna results.jsonl
const fs = require("fs"), path = require("path");
const C = path.join(__dirname, ".."), { gradePrompt } = require(C + "/site/grade.js");
const bank = JSON.parse(fs.readFileSync(C + "/knowledge/bank.json"));
const KEY = process.env.OPENROUTER_API_KEY;
const [model, out] = process.argv.slice(2);
const jobs = fs.readdirSync(__dirname + "/answers").filter(f => f.endsWith(".json")).flatMap(f => {
  const x = JSON.parse(fs.readFileSync(__dirname + "/answers/" + f)), t = bank.topics.find(t => t.id === x.id), q = t.questions.find(q => q.q === x.q);
  return x.answers.map(a => ({ t, q, a }));
});
const done = []; let spent = 0;
async function run(j) {
  let g = null, err = "";
  for (let k = 0; k < 2 && !g; k++) try {
    const r = await fetch("https://openrouter.ai/api/v1/chat/completions", { method: "POST", signal: AbortSignal.timeout(90000),
      headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/json" },
      body: JSON.stringify({ model, max_tokens: 3000, usage: { include: true }, messages: [{ role: "user", content: gradePrompt(bank.rules, j.t, j.q, j.a.text) }] }) });
    const d = await r.json(); if (!d.choices) throw Error(JSON.stringify(d.error || d).slice(0, 200));
    spent += d.usage?.cost || 0; const s = d.choices[0].message.content; g = JSON.parse(s.slice(s.indexOf("{"), s.lastIndexOf("}") + 1));
  } catch (e) { err = e.message }
  done.push({ id: j.t.id, q: j.q.q, kind: j.a.kind, planted: j.a.error || j.a.missing || "", text: j.a.text, g, err });
}
(async () => {
  const it = jobs[Symbol.iterator](); await Promise.all(Array.from({ length: 16 }, async () => { for (const j of it) await run(j) }));
  fs.writeFileSync(out, done.map(d => JSON.stringify(d)).join("\n") + "\n");
  const tab = {}; for (const d of done) { const k = d.g?.verdict || "failed"; (tab[d.kind] ??= {})[k] = (tab[d.kind][k] || 0) + 1 }
  console.log(model, "$" + spent.toFixed(3)); console.table(tab);
  for (const d of done) if (d.g?.verdict !== d.kind) console.log(`- ${d.kind} -> ${d.g?.verdict || d.err} | ${d.id} | ${d.q}\n    planted: ${d.planted}\n    said: ${d.g?.false_claim || ""} / ${d.g?.fix || ""}`);
})();
