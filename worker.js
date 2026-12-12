export default {
  async fetch(req, env, ctx) {
    if (req.method !== "POST") return new Response("OK");
    if (!env.WEBHOOK_SECRET || req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.WEBHOOK_SECRET) {
      return new Response("Forbidden", { status: 403 });
    }
    const update = await req.json();
    ctx.waitUntil(handle(update, env));
    return new Response("OK");
  },
};
const HELP = "Perintah 02jadikancerita-3d:\n/status\n/produksi 001 | topik: sudut pasar pagi\n/naskah 001\n/vo 001";
async function handle(update, env) {
  const msg = update.callback_query ? update.callback_query.message : update.message;
  if (!msg) return;
  const chat = String(msg.chat.id);
  const tg = (m, b) => fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/${m}`, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(b)
  }).then((r) => r.json());
  const say = (text) => tg("sendMessage", { chat_id: chat, text });
  const allowed = (env.ALLOWED_CHAT_IDS || "").split(",").map((x) => x.trim());
  if (!allowed.includes(chat)) return say(`Akses ditolak. Chat ID: ${chat}`);
  const text = (msg.text || msg.caption || "").trim();
  const m = text.match(/^\/(status|produksi|naskah|vo)(?:@\w+)?(?:\s+(\d+))?/i);
  if (!m) return say(HELP);
  const cmd = m[1].toLowerCase();
  if (cmd === "status") return say("Worker jadikancerita-3d-bot aktif (menunggu tahap pipeline).");
  const ep = (m[2] || "001").padStart(3, "0");
  const res = await fetch(`https://api.github.com/repos/${env.GITHUB_REPO}/issues`, {
    method: "POST",
    headers: { Authorization: `Bearer ${env.GITHUB_PAT}`, Accept: "application/vnd.github+json", "User-Agent": "jc3d-worker" },
    body: JSON.stringify({ title: `${cmd} ep${ep}`, body: text })
  });
  return res.ok ? say(`Ep. #${ep} (${cmd}) diteruskan ke ${env.GITHUB_REPO}.`) : say(`GitHub error ${res.status}`);
}
