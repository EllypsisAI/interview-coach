// Builds the examiner's prompt. Used by the page, by the server and by the accuracy test.
function gradePrompt(rules, t, q, answer) {
  return `${rules}
Topic: ${t.topic}
Question: ${q.q}
Key ideas:
${q.must.map((m, i) => `${i + 1}. ${m}`).join("\n")}
Model answer: ${q.answer}
Notes on the topic:
${t.points.map(p => "- " + p.text).join("\n")}
Common mistakes:
${t.mistakes.map(m => `- Wrong: ${m.wrong} Right: ${m.right}`).join("\n")}

The student's answer is everything between the two lines of dashes.
-----
${String(answer).slice(0, 2000)}
-----

Reply with only this JSON object, filled in from top to bottom. Speak to the student as "you", in plain short sentences.
{"false_claim": "the untrue thing the answer says, or an empty string",
"missing": [numbers of the key ideas that are missing or too vague],
"verdict": "right" or "partial" or "wrong",
"good": "one sentence on what the answer explained well, naming it, or an empty string",
"fix": "one or two sentences on what was wrong or missing, or an empty string",
"say": "two or three short sentences the student could say aloud as a full answer"}`;
}
if (typeof module !== "undefined") module.exports = { gradePrompt };
