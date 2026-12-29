// Grades one answer. The key stays here on the server; the page can only send a question number and an answer.
const bank = require("../bank.json");
const { gradePrompt } = require("../grade.js");
const MODEL = process.env.MODEL || "openai/gpt-6-luna";

module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(405).json({ error: "POST only" });
  const { topic, question, answer } = req.body || {};
  const t = bank.topics.find(x => x.id === topic), q = t && t.questions[question];
  if (!q || typeof answer !== "string") return res.status(400).json({ error: "Unknown question" });
  if (!process.env.OPENROUTER_API_KEY) return res.status(503).json({ error: "No API key is set on the server" });
  try {
    const r = await fetch("https://openrouter.ai/api/v1/chat/completions", {
      method: "POST",
      headers: { Authorization: `Bearer ${process.env.OPENROUTER_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({ model: MODEL, response_format: { type: "json_object" }, max_tokens: 3000,
        messages: [{ role: "user", content: gradePrompt(bank.rules, t, q, answer) }] }),
      signal: AbortSignal.timeout(50000),
    });
    if (!r.ok) return res.status(502).json({ error: `The AI service refused the request (${r.status})` });
    const text = (await r.json()).choices[0].message.content;
    res.status(200).json(JSON.parse(text.slice(text.indexOf("{"), text.lastIndexOf("}") + 1)));
  } catch (e) {
    console.error(e);
    res.status(502).json({ error: "The examiner did not answer" });
  }
};
