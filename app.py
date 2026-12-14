from flask import Flask, jsonify

app = Flask(__name__)

TITLE = "Password Strength Checker"

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
  body { font-family: system-ui, sans-serif; background: #f5f6f8; color: #1d2330; margin: 0; }
  main { max-width: 480px; margin: 64px auto; background: #fff; padding: 32px; border-radius: 12px;
         box-shadow: 0 2px 12px rgba(0,0,0,.08); }
  h1 { font-size: 1.4rem; margin: 0 0 4px; }
  p.sub { color: #5b6475; margin: 0 0 20px; font-size: .95rem; }
  .field { display: flex; gap: 8px; }
  input { flex: 1; font-size: 1rem; padding: 10px 12px; border: 1px solid #c8cdd6; border-radius: 8px; }
  button { padding: 0 12px; border: 1px solid #c8cdd6; background: #fff; border-radius: 8px; cursor: pointer; }
  .bar { height: 10px; background: #e6e8ec; border-radius: 5px; margin: 18px 0 8px; overflow: hidden; }
  .fill { height: 100%; width: 0; transition: width .2s, background .2s; }
  .label { font-weight: 600; }
  ul { padding-left: 20px; color: #3b4252; }
  li { margin: 4px 0; }
  .note { color: #8a93a3; font-size: .8rem; margin-top: 20px; }
</style>
</head>
<body>
<main>
  <h1>__TITLE__</h1>
  <p class="sub">Type a password to see how strong it is.</p>
  <div class="field">
    <input id="pw" type="password" autocomplete="off" placeholder="Enter a password" aria-label="Password">
    <button id="toggle" type="button">Show</button>
  </div>
  <div class="bar"><div id="fill" class="fill"></div></div>
  <div>Strength: <span id="label" class="label">-</span></div>
  <ul id="tips"></ul>
  <p class="note">Checked in your browser. Your password is never sent anywhere.</p>
</main>
<script>
const COMMON = ["password", "123456", "12345678", "qwerty", "letmein", "welcome",
                "admin", "iloveyou", "monkey", "dragon", "abc123", "111111"];
const LEVELS = [
  ["Very weak", "#d64545"], ["Weak", "#e8833a"], ["Fair", "#e5c04a"],
  ["Good", "#7cbf4a"], ["Strong", "#2e9e5b"]
];

function rate(pw) {
  const tips = [];
  let score = 0;
  if (pw.length >= 8) score++; else tips.push("Use at least 8 characters.");
  if (pw.length >= 12) score++; else if (pw.length >= 8) tips.push("12 or more characters is much stronger.");
  const kinds = [/[a-z]/, /[A-Z]/, /[0-9]/, /[^A-Za-z0-9]/].filter(r => r.test(pw)).length;
  if (kinds >= 3) score++;
  if (kinds === 4) score++;
  if (!/[A-Z]/.test(pw)) tips.push("Add an uppercase letter.");
  if (!/[a-z]/.test(pw)) tips.push("Add a lowercase letter.");
  if (!/[0-9]/.test(pw)) tips.push("Add a number.");
  if (!/[^A-Za-z0-9]/.test(pw)) tips.push("Add a symbol such as ! or #.");
  const lower = pw.toLowerCase();
  let penalty = false;
  if (COMMON.some(w => lower.includes(w))) { penalty = true; tips.push("Avoid common passwords and words."); }
  if (/(.)\\1\\1/.test(pw)) { penalty = true; tips.push("Avoid repeating the same character."); }
  if (/(abc|bcd|cde|123|234|345|456|567|678|789|qwe|asd|zxc)/i.test(pw)) {
    penalty = true; tips.push("Avoid sequences like abc or 123.");
  }
  if (penalty) score = Math.max(0, score - 2);
  return { score: Math.min(score, 4), tips };
}

const pw = document.getElementById("pw");
pw.addEventListener("input", () => {
  const fill = document.getElementById("fill");
  const label = document.getElementById("label");
  const list = document.getElementById("tips");
  list.innerHTML = "";
  if (!pw.value) { fill.style.width = "0"; label.textContent = "-"; return; }
  const r = rate(pw.value);
  const [name, color] = LEVELS[r.score];
  fill.style.width = ((r.score + 1) * 20) + "%";
  fill.style.background = color;
  label.textContent = name;
  r.tips.forEach(t => { const li = document.createElement("li"); li.textContent = t; list.appendChild(li); });
});
document.getElementById("toggle").addEventListener("click", e => {
  const show = pw.type === "password";
  pw.type = show ? "text" : "password";
  e.target.textContent = show ? "Hide" : "Show";
});
</script>
</body>
</html>
"""


@app.get("/")
def home():
    return PAGE.replace("__TITLE__", TITLE)


@app.get("/health")
def health():
    return jsonify(status="ok")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
