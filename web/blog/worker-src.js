// blog.choutes.com: News & Updates of Choutes Project (Worker choutes-blog).
//   Posts: written by the maintainer on /admin (Cloudflare Access: only the maintainer can open it),
//   with pictures (R2 bucket choutes-blog), in English and Malay.
//   Readers: an account is a username and a password, with an optional e-mail address that can be used
//   instead of the username to sign in (no mail is ever sent). A recovery key is shown once when the
//   account is made; it is the only way to set a new password. Signed-in readers can comment, like or
//   dislike posts and comments, and upload their own picture (PNG, JPEG, or WebP, at most 500 KB).
//   A rude comment is not posted and blocks comments for 7 days; doing it again within a year blocks
//   comments for a year. An account not used for 30 days is deleted every day by the cron trigger; its
//   comments stay, shown as "Deleted account". What accounts do is kept for 90 days, for the maintainer on
//   /admin, with the IP address and the country of the account (comments show the country to everyone).
//   Likes without an account: one per post or comment per connection (a keyed hash of the IP address) or
//   per browser. Sign-ups: one account per connection in 3 weeks; deleting an account frees it, but two
//   deletions in 3 weeks block sign-ups from that connection for a week. Comments: replies (also by the
//   maintainer, as Choutes Project), translation by Workers AI, no links except a few, no promotion,
//   gambling, scams, adult content, contact numbers, or nonsense; at most 5 comments in 10 minutes.
//   The design (header, footer, styles) is the one of choutes.com: /blog-shell.html of choutes.com,
//   and /assets/* from choutes.com through this Worker.
// Bindings: DB (D1 choutes-blog), IMG (R2 choutes-blog), PEPPER (secret), TURNSTILE_SECRET (secret),
// TURNSTILE_SITE, ACCESS_AUD, AI (Workers AI, for translations).
import CLIENT_JS from "./client.js.txt";
import ADMIN_JS from "./admin.js.txt";
import BLOG_CSS from "./blog.css.txt";

const SITE = "https://choutes.com";
const HOST = "https://blog.choutes.com";
const TEAM = "red-feather-63c2.cloudflareaccess.com";
const DISCORD = "https://discord.gg/nYdsKv7Fra";
const V = "13";                      // version of the client files and of the edge cache keys
const TERMS_DATE = "4 December 2026";    // the Terms of Use and the Privacy Policy that a new account accepts
const DAY = 86400;
const AVATAR_POSES = ["stand", "wave", "celebrate", "explorer"];
const AVATAR_COLOURS = ["violet", "blue", "teal", "green", "orange", "pink"];
const SECURITY = {
  "strict-transport-security": "max-age=31536000",
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), serial=(), bluetooth=(), hid=(), display-capture=(), interest-cohort=()",
  "x-frame-options": "SAMEORIGIN",
  "cross-origin-opener-policy": "same-origin-allow-popups",
  "x-permitted-cross-domain-policies": "none",
};
// The cookies: "__Host-" keeps them on blog.choutes.com only, over HTTPS; Strict: never sent by other websites.
const SESSION = "__Host-cb_session", ANON = "__Host-cb_anon";

// ---- small helpers -------------------------------------------------------------------------------
const now = () => Math.floor(Date.now() / 1000);
function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
// Chinese (Simplified) of the texts of the pages; a text without one is shown in English.
const ZH = /*ZH*/{};
const ZH_UNESC = (x) => String(x).replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
function t3(en, ms, zh) { return `<span lang="en" data-hz>${en}</span><span lang="ms">${ms}</span><span lang="zh">${zh}</span>`; }
function t(en, ms) {
  const z = ZH[en] || ZH[ZH_UNESC(en)];
  if (z) return `<span lang="en" data-hz>${en}</span><span lang="ms">${ms}</span><span lang="zh">${z}</span>`;
  return `<span lang="en">${en}</span><span lang="ms">${ms}</span>`;
}
function json(body, status, extra) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: {
    "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...SECURITY, ...(extra || {}) } });
}
function fail(status, en, ms, more) { return json({ error: en, error_ms: ms || en, ...(more || {}) }, status); }
async function sha256(text) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function randomBytes(n) { const a = new Uint8Array(n); crypto.getRandomValues(a); return a; }
function b64url(bytes) { return btoa(String.fromCharCode(...bytes)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
const B32 = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";   // no I, O, 0, 1: easy to copy by hand
function newToken() {
  const b = randomBytes(32);
  let s = "";
  for (let i = 0; i < 32; i++) s += B32[b[i] % 32];
  return s.match(/.{4}/g).join("-");
}
function normToken(s) { return String(s || "").toUpperCase().replace(/[^A-Z0-9]/g, "").match(/.{1,4}/g)?.join("-") || ""; }
function dateText(sec) {
  const d = new Date(sec * 1000);
  const en = d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  const ms = d.toLocaleDateString("ms-MY", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  const zh = d.toLocaleDateString("zh-CN", { day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" });
  return t3(esc(en), esc(ms), esc(zh));
}
// When a post was written, the way search engines show it: "2 hours ago", "3 days ago", "2 weeks ago";
// after 30 days the date. The page updates it every minute (data-ts).
function ago(sec) {
  const s = Math.max(0, now() - sec);
  const ZHU = { minit: "分钟", jam: "小时", hari: "天", minggu: "周" };
  const n = (v, one, many, ms) => t3(`${v} ${v === 1 ? one : many} ago`, `${v} ${ms} lalu`, `${v} ${ZHU[ms]}前`);
  let text;
  if (s < 60) text = t("Just now", "Baru sahaja");
  else if (s < 3600) text = n(Math.floor(s / 60), "minute", "minutes", "minit");
  else if (s < DAY) text = n(Math.floor(s / 3600), "hour", "hours", "jam");
  else if (s < 7 * DAY) text = n(Math.floor(s / DAY), "day", "days", "hari");
  else if (s < 30 * DAY) text = n(Math.floor(s / (7 * DAY)), "week", "weeks", "minggu");
  else text = dateText(sec);
  return `<time datetime="${new Date(sec * 1000).toISOString().slice(0, 10)}" data-ts="${sec}">${text}</time>`;
}
// A change (POST) must come from a page of blog.choutes.com itself: never from another website.
function sameOrigin(request) {
  const o = request.headers.get("origin"), site = request.headers.get("sec-fetch-site");
  if (site && site !== "same-origin") return false;
  return o ? o === HOST : !site;
}
// Names and texts: no invisible characters, and no characters that turn the direction of the text around.
function clean(s) { return String(s == null ? "" : s).normalize("NFC").replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u200B-\u200F\u202A-\u202E\u2060-\u2069\uFEFF]/g, ""); }

// ---- rude words ------------------------------------------------------------------------------------
// Whole words (after the letters are normalised), and a few that are rude inside any word.
const RUDE_WORDS = new Set([
  "fuck", "fucks", "fucked", "fucker", "fuckers", "fucking", "fuckin", "fck", "fk", "fuk", "fking", "motherfucker", "wtf", "stfu",
  "shit", "shits", "shitty", "bullshit", "bitch", "bitches", "bastard", "bastards", "asshole", "assholes", "arsehole", "dick", "dickhead",
  "cunt", "cunts", "pussy", "whore", "slut", "retard", "retarded", "nigger", "nigga", "faggot", "fag", "twat", "wanker", "cocksucker",
  "bodoh", "bodo", "bodohnya", "sial", "celaka", "puki", "pukimak", "pantat", "lancau", "kimak", "bangsat", "butoh", "sundal", "keparat",
  "bangang", "bengap", "bahalol", "lahanat", "jubur", "pundek", "haramjadah", "bongok", "pepek", "jalang", "pelacur", "tolol", "goblok",
  "kontol", "memek", "ngentot", "sialan", "brengsek", "kampret", "babi kau", "kau babi", "dasar babi", "haram jadah",
]);
const RUDE_INSIDE = ["fuck", "motherf", "pukimak", "lancau", "ngentot", "kontol", "nigger", "cocksuck", "haramjadah"];
const LEET = { "0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "7": "t", "8": "b", "@": "a", "$": "s", "!": "i", "+": "t" };
function rude(text) {
  const low = String(text || "").toLowerCase().normalize("NFKD").replace(/[\u0300-\u036f]/g, "");
  const leet = low.replace(/[01345789@$+]|!(?=[a-z])/g, (c) => LEET[c]);
  // Letters spread out (f.u.c.k, f u c k) are joined; long repeats are shortened (fuuuuck).
  const joined = leet.replace(/\b([a-z])[^a-z\s]*\s*[^a-z\s]*(?=[a-z]\b)/g, "$1").replace(/([a-z])\1{2,}/g, "$1$1");
  const words = joined.split(/[^a-z]+/).filter(Boolean);
  const once = words.map((w) => w.replace(/([a-z])\1+/g, "$1"));
  for (const list of [words, once]) {
    for (let i = 0; i < list.length; i++) {
      const w = list[i];
      if (RUDE_WORDS.has(w) || RUDE_INSIDE.some((r) => w.includes(r))) return true;
      if (i + 1 < list.length && RUDE_WORDS.has(w + " " + list[i + 1])) return true;
    }
  }
  return false;
}

// ---- spam, promotion, gambling, and nonsense -------------------------------------------------------
// Texts are normalised first: NFKC turns "fancy" letters (𝐒𝐋𝐎𝐓, ｓｌｏｔ) into plain ones, accents go, leet digits
// become letters, and letters spread out with spaces or dots (s l o t, s.l.o.t) are joined.
function flat(text) {
  const low = String(text || "").normalize("NFKC").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "");
  return low.replace(/\b([a-z])[\s.\-_*]+(?=[a-z]\b)/g, "$1");
}
// Words that are always promotion of gambling, betting, scams, adult content, drugs, or other haram things.
const BANNED = [
  // gambling and betting (English, Malay, Indonesian)
  "judi", "judol", "berjudi", "perjudian", "situs gacor", "gacor hari ini", "link gacor", "maxwin", "max win", "slot online", "slot gacor", "situs slot", "judi slot", "agen slot", "bandar slot",
  "slot88", "slot 88", "slot777", "scatter hitam", "mahjong ways", "gates of olympus", "sweet bonanza", "pragmatic play", "rtp live", "rtp slot", "bocoran rtp",
  "togel", "toto 4d", "toto4d", "4d result", "keputusan 4d", "nombor ekor", "magnum 4d", "damacai", "sportstoto", "sbobet", "taruhan", "bandar bola", "agen bola",
  "judi bola", "parlay", "casino", "kasino", "online casino", "live casino", "baccarat", "roulette", "poker online", "sabung ayam", "bet365", "1xbet", "online betting", "betting site", "sports betting",
  "freebet", "free bet", "free credit", "kredit percuma", "mega888", "918kiss", "pussy888", "xe88", "joker123", "live22", "evo888", "rollex11", "ace333",
  "deposit pulsa", "depo 10k", "wd lancar", "withdraw lancar", "jackpot", "link alternatif", "daftar sekarang", "gampang menang", "pasti menang", "anti rungkad",
  // money scams and selling
  "pinjaman peribadi", "pinjaman segera", "pinjol", "ah long", "along loan", "loan approve", "fast loan", "forex signal", "crypto signal", "investment plan",
  "double your money", "gandakan wang", "skim cepat kaya", "binary option", "airdrop claim", "claim your reward", "work from home and earn", "earn money fast",
  "jana pendapatan", "buy followers", "beli followers", "jual akaun", "jual followers", "promo code", "kod promo", "use my code", "referral code", "kod rujukan",
  // adult content, drugs, alcohol and other haram things
  "onlyfans", "porn", "porno", "xxx", "bokep", "lucah", "video lucah", "sex video", "escort", "pelacur", "open bo", "sugar daddy", "sugar baby", "hookup",
  "ganja", "dadah", "syabu", "sabu sabu", "methamphetamine", "cocaine", "heroin", "pil khayal", "weed for sale", "jual arak", "beli arak", "jual vape",
  // Chinese
  "赌博", "博彩", "赌场", "娱乐城", "彩票", "百家乐", "老虎机", "下注", "色情", "约炮", "裸聊", "援交", "贷款", "代购", "刷单", "加微信", "加我微信", "威信", "微信号", "加群",
];
const BANNED_FLAT = BANNED.map((w) => flat(w));
// The same, written without spaces or with letters spread out (s l o t g a c o r, slot-gacor).
const COMPACT = ["slotgacor", "situsslot", "judislot", "judionline", "judibola", "agenslot", "mega888", "918kiss", "pussy888", "joker123", "linkalternatif",
  "rtpslot", "rtplive", "slot88", "slot777", "togel", "sbobet", "freecredit", "kreditpercuma", "onlyfans", "situsjudi", "bandarjudi", "scatterhitam", "gatesofolympus"];
const LINK = /(https?:\/\/|www\.|\b[a-z0-9-]{2,}\.(com|net|org|xyz|io|me|ly|gg|co|my|id|top|vip|bet|win|club|site|online|shop|store|link|app|tk|ru|cn|info|biz|live|pro|asia|cc|ws|to|in)\b|t\.me\/|wa\.me\/|bit\.ly|tinyurl|linktr\.ee|s\.id\/)/i;
const ALLOWED_LINK = /^(https?:\/\/)?([a-z0-9-]+\.)*(choutes\.com|github\.com\/choutes-project|discord\.gg\/nydskv7fra|archlinux\.org|kde\.org|flathub\.org)(\/\S*)?$/i;
const CONTACT = /(whats\s*app|telegram|wechat|line\s*id|\bwa\s*:|\bdm\s+me\b|pm\s+me|contact\s+me|hubungi\s+(saya|kami)|call\s+me|wasap)/i;
const PHONE = /(\+\d[\d\s-]{8,}\d|\b0\d{1,2}[\s-]?\d{3,4}[\s-]?\d{4}\b)/;

// A reason why a text cannot be posted, or null. [English, Malay]
function moderate(text) {
  const f = flat(text);
  const words = f.split(/[^\p{L}\p{N}]+/u).filter(Boolean);
  // promotion, gambling, scams, adult content, drugs
  for (const w of BANNED_FLAT) {
    if (/^[\x00-\x7f]+$/.test(w) ? new RegExp(`(^|[^a-z0-9])${w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}([^a-z0-9]|$)`).test(f) : f.includes(w))
      return ["Promotion, gambling, betting, scams, adult content, and other forbidden content are not allowed.", "Promosi, perjudian, pertaruhan, penipuan, kandungan lucah dan kandungan terlarang lain tidak dibenarkan.", "promo"];
  }
  const compact = f.replace(/[^a-z0-9]/g, "");
  if (COMPACT.some((w) => compact.includes(w)))
    return ["Promotion, gambling, betting, scams, adult content, and other forbidden content are not allowed.", "Promosi, perjudian, pertaruhan, penipuan, kandungan lucah dan kandungan terlarang lain tidak dibenarkan.", "promo"];
  // links: only to Choutes Project, GitHub of Choutes Project, Arch Linux, KDE, and Flathub
  const links = String(text).match(/\S*(https?:\/\/|www\.)\S+|\S+\.[a-z]{2,6}\/\S*|\S+\.(com|net|org|xyz|io|me|ly|gg|co|my|id|top|vip|bet|win|club|site|online|shop|store|link|app|tk|ru|cn|info|biz|live|pro|asia|cc|ws|to|in)\b\S*/gi) || [];
  if (links.some((l) => !ALLOWED_LINK.test(l.replace(/[).,!?]+$/, "")))) return ["Links are not allowed in comments, except to Choutes Project, GitHub, Arch Linux, KDE, and Flathub.", "Pautan tidak dibenarkan dalam ulasan, kecuali ke Choutes Project, GitHub, Arch Linux, KDE dan Flathub.", "link"];
  if (CONTACT.test(f) || PHONE.test(String(text)))
    return ["Phone numbers and requests to contact someone outside the news are not allowed.", "Nombor telefon dan ajakan untuk dihubungi di luar laman berita tidak dibenarkan.", "contact"];
  // nonsense: long repeats, keyboard mashing, the same word again and again, only symbols
  const letters = (String(text).match(/\p{L}/gu) || []).length;
  if (letters < 2) return ["Write a comment with words, not only symbols or numbers.", "Tulis ulasan dengan perkataan, bukan simbol atau nombor sahaja.", "nonsense"];
  if (/(.)\1{7,}/u.test(String(text).replace(/\s/g, ""))) return ["This comment looks like nonsense (one character repeated many times).", "Ulasan ini kelihatan mengarut (satu aksara diulang berkali-kali).", "nonsense"];
  const latin = words.filter((w) => /^[a-z]+$/.test(w));
  const mash = latin.filter((w) => w.length >= 6 && (!/[aeiouy]/.test(w) || /[bcdfghjklmnpqrstvwxz]{6,}/.test(w)));
  if (latin.length && mash.length / latin.length > 0.34) return ["This comment looks like nonsense. Write words that other readers can understand.", "Ulasan ini kelihatan mengarut. Tulis perkataan yang boleh difahami pembaca lain.", "nonsense"];
  for (let i = 0; i + 3 < words.length; i++) if (words[i] === words[i + 1] && words[i] === words[i + 2] && words[i] === words[i + 3])
    return ["This comment repeats the same word again and again.", "Ulasan ini mengulang perkataan yang sama berkali-kali.", "nonsense"];
  const upper = (String(text).match(/[A-Z]/g) || []).length;
  if (letters > 30 && upper / letters > 0.8) return ["Please do not write the whole comment in capital letters.", "Tolong jangan tulis seluruh ulasan dengan huruf besar.", "nonsense"];
  return null;
}
// The language of a text, for the translation: zh (Chinese characters), ms (Malay words), else en.
const MS_WORDS = new Set(["yang", "dan", "tak", "tidak", "saya", "aku", "ini", "itu", "untuk", "dengan", "boleh", "sudah", "dah", "nak", "mahu", "akan", "ada", "kenapa",
  "macam", "mana", "bila", "juga", "lagi", "sangat", "terima", "kasih", "bagus", "cantik", "kami", "kita", "awak", "anda", "dia", "pun", "jadi", "kalau", "tapi", "tetapi",
  "sebab", "kerana", "pada", "dalam", "dari", "daripada", "ke", "di", "ni", "tu", "lah", "kan", "betul", "baru", "baharu", "lama", "semua", "apa", "siapa", "selepas"]);
function langOf(text) {
  const s = String(text || "");
  if ((s.match(/[㐀-鿿]/g) || []).length >= 2) return "zh";
  const w = s.toLowerCase().split(/[^a-z]+/).filter(Boolean);
  const m = w.filter((x) => MS_WORDS.has(x)).length;
  return w.length && m / w.length >= 0.2 ? "ms" : "en";
}

// ---- Markdown (posts written on /admin) ------------------------------------------------------------
function inline(s) {
  // s is already escaped
  s = s.replace(/`([^`]+)`/g, "<code>$1</code>");
  s = s.replace(/!\[([^\]]*)\]\(((?:https:\/\/|\/)[^\s)]+)\)/g, (m, alt, url) => `<img src="${url}" alt="${alt}" loading="lazy">`);
  s = s.replace(/\[([^\]]+)\]\(((?:https?:\/\/|\/|mailto:|#)[^\s)]+)\)/g, (m, txt, url) => {
    const ext = /^https?:\/\//.test(url) && !url.startsWith(HOST) ? ' target="_blank" rel="noopener"' : "";
    return `<a href="${url}"${ext}>${txt}</a>`;
  });
  s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/(^|[^*])\*([^*\s][^*]*)\*/g, "$1<em>$2</em>");
  return s;
}
function markdown(src) {
  const lines = esc(String(src || "").replace(/\r\n?/g, "\n")).split("\n");
  const out = [];
  let i = 0;
  while (i < lines.length) {
    const l = lines[i];
    if (/^```/.test(l)) {
      const code = [];
      i++;
      while (i < lines.length && !/^```/.test(lines[i])) code.push(lines[i++]);
      i++;
      out.push(`<pre><code>${code.join("\n")}</code></pre>`);
      continue;
    }
    let m = l.match(/^(#{1,3})\s+(.*)$/);
    if (m) { const n = m[1].length + 1; out.push(`<h${n}>${inline(m[2])}</h${n}>`); i++; continue; }
    if (/^\s*[-*]\s+/.test(l)) {
      const items = [];
      while (i < lines.length && /^\s*[-*]\s+/.test(lines[i])) items.push(`<li>${inline(lines[i++].replace(/^\s*[-*]\s+/, ""))}</li>`);
      out.push(`<ul>${items.join("")}</ul>`);
      continue;
    }
    if (/^\s*\d+[.)]\s+/.test(l)) {
      const items = [];
      while (i < lines.length && /^\s*\d+[.)]\s+/.test(lines[i])) items.push(`<li>${inline(lines[i++].replace(/^\s*\d+[.)]\s+/, ""))}</li>`);
      out.push(`<ol>${items.join("")}</ol>`);
      continue;
    }
    if (/^&gt;\s?/.test(l)) {
      const q = [];
      while (i < lines.length && /^&gt;\s?/.test(lines[i])) q.push(inline(lines[i++].replace(/^&gt;\s?/, "")));
      out.push(`<blockquote><p>${q.join("<br>")}</p></blockquote>`);
      continue;
    }
    if (/^---+\s*$/.test(l)) { out.push("<hr>"); i++; continue; }
    if (!l.trim()) { i++; continue; }
    const para = [];
    while (i < lines.length && lines[i].trim() && !/^(#{1,3}\s|```|\s*[-*]\s+|\s*\d+[.)]\s+|&gt;|---+\s*$)/.test(lines[i])) para.push(inline(lines[i++]));
    const only = para.length === 1 && /^<img [^>]+>$/.test(para[0]);
    out.push(only ? `<figure>${para[0]}</figure>` : `<p>${para.join("<br>")}</p>`);
  }
  return out.join("\n");
}
function bodyHTML(post) {
  const one = (text) => (post.format === "html" ? String(text || "") : markdown(text));
  if (post.body_ms && post.body_ms.trim()) return `<div lang="en">${one(post.body_en)}</div><div lang="ms">${one(post.body_ms)}</div>`;
  return one(post.body_en);
}
function both(en, ms) { return ms && ms.trim() && ms.trim() !== en.trim() ? t(esc(en), esc(ms)) : esc(en); }

// ---- the page frame --------------------------------------------------------------------------------
const FALLBACK_SHELL = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@ — Choutes Project</title><meta name="description" content="@@DESC@@"><link rel="canonical" href="https://blog.choutes.com/@@PATH@@">
<link rel="stylesheet" href="/assets/css/site.css"><link rel="icon" href="/assets/img/icon.svg" type="image/svg+xml"></head>
<body><header class="site-header"><div class="wrap bar"><a class="brand" href="https://choutes.com/"><img class="logo-dark" src="/assets/img/logo-white.png" width="129" height="44" alt="Choutes Project"><img class="logo-light" src="/assets/img/logo-dark.png" width="129" height="44" alt="Choutes Project"></a></div></header>
<main id="main">@@BODY@@</main><script src="/assets/js/site.js" defer></script></body></html>`;

async function shell(ctx) {
  const key = new Request(`${HOST}/_cache/${V}/shell`);
  const hit = await caches.default.match(key);
  if (hit) return hit.text();
  let text = FALLBACK_SHELL;
  try {
    const r = await fetch(`${SITE}/blog-shell.html`, { cf: { cacheTtl: 300 } });
    if (r.ok) {
      const s = await r.text();
      if (s.includes("@@BODY@@")) text = s;
    }
  } catch (e) { /* the fallback frame */ }
  ctx.waitUntil(caches.default.put(key, new Response(text, { headers: { "cache-control": "public, max-age=300" } })));
  return text;
}

// Content Security Policy: only this site, the pictures of choutes.com, and Turnstile; inline scripts of
// the frame are allowed by their hash.
async function csp(html) {
  const hashes = [];
  const re = /<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g;
  let m;
  while ((m = re.exec(html))) {
    const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(m[1]));
    hashes.push(`'sha256-${btoa(String.fromCharCode(...new Uint8Array(d)))}'`);
  }
  return [`default-src 'self'`, `script-src 'self' https://choutes.com https://challenges.cloudflare.com ${hashes.join(" ")}`, `style-src 'self' 'unsafe-inline'`,
    `img-src 'self' data: https://choutes.com`, `font-src 'self'`, `connect-src 'self'`, `frame-src https://challenges.cloudflare.com`,
    `form-action 'self'`, `base-uri 'self'`, `object-src 'none'`, `frame-ancestors 'self'`, `worker-src 'none'`, `manifest-src 'self'`, `upgrade-insecure-requests`].join("; ");
}

async function page(ctx, { title, titleMs, desc, path, body, status, noindex, image }) {
  let s = await shell(ctx);
  const ttl = esc(title), ttlMs = esc(titleMs || title);
  s = s.split("@@TITLE_MS@@").join(ttlMs).split("@@TITLE@@").join(ttl).split("@@DESC@@").join(esc(desc || ""))
       .split("@@PATH@@").join(esc(path || ""));
  if (image) s = s.replace(/https:\/\/choutes\.com\/assets\/img\/og-image\.jpg/g, image.startsWith("/") ? HOST + image : image);
  if (noindex && !s.includes('name="robots"')) s = s.replace("</head>", '<meta name="robots" content="noindex">\n</head>');
  s = s.replace("</head>", `<link rel="stylesheet" href="/static/blog.css?v=${V}">\n<link rel="alternate" type="application/rss+xml" title="Choutes Project News &amp; Updates" href="/feed.xml">\n</head>`);
  // The loading screen comes from choutes.com itself, so its pictures are the ones the browser has already.
  s = s.replace('src="/assets/js/splash.js', 'src="https://choutes.com/assets/js/splash.js');
  // The account button in the header (filled in by blog.js: a picture and a menu when signed in).
  s = s.replace('<button class="icon-btn menu-toggle"', `<div class="bl-acct" data-bl-acct><a class="icon-btn bl-acct-guest" href="/account" aria-label="Sign in" title="Sign in">${ICON_USER}</a></div><button class="icon-btn menu-toggle"`);
  s = s.replace("@@BODY@@", body);
  return new Response(s, { status: status || 200, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-cache",
    "content-security-policy": await csp(s), ...SECURITY } });
}

function head(eyebrowEn, eyebrowMs, h1, lead) {
  return `<section class="page-head bl-head"><div class="wrap"><span class="eyebrow">${t(eyebrowEn, eyebrowMs)}</span><h1>${h1}</h1>${lead ? `<p class="lead">${lead}</p>` : ""}</div></section>`;
}

function today() {
  const d = new Date();
  const o = { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "Asia/Kuala_Lumpur" };
  return t3(esc(d.toLocaleDateString("en-GB", o)), esc(d.toLocaleDateString("ms-MY", o)), esc(d.toLocaleDateString("zh-CN", o)));
}
function masthead(q, small) {
  return `<section class="bl-mast${small ? " small" : ""}"><div class="wrap">
    <div class="bl-mast-top"><span>${today()}</span><span class="bl-mast-links"><a href="/feed.xml">RSS</a></span></div>
    <a class="bl-mast-title" href="/"><span>Choutes Project</span> <b>${t("News", "Berita")}</b></a>
    <div class="bl-mast-bar"><span class="bl-mast-sub">${t("New versions, updates, and what is coming", "Versi baharu, kemas kini, dan apa yang akan datang")}</span>
    <form class="bl-search" action="/" role="search"><input type="search" name="q" value="${esc(q || "")}" placeholder="Search the news" data-placeholder-en="Search the news" data-placeholder-ms="Cari berita" aria-label="Search the news"><button class="btn btn-light btn-small" type="submit">${t("Search", "Cari")}</button></form></div>
  </div></section>`;
}

const SIDE = `<aside class="bl-side">
  <div class="bl-box"><h2>${t("Report a problem", "Laporkan masalah")}</h2>
    <p>${t("The fastest way is the #bug-reports channel on Discord. GitHub issues work too.", "Cara paling pantas ialah saluran #bug-reports di Discord. Isu GitHub juga boleh digunakan.")}</p>
    <div class="bl-links"><a class="btn btn-light btn-small" href="${DISCORD}" target="_blank" rel="noopener">Discord</a>
    <a class="btn btn-glass btn-small" href="https://github.com/Choutes-Project/Choutes-Project/issues/new?template=bug_report.yml" target="_blank" rel="noopener">GitHub</a></div></div>
  <div class="bl-box bl-box-review"><h2>${t("Rate Choutes Project", "Nilai Choutes Project")}</h2>
    <div class="bl-stars" aria-hidden="true">${'<svg viewBox="0 0 24 24"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg>'.repeat(5)}</div>
    <p>${t("Tried it? A review on SourceForge takes a minute and helps other people find Choutes Project.", "Sudah mencuba? Ulasan di SourceForge hanya seminit dan membantu orang lain menemui Choutes Project.")}</p>
    <a class="btn btn-light btn-small" href="https://sourceforge.net/projects/choutes-project/reviews/" target="_blank" rel="noopener">${t("Write a review", "Tulis ulasan")}</a></div>
  <div class="bl-box"><h2>${t("Your account", "Akaun anda")}</h2>
    <p>${t("Sign in to comment and to have your own profile. Liking and disliking works without an account. A username and a password are enough; an e-mail address is optional.", "Log masuk untuk mengulas dan mempunyai profil sendiri. Suka dan tidak suka boleh tanpa akaun. Nama pengguna dan kata laluan sudah cukup; alamat e-mel adalah pilihan.")}</p>
    <a class="btn btn-glass btn-small" href="/account" data-bl-account>${t("Sign in or create an account", "Log masuk atau buat akaun")}</a></div>
  <div class="bl-box"><h2>${t("Download", "Muat turun")}</h2>
    <p>${t("The newest version of Choutes Project.", "Versi terbaharu Choutes Project.")}</p>
    <a class="btn btn-glass btn-small" href="${SITE}/download.html">${t("Download Choutes Project", "Muat turun Choutes Project")}</a></div>
</aside>`;

// Likes and dislikes: of accounts (reactions) and of readers without an account (anon_reactions).
const RX = (kind, id, v) => `((SELECT COUNT(*) FROM reactions WHERE kind='${kind}' AND target_id=${id} AND value=${v}) + (SELECT COUNT(*) FROM anon_reactions WHERE kind='${kind}' AND target_id=${id} AND value=${v}))`;
const COUNTS = `${RX("post", "p.id", 1)} AS likes,
  ${RX("post", "p.id", -1)} AS dislikes,
  (SELECT COUNT(*) FROM comments c WHERE c.post_id=p.id AND c.deleted=0) AS comments`;
// A post without a picture gets a cover of its own: the Choutes Project mark, and the version in its title.
function cover(p, cls) {
  if (p.cover) return `<a class="${cls}" href="/p/${esc(p.slug)}" tabindex="-1" aria-hidden="true"><img src="${esc(p.cover)}" alt="" loading="lazy"></a>`;
  const ver = (String(p.title_en || "").match(/\d{4}\.\d{2}\.\d{2}/) || String(p.slug || "").match(/\d{4}\.\d{2}\.\d{2}/) || [""])[0];
  return `<a class="${cls} bl-ph bl-ph-${(p.id || 0) % 4}" href="/p/${esc(p.slug)}" tabindex="-1" aria-hidden="true"><span class="bl-ph-in"><img src="/assets/img/icon.svg" alt="" width="44" height="44">
    <span><b>Choutes Project</b>${ver ? `<em>${esc(ver)}</em>` : `<em>${t("News", "Berita")}</em>`}</span></span></a>`;
}
const I_UP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7"/></svg>';
const I_CHAT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg>';
function stats(p) {
  return `<span class="bl-stats"><span title="Likes">${I_UP}${p.likes || 0}</span><span title="Comments">${I_CHAT}${p.comments || 0}</span></span>`;
}
function lead(p) {
  return `<article class="bl-lead">${cover(p, "bl-lead-img")}<div class="bl-lead-text"><span class="bl-kicker">${t("Latest", "Terkini")} · ${ago(p.created_at)}</span>
    <h2><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h2>${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}
    <div class="bl-meta"><a class="bl-more" href="/p/${esc(p.slug)}">${t("Read the story", "Baca berita")} →</a>${stats(p)}</div></div></article>`;
}
function tile(p) {
  return `<article class="bl-tile">${cover(p, "bl-tile-img")}<span class="bl-kicker">${ago(p.created_at)}</span>
    <h3><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h3>${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}${stats(p)}</article>`;
}
function row(p) {
  return `<article class="bl-row"><span class="bl-kicker">${ago(p.created_at)}</span><div><h3><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h3>
    ${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}</div>${cover(p, "bl-row-img")}</article>`;
}

async function listPage(request, env, ctx) {
  const url = new URL(request.url);
  const n = Math.max(1, parseInt(url.searchParams.get("page") || "1", 10) || 1);
  const q = (url.searchParams.get("q") || "").trim().slice(0, 60);
  const front = n === 1 && !q;
  const per = front ? 24 : 20;
  const offset = front ? 0 : 24 + (n - 2) * 20;
  const where = q ? "AND (title_en LIKE ?1 OR title_ms LIKE ?1 OR summary_en LIKE ?1 OR summary_ms LIKE ?1 OR body_en LIKE ?1 OR body_ms LIKE ?1)" : "";
  const rows = (await env.DB.prepare(`SELECT p.*, ${COUNTS} FROM posts p WHERE published=1 ${where} ORDER BY created_at DESC LIMIT ${per + 1} OFFSET ${q ? (n - 1) * 20 : Math.max(0, offset)}`)
    .bind(...(q ? [`%${q}%`] : [])).all()).results;
  const more = rows.length > per;
  const list = rows.slice(0, per);
  let main;
  if (!list.length) {
    main = `<p class="bl-empty">${q ? t("No post matches your search.", "Tiada hantaran sepadan dengan carian anda.") : t("No posts yet.", "Belum ada hantaran.")}</p>`;
  } else if (front) {
    const top = list.slice(1, 4), rest = list.slice(4);
    main = lead(list[0]) +
      (top.length ? `<h2 class="bl-section-title">${t("Top stories", "Berita utama")}</h2><div class="bl-tiles">${top.map(tile).join("")}</div>` : "") +
      (rest.length ? `<div class="bl-columns"><div><h2 class="bl-section-title">${t("More news", "Berita lain")}</h2><div class="bl-rows">${rest.map(row).join("")}</div></div>${SIDE}</div>` : `<div class="bl-columns"><div></div>${SIDE}</div>`);
  } else {
    main = `<div class="bl-columns"><div>${q ? `<h2 class="bl-section-title">${t("Search", "Carian")}: “${esc(q)}”</h2>` : `<h2 class="bl-section-title">${t("Older news", "Berita lama")}</h2>`}<div class="bl-rows">${list.map(row).join("")}</div></div>${SIDE}</div>`;
  }
  const qs = (k) => `?${q ? "q=" + encodeURIComponent(q) + "&" : ""}page=${k}`;
  const pager = (n > 1 || more) ? `<nav class="bl-pager">${n > 1 ? `<a class="btn btn-glass btn-small" href="${n === 2 && !q ? "/" : qs(n - 1)}">← ${t("Newer", "Lebih baharu")}</a>` : "<span></span>"}${more ? `<a class="btn btn-glass btn-small" href="${qs(n + 1)}">${t("Older", "Lebih lama")} →</a>` : ""}</nav>` : "";
  const body = masthead(q, false) + `<section class="section bl-section"><div class="wrap">${main}${pager}</div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: "News & Updates", titleMs: "Berita & Kemas Kini", desc: "News and updates of Choutes Project: new versions, the updates for installed computers, and what is coming.", path: n > 1 || q ? qs(n) : "", body });
}

function readingTime(html) {
  const words = String(html || "").replace(/<span lang="ms">[\s\S]*?<\/span>|<div lang="ms">[\s\S]*?<\/div>/g, "").replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
  const m = Math.max(1, Math.round(words / 200));
  return t3(`${m} min read`, `${m} min bacaan`, `阅读约 ${m} 分钟`);
}

async function postPage(env, ctx, slug) {
  const p = await env.DB.prepare("SELECT * FROM posts WHERE slug=?1 AND published=1").bind(slug).first();
  if (!p) return notFound(ctx);
  const html = bodyHTML(p);
  const hero = p.cover && !html.includes(p.cover.replace(/\.webp$/, "")) ? `<figure class="bl-hero"><img src="${esc(p.cover)}" alt=""></figure>` : "";
  const others = (await env.DB.prepare(`SELECT p.*, ${COUNTS} FROM posts p WHERE published=1 AND id<>?1 ORDER BY created_at DESC LIMIT 3`).bind(p.id).all()).results;
  const newer = await env.DB.prepare("SELECT slug, title_en, title_ms FROM posts WHERE published=1 AND created_at>?1 ORDER BY created_at ASC LIMIT 1").bind(p.created_at).first();
  const older = await env.DB.prepare("SELECT slug, title_en, title_ms FROM posts WHERE published=1 AND created_at<?1 ORDER BY created_at DESC LIMIT 1").bind(p.created_at).first();
  const nav = (newer || older) ? `<nav class="bl-prevnext">${older ? `<a href="/p/${esc(older.slug)}"><small>← ${t("Older", "Lebih lama")}</small>${both(older.title_en, older.title_ms)}</a>` : "<span></span>"}${newer ? `<a class="next" href="/p/${esc(newer.slug)}"><small>${t("Newer", "Lebih baharu")} →</small>${both(newer.title_en, newer.title_ms)}</a>` : ""}</nav>` : "";
  const body = masthead("", true) + `<section class="section bl-section bl-post-section"><div class="wrap"><div class="bl-columns"><div class="bl-main">
    <article class="bl-post" data-post="${p.id}">
      <div class="bl-post-head"><span class="bl-kicker">${ago(p.created_at)} · ${readingTime(html)}${p.updated_at > p.created_at + DAY ? ` · ${t("updated", "dikemas kini")} ${ago(p.updated_at)}` : ""}</span>
      <h1>${both(p.title_en, p.title_ms)}</h1>${p.summary_en ? `<p class="bl-standfirst">${both(p.summary_en, p.summary_ms)}</p>` : ""}
      <div class="bl-byline"><img src="/assets/img/icon.svg" alt="" width="28" height="28"><span>Choutes Project</span><button type="button" class="bl-share" data-url="${HOST}/p/${esc(p.slug)}">${t("Copy link", "Salin pautan")}</button></div></div>
      ${hero}
      <div class="bl-body">${html}</div>
      <div class="bl-react" data-kind="post" data-id="${p.id}"></div>
    </article>
    ${nav}
    <section class="bl-comments" id="comments" data-post="${p.id}" data-slug="${esc(p.slug)}">
      <h2>${t("Comments", "Ulasan")}</h2><div class="bl-comment-form"></div><div class="bl-comment-list"><p class="bl-muted">${t("Loading the comments…", "Memuatkan ulasan…")}</p></div>
    </section></div>${SIDE}</div>
    ${others.length ? `<h2 class="bl-section-title">${t("More news", "Berita lain")}</h2><div class="bl-tiles">${others.map(tile).join("")}</div>` : ""}
    </div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: p.title_en, titleMs: p.title_ms || p.title_en, desc: p.summary_en || p.title_en, path: `p/${p.slug}`, body, image: p.cover });
}

const ICON_USER = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 21a8 8 0 0116 0" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
const ICON = {
  chat: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg>',
  thumb: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7"/></svg>',
  user: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0116 0"/></svg>',
  mail: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18v12H3zM3 7l9 6 9-6"/><path d="M4 4l16 16"/></svg>',
  key: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/></svg>',
  clock: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
  heart: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7-4.5-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.5-7 10-7 10z"/></svg>',
  bug: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="7" y="7" width="10" height="13" rx="5"/><path d="M12 7V4M7 12H3M21 12h-4M7 17l-3 2M17 17l3 2M7 9L4 7M17 9l3-2"/></svg>',
  shield: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/></svg>',
  rss: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19h.01M5 11a8 8 0 018 8M5 4a15 15 0 0115 15"/></svg>',
};
const item = (icon, en, ms, den, dms) => `<li><span class="bl-ico">${ICON[icon]}</span><div><strong>${t(en, ms)}</strong><span>${t(den, dms)}</span></div></li>`;

async function accountPage(ctx, turnstileSite) {
  const body = masthead("", true) + `<section class="section bl-section bl-auth-section"><div class="wrap"><div class="bl-auth" id="bl-auth">
    <div id="bl-account" data-turnstile="${esc(turnstileSite || "")}"><div class="bl-card bl-loading"><span class="bl-spinner" aria-hidden="true"></span>${t("Loading…", "Memuatkan…")}</div></div>
    <aside class="bl-auth-side">
      <h2>${t("Your account for the news", "Akaun anda untuk berita")}</h2>
      <p class="bl-muted">${t("Reading needs no account. With one you can join in:", "Membaca tidak memerlukan akaun. Dengan akaun anda boleh turut serta:")}</p>
      <ul class="bl-feats">
        ${item("chat", "Comment on the posts", "Ulas hantaran", "Ask about an update, or tell what you see on your computer.", "Tanya tentang kemas kini, atau ceritakan apa yang anda lihat pada komputer anda.")}
        ${item("thumb", "Like or dislike", "Suka atau tidak suka", "Posts and comments, so the useful ones stand out.", "Hantaran dan ulasan, supaya yang berguna menonjol.")}
        ${item("user", "Your own name and picture", "Nama dan gambar anda sendiri", "Your own picture (at most 500 KB), or a colour that is only your account's.", "Gambar anda sendiri (paling besar 500 KB), atau warna yang hanya milik akaun anda.")}
      </ul>
      <h3>${t("Good to know", "Perlu tahu")}</h3>
      <ul class="bl-feats small">
        ${item("mail", "E-mail is optional", "E-mel adalah pilihan", "A username and a password are enough; with an e-mail address you can also sign in with it. No mail is ever sent: keep the recovery key, it is the only way back when you forget the password.", "Nama pengguna dan kata laluan sudah cukup; dengan alamat e-mel anda juga boleh log masuk dengannya. Tiada mel dihantar: simpan kunci pemulihan, itu satu-satunya cara masuk semula jika anda lupa kata laluan.")}
        ${item("clock", "30 days", "30 hari", "An account not used for 30 days is deleted by itself; its comments stay, as “Deleted account”.", "Akaun yang tidak digunakan selama 30 hari dipadam dengan sendirinya; ulasannya kekal, sebagai “Akaun dipadam”.")}
        ${item("heart", "Be kind", "Bersopan", "A rude comment is not posted and blocks comments for 7 days; again within a year, for a year.", "Ulasan kasar tidak dihantar dan menyekat ulasan selama 7 hari; berulang dalam setahun, selama setahun.")}
        ${item("bug", "Found a problem?", "Jumpa masalah?", `Reports are solved fastest in #bug-reports on <a href="${DISCORD}" target="_blank" rel="noopener">Discord</a>.`, `Laporan diselesaikan paling pantas di #bug-reports di <a href="${DISCORD}" target="_blank" rel="noopener">Discord</a>.`)}
        ${item("shield", "Your data", "Data anda", 'What is kept is in the <a href="https://choutes.com/privacy.html">Privacy Policy</a>. The IP address is seen only by the maintainer, against spam; no tracking, no advertising.', 'Apa yang disimpan ada dalam <a href="https://choutes.com/privacy.html">Dasar Privasi</a>. Alamat IP hanya dilihat oleh penyelenggara, untuk menghalang spam; tiada penjejakan, tiada iklan.')}
      </ul>
    </aside>
  </div></div></section>
    ${turnstileSite ? '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit" async defer></script>' : ""}
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: "Account", titleMs: "Akaun", desc: "Sign in to the news of Choutes Project.", path: "account", body, noindex: true });
}

// The public profile of an account: name, picture, bio, gender (when given), and its latest comments.
async function profileData(env, username) {
  const u = await env.DB.prepare(`SELECT id, username, display_name, avatar, avatar_key, hue, bio, gender, created_at, country,
      (SELECT COUNT(*) FROM comments c WHERE c.user_id=users.id AND c.deleted=0) AS comments,
      (SELECT COUNT(*) FROM reactions r JOIN comments c ON r.kind='comment' AND r.target_id=c.id WHERE c.user_id=users.id AND c.deleted=0 AND r.value=1)
      + (SELECT COUNT(*) FROM anon_reactions a JOIN comments c ON a.kind='comment' AND a.target_id=c.id WHERE c.user_id=users.id AND c.deleted=0 AND a.value=1) AS likes
    FROM users WHERE username=?1`).bind(username).first();
  if (!u) return null;
  const recent = (await env.DB.prepare(`SELECT c.id, c.body, c.created_at, p.slug, p.title_en, p.title_ms FROM comments c JOIN posts p ON p.id=c.post_id
    WHERE c.user_id=?1 AND c.deleted=0 AND p.published=1 ORDER BY c.created_at DESC LIMIT 20`).bind(u.id).all()).results;
  return { user: { username: u.username, display_name: u.display_name || u.username, avatar: u.avatar, avatar_url: avatarURL(u), hue: u.hue == null ? hueOf(u.id) : u.hue, country: u.country || null, bio: u.bio || "",
    gender: u.gender || "", created_at: u.created_at, comments: u.comments, likes: u.likes }, comments: recent };
}
// No own picture: the mascot on a gradient of its own (the hue follows the golden angle of the account
// number, so accounts next to each other never get the same colour).
function hueOf(id) { return Math.round((id * 137.508) % 360); }
function avatarHTML(u, size) {
  const st = `width:${size}px;height:${size}px`;
  if (u.avatar_url) return `<span class="bl-av bl-av-own" style="${st}"><img src="${esc(u.avatar_url)}" alt=""></span>`;
  const pose = AVATAR_POSES.includes(String(u.avatar || "").split("-")[0]) ? String(u.avatar).split("-")[0] : "stand";
  return `<span class="bl-av bl-av-h" style="${st};--h:${parseInt(u.hue, 10) || 0}"><img src="/assets/img/mascot-${pose}.svg" alt=""></span>`;
}
const GENDER = { male: ["Male", "Lelaki"], female: ["Female", "Perempuan"] };
async function noUser(ctx, username) {
  return page(ctx, { title: "No such user", titleMs: "Pengguna tiada", desc: "This user does not exist.", path: `u/${username}`, status: 404, noindex: true,
    body: masthead("", true) + `<section class="section bl-section"><div class="wrap"><div class="bl-card bl-nouser">
      <span class="bl-av bl-av-gone" style="width:96px;height:96px"></span>
      <h1>${t("This user does not exist", "Pengguna ini tidak wujud")}</h1>
      <p class="bl-muted"><strong>@${esc(username)}</strong> ${t("was never made, or the account was deleted: by its owner, by the system after 30 days without use, or by the maintainer.",
        "tidak pernah dibuat, atau akaunnya telah dipadam: oleh pemiliknya, oleh sistem selepas 30 hari tidak digunakan, atau oleh penyelenggara.")}</p>
      <p class="bl-muted small">${t("Comments of deleted accounts stay, shown as “Deleted account”.", "Ulasan akaun yang dipadam kekal, ditunjukkan sebagai “Akaun dipadam”.")}</p>
      <div class="btn-row"><a class="btn btn-light btn-small" href="/">${t("See all news", "Lihat semua berita")}</a><a class="btn btn-glass btn-small" href="/account?mode=register">${t("Create an account", "Buat akaun")}</a></div>
    </div></div></section>` });
}
async function profilePage(env, ctx, username) {
  const d = await profileData(env, username);
  if (!d) return noUser(ctx, username);
  const u = d.user;
  const list = d.comments.length ? d.comments.map((c) => `<article class="bl-pc"><a class="bl-pc-post" href="/p/${esc(c.slug)}#c${c.id}">${both(c.title_en, c.title_ms)}</a>
      <p>${esc(c.body).replace(/\n/g, "<br>")}</p><span class="bl-muted">${ago(c.created_at)}</span></article>`).join("")
    : `<p class="bl-muted">${t("No comments yet.", "Belum ada ulasan.")}</p>`;
  const body = masthead("", true) + `<section class="section bl-section"><div class="wrap"><div class="bl-profile" data-profile="${esc(u.username)}">
    <div class="bl-card bl-profile-card">${avatarHTML(u, 112)}
      <h1>${esc(u.display_name)}</h1><span class="bl-muted">@${esc(u.username)}</span>
      ${u.gender ? `<span class="bl-gender bl-gender-${u.gender}">${t(...GENDER[u.gender])}</span>` : ""}
      ${u.bio ? `<p class="bl-bio">${esc(u.bio).replace(/\n/g, "<br>")}</p>` : ""}
      <div class="bl-pstats"><div><b>${u.comments}</b><span>${t("comments", "ulasan")}</span></div><div><b>${u.likes}</b><span>${t("likes received", "suka diterima")}</span></div>
        <div><b>${(() => { const d = new Date(u.created_at * 1000), o = { day: "numeric", month: "short", year: "numeric", timeZone: "Asia/Kuala_Lumpur" }; return t3(esc(d.toLocaleDateString("en-GB", o)), esc(d.toLocaleDateString("ms-MY", o)), esc(d.toLocaleDateString("zh-CN", o))); })()}</b><span>${t("member since", "ahli sejak")}</span></div></div>
      <a class="btn btn-glass btn-small bl-own-only" href="/account" hidden>${t("Edit my profile", "Sunting profil saya")}</a>
    </div>
    <div class="bl-profile-main"><h2 class="bl-section-title">${t("Latest comments", "Ulasan terkini")}</h2><div class="bl-pcs">${list}</div></div>
  </div></div></section><script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: `${u.display_name} (@${u.username})`, desc: `The profile of @${u.username} on the news of Choutes Project.`, path: `u/${u.username}`, body, noindex: true });
}

async function adminPage(ctx) {
  const body = head("Admin", "Admin", "News &amp; Updates: admin", "") +
    `<section class="section bl-section"><div class="wrap"><div id="bl-admin"><p class="bl-muted">Loading…</p></div></div></section>
    <script src="/static/admin.js?v=${V}" defer></script>`;
  return page(ctx, { title: "Admin", desc: "", path: "admin", body, noindex: true });
}

async function notFound(ctx) {
  return page(ctx, { title: "Page not found", titleMs: "Halaman tidak ditemui", desc: "This page does not exist.", path: "", status: 404, noindex: true,
    body: masthead("", true) + head("News &amp; Updates", "Berita &amp; Kemas Kini", t("Page not found", "Halaman tidak ditemui"),
      t('This page does not exist. <a href="/">See all news</a>.', 'Halaman ini tidak wujud. <a href="/">Lihat semua berita</a>.')) });
}

// The feed: XML for feed readers; a browser that opens the address gets a page that explains it.
async function feed(request, env, ctx) {
  const rows = (await env.DB.prepare("SELECT * FROM posts WHERE published=1 ORDER BY created_at DESC LIMIT 20").all()).results;
  const browser = request.headers.get("sec-fetch-dest") === "document" && !new URL(request.url).searchParams.has("xml");
  if (browser) {
    const list = rows.map(row).join("");
    const body = masthead("", true) + `<section class="section bl-section"><div class="wrap"><div class="bl-columns"><div>
      <div class="bl-feed-head"><span class="bl-ico big">${ICON.rss}</span><div><h1>${t("Follow the news", "Ikuti berita")}</h1>
      <p class="bl-muted">${t("This is the RSS feed of the news of Choutes Project. Add its address to a feed reader app, and every new post appears there by itself. No account and no e-mail are needed.",
        "Ini suapan RSS berita Choutes Project. Tambah alamatnya ke aplikasi pembaca suapan, dan setiap hantaran baharu muncul di sana dengan sendirinya. Tiada akaun dan tiada e-mel diperlukan.")}</p></div></div>
      <div class="bl-feed-url"><code>${HOST}/feed.xml</code><button type="button" class="btn btn-light btn-small bl-share" data-url="${HOST}/feed.xml">${t("Copy the address", "Salin alamat")}</button>
      <a class="btn btn-glass btn-small" href="/feed.xml?xml">${t("View the XML", "Lihat XML")}</a></div>
      <h2 class="bl-section-title">${t("In the feed now", "Dalam suapan sekarang")}</h2><div class="bl-rows">${list}</div></div>${SIDE}</div></div></section>
      <script src="/static/blog.js?v=${V}" defer></script>`;
    return page(ctx, { title: "RSS feed", titleMs: "Suapan RSS", desc: "The RSS feed of the news of Choutes Project.", path: "feed.xml", body, noindex: true });
  }
  const items = rows.map((p) => `
  <item>
    <title>${esc(p.title_en)}</title>
    <link>${HOST}/p/${esc(p.slug)}</link>
    <guid isPermaLink="true">${HOST}/p/${esc(p.slug)}</guid>
    <pubDate>${new Date(p.created_at * 1000).toUTCString()}</pubDate>
    <description>${esc(p.summary_en || "")}</description>${p.cover ? `
    <enclosure url="${esc(p.cover.startsWith("/assets/") ? SITE + p.cover : p.cover.startsWith("/") ? HOST + p.cover : p.cover)}" type="image/${p.cover.endsWith(".png") ? "png" : p.cover.endsWith(".jpg") ? "jpeg" : "webp"}" length="0"/>` : ""}
  </item>`).join("");
  const last = rows.length ? new Date(Math.max(...rows.map((p) => p.updated_at || p.created_at)) * 1000).toUTCString() : new Date().toUTCString();
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Choutes Project News &amp; Updates</title>
  <link>${HOST}/</link>
  <atom:link href="${HOST}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>New versions, updates, and what is coming for Choutes Project.</description>
  <language>en</language>
  <lastBuildDate>${last}</lastBuildDate>
  <image><url>${SITE}/assets/img/apple-touch-icon.png</url><title>Choutes Project News &amp; Updates</title><link>${HOST}/</link></image>${items}
</channel>
</rss>
`, { headers: { "content-type": "application/rss+xml; charset=utf-8", "cache-control": "public, max-age=300", "vary": "sec-fetch-dest", "x-content-type-options": "nosniff" } });
}

// ---- accounts ----------------------------------------------------------------------------------------
const tokenHash = (env, username, token) => sha256(`${env.PEPPER}:${username}:${normToken(token)}`);
const PBKDF2_ROUNDS = 12000;
function hex(bytes) { return [...new Uint8Array(bytes)].map((b) => b.toString(16).padStart(2, "0")).join(""); }
function unhex(s) { return new Uint8Array((String(s).match(/../g) || []).map((h) => parseInt(h, 16))); }
async function passwordHash(env, password, saltHex) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(String(password).normalize("NFKC")), "PBKDF2", false, ["deriveBits"]);
  const salt = new Uint8Array([...unhex(saltHex), ...new TextEncoder().encode(env.PEPPER || "")]);
  return hex(await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt, iterations: PBKDF2_ROUNDS }, key, 256));
}
function same(a, b) {
  a = String(a || ""); b = String(b || "");
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
const COMMON = new Set(["password", "password1", "password123", "12345678", "123456789", "1234567890", "11111111", "00000000", "qwerty123", "qwertyuiop", "iloveyou", "choutes123", "choutesproject", "abcd1234", "admin123", "letmein123", "88888888", "asdfghjkl"]);
const MIN_PW = 10;
async function pwned(pw) {
  try {
    const d = await crypto.subtle.digest("SHA-1", new TextEncoder().encode(pw));
    const h = [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("").toUpperCase();
    const r = await fetch(`https://api.pwnedpasswords.com/range/${h.slice(0, 5)}`, { headers: { "add-padding": "true", "user-agent": "blog.choutes.com" }, signal: AbortSignal.timeout(3000) });
    if (!r.ok) return false;
    const rest = h.slice(5);
    return (await r.text()).split("\n").some((l) => { const [suf, n] = l.trim().split(":"); return suf === rest && parseInt(n, 10) > 0; });
  } catch (e) { return false; }   // the check never stops someone from signing up
}
async function passwordProblem(username, pw) {
  pw = String(pw || "");
  if (pw.length < MIN_PW) return [`A password has at least ${MIN_PW} characters.`, `Kata laluan mempunyai sekurang-kurangnya ${MIN_PW} aksara.`];
  if (pw.length > 128) return ["A password has at most 128 characters.", "Kata laluan mempunyai paling banyak 128 aksara."];
  if (COMMON.has(pw.toLowerCase()) || pw.toLowerCase().includes(username) || /^(.)\1+$/.test(pw)) return ["This password is too easy to guess.", "Kata laluan ini terlalu mudah diteka."];
  if (await pwned(pw)) return ["This password appeared in a data breach of another website, so it is not safe. Choose another one.", "Kata laluan ini pernah bocor dalam kebocoran data laman web lain, jadi ia tidak selamat. Pilih yang lain."];
  return null;
}
function cookieValue(request, name) {
  const m = (request.headers.get("cookie") || "").match(new RegExp("(?:^|; )" + name + "=([^;]*)"));
  return m ? m[1] : null;
}
async function log(env, userId, kind, detail) {
  try { await env.DB.prepare("INSERT INTO events (user_id, kind, detail, at) VALUES (?1, ?2, ?3, ?4)").bind(userId, kind, detail == null ? null : String(detail).slice(0, 300), now()).run(); } catch (e) { /* the log never stops a request */ }
}
async function currentUser(request, env) {
  const raw = cookieValue(request, SESSION) || cookieValue(request, "cb_session");
  if (!raw) return null;
  const u = await env.DB.prepare("SELECT u.* FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.hash=?1 AND s.expires>?2").bind(await sha256(raw), now()).first();
  const ip = ipOf(request), cc = countryOf(request);
  if (u && (now() - (u.last_seen || 0) > 3600 || (ip && ip !== u.ip))) {
    await env.DB.prepare("UPDATE users SET last_seen=?1, ip=COALESCE(?2, ip), country=COALESCE(?3, country) WHERE id=?4").bind(now(), ip, cc, u.id).run();
    u.last_seen = now(); if (ip) u.ip = ip; if (cc) u.country = cc;
  }
  return u || null;
}
function avatarURL(u) { return u && u.avatar_key ? `/${u.avatar_key}` : null; }
function publicUser(u) {
  if (!u) return null;
  return { id: u.id, username: u.username, display_name: u.display_name || u.username, avatar: u.avatar, avatar_url: avatarURL(u),
           hue: u.hue == null ? hueOf(u.id) : u.hue, email: u.email || "", bio: u.bio || "", gender: u.gender || "",
           has_password: !!u.pass_hash, blocked_until: u.blocked_until > now() ? u.blocked_until : 0, created_at: u.created_at };
}
async function startSession(env, userId) {
  const raw = b64url(randomBytes(32));
  await env.DB.prepare("INSERT INTO sessions (hash, user_id, expires) VALUES (?1, ?2, ?3)").bind(await sha256(raw), userId, now() + 30 * DAY).run();
  await env.DB.prepare("UPDATE users SET last_seen=?1 WHERE id=?2").bind(now(), userId).run();
  return { cookie: `${SESSION}=${raw}; Path=/; Max-Age=${30 * DAY}; HttpOnly; Secure; SameSite=Strict`, hash: await sha256(raw) };
}
const NO_COOKIE = `${SESSION}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Strict`;
async function turnstileOK(env, token, request, action) {
  if (!env.TURNSTILE_SECRET) return true;
  if (!token || typeof token !== "string" || token.length > 2048) return false;
  const key = crypto.randomUUID();
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      const form = new FormData();
      form.append("secret", env.TURNSTILE_SECRET);
      form.append("response", token);
      form.append("idempotency_key", key);
      const ip = request.headers.get("cf-connecting-ip");
      if (ip) form.append("remoteip", ip);
      const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: form, signal: AbortSignal.timeout(5000) });
      const d = await r.json();
      if ((d["error-codes"] || []).includes("internal-error") && attempt === 0) continue;
      return !!d.success && d.hostname === "blog.choutes.com" && (!action || d.action === action);
    } catch (e) { if (attempt === 1) return false; }
  }
  return false;
}
// Limits per connection (the bindings RL_AUTH and RL keep nothing): sign-in forms; comments and likes.
async function limited(env, request, what) {
  const rl = what === "auth" ? env.RL_AUTH : env.RL;
  if (!rl) return false;
  const { success } = await rl.limit({ key: what + ":" + (request.headers.get("cf-connecting-ip") || "-") });
  return !success;
}
const USERNAME = /^[a-z0-9_]{3,20}$/;
const RESERVED = new Set(["admin", "administrator", "choutes", "choutesproject", "choutes_project", "moderator", "mod", "staff", "official", "support", "root", "system", "deleted"]);

// A rude text: the user may not comment for 7 days, or for a year when it happens again within a year.
async function strike(env, u, what) {
  const t0 = now();
  const repeat = u.strikes > 0 && t0 - u.last_strike < 365 * DAY;
  const until = t0 + (repeat ? 365 : 7) * DAY;
  await env.DB.prepare("UPDATE users SET strikes=strikes+1, last_strike=?1, blocked_until=MAX(blocked_until, ?2) WHERE id=?3").bind(t0, until, u.id).run();
  await log(env, u.id, "rude", `${what}; blocked until ${new Date(until * 1000).toISOString().slice(0, 10)}`);
  return until;
}
function blockedFail(until) {
  const d = new Date(until * 1000).toISOString().slice(0, 10);
  return fail(403, `You cannot comment until ${d}.`, `Anda tidak boleh mengulas sehingga ${d}.`, { blocked_until: until });
}

// Deletes an account. Its comments stay (user 0: shown as “Deleted account”) unless removeComments; its likes and
// dislikes keep counting, under a number that no other account can get.
async function deleteUser(env, id, removeComments) {
  const u = await env.DB.prepare("SELECT avatar_key FROM users WHERE id=?1").bind(id).first();
  if (!u) return false;
  await env.DB.batch([
    removeComments ? env.DB.prepare("UPDATE comments SET deleted=1, user_id=0 WHERE user_id=?1").bind(id)
                   : env.DB.prepare("UPDATE comments SET user_id=0 WHERE user_id=?1").bind(id),
    env.DB.prepare("UPDATE OR IGNORE reactions SET user_id=-user_id-1000000000 WHERE user_id=?1").bind(id),
    env.DB.prepare("DELETE FROM reactions WHERE user_id=?1").bind(id),
    env.DB.prepare("DELETE FROM sessions WHERE user_id=?1").bind(id),
    env.DB.prepare("DELETE FROM events WHERE user_id=?1").bind(id),
    env.DB.prepare("UPDATE reports SET reporter_id=NULL WHERE reporter_id=?1").bind(id),
    removeComments ? env.DB.prepare("UPDATE reports SET status='closed' WHERE status='open' AND comment_id IN (SELECT id FROM comments WHERE deleted=1)") : env.DB.prepare("SELECT 1"),
    env.DB.prepare("DELETE FROM users WHERE id=?1").bind(id),
  ]);
  if (u.avatar_key) await env.IMG.delete(u.avatar_key).catch(() => {});
  return true;
}

async function anonId(request, env) {
  const raw = cookieValue(request, ANON);
  return raw && /^[A-Za-z0-9_-]{32}$/.test(raw) ? sha256(`${env.PEPPER}:anon:${raw}`) : null;
}
function signedIn(u) { return u ? null : fail(401, "Sign in first.", "Log masuk dahulu."); }
function ipOf(request) { return (request.headers.get("cf-connecting-ip") || "").slice(0, 45) || null; }
function countryOf(request) { const c = request.cf && request.cf.country; return /^[A-Z]{2}$/.test(c || "") && c !== "XX" && c !== "T1" ? c : null; }
// A keyed hash of the IP address (the address itself is not kept for likes and sign-up limits).
async function ipKey(env, request) { const ip = ipOf(request); return ip ? sha256(`${env.PEPPER}:ip:${ip}`) : null; }
const EMAIL = /^[^\s@<>()",;:]{1,64}@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,24}$/;
function emailOf(v) { const e = String(v || "").trim().toLowerCase(); return e.length <= 120 && EMAIL.test(e) ? e : null; }
const SIGNUP_GAP = 21 * DAY;

async function api(request, env, ctx, path) {
  const method = request.method;
  if (method !== "GET" && !sameOrigin(request)) return fail(403, "Not allowed.", "Tidak dibenarkan.");
  if (path === "avatar" && method === "POST") return avatarUpload(request, env);
  if (method === "POST" && parseInt(request.headers.get("content-length") || "0", 10) > 32 * 1024) return fail(413, "The request is too large.", "Permintaan terlalu besar.");
  if (method === "POST" && !path.startsWith("admin/") && !/^application\/json\b/.test(request.headers.get("content-type") || "")) return fail(415, "Not allowed.", "Tidak dibenarkan.");
  const limits = { login: "auth", register: "auth", recover: "auth", password: "auth", "recovery-key": "auth", "account/delete": "auth", react: "react" };
  if (method === "POST" && limits[path] && await limited(env, request, limits[path])) return fail(429, "Too many tries from this connection. Wait a minute.", "Terlalu banyak cubaan dari sambungan ini. Tunggu seminit.");
  if (method === "POST" && /^posts\/\d+\/comments$/.test(path) && await limited(env, request, "comment")) return fail(429, "Too many comments from this connection. Wait a minute.", "Terlalu banyak ulasan dari sambungan ini. Tunggu seminit.");
  const body = method === "POST" ? await request.json().catch(() => ({})) : {};
  if (!body || typeof body !== "object" || Array.isArray(body)) return fail(400, "Not allowed.", "Tidak dibenarkan.");
  let m;

  // The latest posts, for the home page of choutes.com.
  if (path === "posts" && method === "GET") {
    const n = Math.max(1, Math.min(6, parseInt(new URL(request.url).searchParams.get("limit") || "3", 10) || 3));
    const rows = (await env.DB.prepare(`SELECT slug, title_en, title_ms, summary_en, summary_ms, cover, created_at FROM posts WHERE published=1 ORDER BY created_at DESC LIMIT ${n}`).all()).results;
    return json({ posts: rows }, 200, { "cache-control": "public, max-age=60", "access-control-allow-origin": "*" });
  }

  if (path === "me") return json({ user: publicUser(await currentUser(request, env)), avatars: { poses: AVATAR_POSES, colours: AVATAR_COLOURS } });

  if (path === "register" && method === "POST") {
    const username = String(body.username || "").trim().toLowerCase();
    if (!USERNAME.test(username)) return fail(400, "A username has 3 to 20 letters, digits, or _.", "Nama pengguna mempunyai 3 hingga 20 huruf, digit atau _.");
    if (RESERVED.has(username) || rude(username)) return fail(400, "This username cannot be used.", "Nama pengguna ini tidak boleh digunakan.");
    const bad = await passwordProblem(username, body.password);
    if (bad) return fail(400, ...bad);
    if (body.agree !== true || body.age !== true)
      return fail(400, "To create an account, agree to the Terms of Use and the Privacy Policy, and confirm that you are at least 13 years old.",
        "Untuk membuat akaun, bersetuju dengan Terma Penggunaan dan Dasar Privasi, dan sahkan bahawa anda berumur sekurang-kurangnya 13 tahun.");
    const email = body.email ? emailOf(body.email) : null;
    if (body.email && String(body.email).trim() && !email) return fail(400, "This e-mail address is not valid. It is optional: leave it empty if you like.", "Alamat e-mel ini tidak sah. Ia pilihan: biarkan kosong jika mahu.");
    // One account per connection in 3 weeks. Deleting an account frees the connection again, but two
    // deletions in 3 weeks block sign-ups from it for a week after the last one.
    if (!(await turnstileOK(env, body.turnstile, request, "register"))) return fail(400, "The check that you are a person did not pass. Try again.", "Semakan bahawa anda manusia tidak lulus. Cuba lagi.");
    const exists = await env.DB.prepare("SELECT id FROM users WHERE username=?1").bind(username).first();
    if (exists) return fail(409, "This username is taken.", "Nama pengguna ini sudah diambil.");
    if (email && await env.DB.prepare("SELECT id FROM users WHERE email=?1").bind(email).first()) return fail(409, "This e-mail address is used by another account.", "Alamat e-mel ini digunakan oleh akaun lain.");
    const ik = await ipKey(env, request), t0 = now();
    if (ik) {
      const sg = await env.DB.prepare("SELECT SUM(kind='register') AS r, SUM(kind='delete') AS d, MAX(CASE WHEN kind='delete' THEN at END) AS last_del, MIN(CASE WHEN kind='register' THEN at END) AS first_reg FROM signups WHERE ip_hash=?1 AND at>?2").bind(ik, t0 - SIGNUP_GAP).first();
      if ((sg.d || 0) >= 2 && t0 - sg.last_del < 7 * DAY) {
        const d = new Date((sg.last_del + 7 * DAY) * 1000).toISOString().slice(0, 10);
        return fail(429, `Accounts were made and deleted again and again from this connection. New accounts can be made from it again on ${d}.`, `Akaun dibuat dan dipadam berulang kali dari sambungan ini. Akaun baharu boleh dibuat darinya semula pada ${d}.`);
      }
      if ((sg.r || 0) - (sg.d || 0) >= 1) {
        const d = new Date(((sg.first_reg || t0) + SIGNUP_GAP) * 1000).toISOString().slice(0, 10);
        return fail(429, `An account was already made from this connection in the last 3 weeks. One account per person: sign in to it, or try again on ${d}.`, `Akaun sudah dibuat dari sambungan ini dalam 3 minggu lalu. Satu akaun seorang: log masuk ke akaun itu, atau cuba lagi pada ${d}.`);
      }
    }
    const key = newToken(), salt = hex(randomBytes(16));
    const avatar = `${AVATAR_POSES[Math.floor(Math.random() * AVATAR_POSES.length)]}-violet`;
    const ip = ipOf(request), cc = countryOf(request);
    const r = await env.DB.prepare("INSERT INTO users (username, token_hash, pass_hash, pass_salt, display_name, avatar, created_at, last_seen, terms_at, email, ip, country, reg_ip, reg_country) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?7, ?7, ?8, ?9, ?10, ?9, ?10)")
      .bind(username, await tokenHash(env, username, key), await passwordHash(env, body.password, salt), salt, username, avatar, t0, email, ip, cc).run();
    const id = r.meta.last_row_id;
    await env.DB.prepare("UPDATE users SET hue=?1 WHERE id=?2").bind(hueOf(id), id).run();
    if (ik) await env.DB.prepare("INSERT INTO signups (ip_hash, kind, at) VALUES (?1, 'register', ?2)").bind(ik, t0).run();
    await log(env, id, "register", `accepted the Terms of Use and the Privacy Policy of ${TERMS_DATE}; 13 or older${email ? "; with e-mail" : ""}; ${cc || "?"} ${ip || ""}`);
    const s = await startSession(env, id);
    return json({ username, recovery_key: key }, 200, { "set-cookie": s.cookie });
  }

  if (path === "login" && method === "POST") {
    const ident = String(body.username || "").trim().toLowerCase().slice(0, 120);
    const bad = () => fail(401, "The username, the e-mail address, or the password is not right. After 5 wrong tries, wait 15 minutes.", "Nama pengguna, alamat e-mel atau kata laluan tidak betul. Selepas 5 cubaan salah, tunggu 15 minit.");
    if (!(await turnstileOK(env, body.turnstile, request, "login"))) return fail(400, "The check that you are a person did not pass. Try again.", "Semakan bahawa anda manusia tidak lulus. Cuba lagi.");
    const u = await env.DB.prepare(ident.includes("@") ? "SELECT * FROM users WHERE email=?1" : "SELECT * FROM users WHERE username=?1").bind(ident).first();
    const username = u ? u.username : ident;
    // The same work when the account does not exist, so the answer time tells nothing.
    if (!u) { await passwordHash(env, body.password, "00000000000000000000000000000000"); return bad(); }
    const locked = u.fails >= 5 && now() - (u.last_fail || 0) < 900;
    // An account of the first weeks has no password yet: its token signs in once, then a password is set.
    const ok = u.pass_hash ? same(await passwordHash(env, body.password, u.pass_salt), u.pass_hash) : same(await tokenHash(env, username, body.password), u.token_hash);
    if (locked || !ok) {
      if (!locked) await env.DB.prepare("UPDATE users SET fails=CASE WHEN ?2-last_fail>900 THEN 1 ELSE fails+1 END, last_fail=?2 WHERE id=?1").bind(u.id, now()).run();
      await log(env, u.id, locked ? "login_locked" : "login_failed", null);
      return bad();
    }
    await env.DB.prepare("UPDATE users SET fails=0 WHERE id=?1").bind(u.id).run();
    await log(env, u.id, "login", null);
    const s = await startSession(env, u.id);
    return json({ user: publicUser(u) }, 200, { "set-cookie": s.cookie });
  }

  if (path === "recover" && method === "POST") {
    // The recovery key has 160 random bits: it cannot be guessed, so the waiting time of the sign-in does not
    // apply here (someone who knows only the username cannot lock its owner out of the recovery).
    const ident = String(body.username || "").trim().toLowerCase().slice(0, 120);
    const bad = () => fail(401, "The username, the e-mail address, or the recovery key is not right.", "Nama pengguna, alamat e-mel atau kunci pemulihan tidak betul.");
    if (!(await turnstileOK(env, body.turnstile, request, "recover"))) return fail(400, "The check that you are a person did not pass. Try again.", "Semakan bahawa anda manusia tidak lulus. Cuba lagi.");
    const u = await env.DB.prepare(ident.includes("@") ? "SELECT * FROM users WHERE email=?1" : "SELECT * FROM users WHERE username=?1").bind(ident).first();
    const username = u ? u.username : ident;
    const keyOK = same(await tokenHash(env, username, body.key), u ? u.token_hash : "-");
    if (!u || !keyOK) {
      if (u) await log(env, u.id, "recover_failed", null);
      return bad();
    }
    const badPw = await passwordProblem(username, body.new_password);
    if (badPw) return fail(400, ...badPw);
    const salt = hex(randomBytes(16));
    await env.DB.batch([
      env.DB.prepare("UPDATE users SET pass_hash=?1, pass_salt=?2, fails=0 WHERE id=?3").bind(await passwordHash(env, body.new_password, salt), salt, u.id),
      env.DB.prepare("DELETE FROM sessions WHERE user_id=?1").bind(u.id),
    ]);
    await log(env, u.id, "password_recovered", null);
    const s = await startSession(env, u.id);
    return json({ user: publicUser(u) }, 200, { "set-cookie": s.cookie });
  }

  if (path === "logout" && method === "POST") {
    const raw = cookieValue(request, SESSION) || cookieValue(request, "cb_session");
    if (raw) {
      const u = await currentUser(request, env);
      await env.DB.prepare("DELETE FROM sessions WHERE hash=?1").bind(await sha256(raw)).run();
      if (u) await log(env, u.id, "logout", null);
    }
    return json({ ok: true }, 200, { "set-cookie": NO_COOKIE });
  }

  if (path === "password" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    const ok = u.pass_hash ? same(await passwordHash(env, body.current, u.pass_salt), u.pass_hash) : same(await tokenHash(env, u.username, body.current), u.token_hash);
    if (!ok && !same(await tokenHash(env, u.username, body.current), u.token_hash)) return fail(401, "The current password is not right.", "Kata laluan semasa tidak betul.");
    const badPw = await passwordProblem(u.username, body.new_password);
    if (badPw) return fail(400, ...badPw);
    const salt = hex(randomBytes(16));
    const raw = cookieValue(request, SESSION) || cookieValue(request, "cb_session");
    await env.DB.batch([
      env.DB.prepare("UPDATE users SET pass_hash=?1, pass_salt=?2 WHERE id=?3").bind(await passwordHash(env, body.new_password, salt), salt, u.id),
      env.DB.prepare("DELETE FROM sessions WHERE user_id=?1 AND hash<>?2").bind(u.id, await sha256(raw)),
    ]);
    await log(env, u.id, u.pass_hash ? "password_changed" : "password_set", null);
    return json({ ok: true });
  }

  if (path === "recovery-key" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    if (!u.pass_hash || !same(await passwordHash(env, body.password, u.pass_salt), u.pass_hash)) return fail(401, "The password is not right.", "Kata laluan tidak betul.");
    const key = newToken();
    await env.DB.prepare("UPDATE users SET token_hash=?1 WHERE id=?2").bind(await tokenHash(env, u.username, key), u.id).run();
    await log(env, u.id, "recovery_key_new", null);
    return json({ recovery_key: key });
  }

  if (path === "profile" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    const name = clean(body.display_name).replace(/\s+/g, " ").trim().slice(0, 32) || u.username;
    const [pose, colour] = String(u.avatar || "stand-violet").split("-");
    let email = u.email || null;
    if (body.email !== undefined) {
      email = String(body.email || "").trim() ? emailOf(body.email) : null;
      if (String(body.email || "").trim() && !email) return fail(400, "This e-mail address is not valid.", "Alamat e-mel ini tidak sah.");
      if (email && email !== u.email && await env.DB.prepare("SELECT id FROM users WHERE email=?1 AND id<>?2").bind(email, u.id).first()) return fail(409, "This e-mail address is used by another account.", "Alamat e-mel ini digunakan oleh akaun lain.");
    }
    if (rude(name)) {
      const until = await strike(env, u, `display name: ${name}`);
      return fail(400, `This name is rude, so you cannot comment until ${new Date(until * 1000).toISOString().slice(0, 10)}.`,
                  `Nama ini kasar, jadi anda tidak boleh mengulas sehingga ${new Date(until * 1000).toISOString().slice(0, 10)}.`);
    }
    if (/choutes/i.test(name.replace(/\s/g, "")) || /^(admin|moderator|official|deleted account)$/i.test(name)) return fail(400, "This name cannot be used.", "Nama ini tidak boleh digunakan.");
    const bio = body.bio === undefined ? (u.bio || "") : clean(body.bio).replace(/\r\n?/g, "\n").replace(/\n{2,}/g, "\n").trim();
    if (bio.length > 160) return fail(400, "A bio has at most 160 characters.", "Bio mempunyai paling banyak 160 aksara.");
    if (bio && rude(bio)) {
      const until = await strike(env, u, `bio: ${bio}`);
      return fail(400, `This bio is rude, so you cannot comment until ${new Date(until * 1000).toISOString().slice(0, 10)}.`,
                  `Bio ini kasar, jadi anda tidak boleh mengulas sehingga ${new Date(until * 1000).toISOString().slice(0, 10)}.`);
    }
    if (/https?:\/\/|www\.|discord\.gg/i.test(bio)) return fail(400, "A bio cannot have links.", "Bio tidak boleh mempunyai pautan.");
    const gender = body.gender === undefined ? (u.gender || "") : ["male", "female"].includes(body.gender) ? body.gender : "";
    const usePreset = !!body.remove_picture;
    await env.DB.prepare("UPDATE users SET display_name=?1, bio=?2, gender=?3, email=?4 WHERE id=?5").bind(name, bio || null, gender || null, email, u.id).run();
    if (email !== (u.email || null)) await log(env, u.id, "email", email ? "e-mail address set" : "e-mail address removed");
    if (usePreset && u.avatar_key) {
      await env.IMG.delete(u.avatar_key).catch(() => {});
      await env.DB.prepare("UPDATE users SET avatar_key=NULL WHERE id=?1").bind(u.id).run();
      u.avatar_key = null;
    }
    if (name !== (u.display_name || u.username) || usePreset || bio !== (u.bio || "") || gender !== (u.gender || ""))
      await log(env, u.id, "profile", `name: ${name}; picture: ${usePreset ? "removed" : "kept"}; gender: ${gender || "-"}; bio: ${bio.slice(0, 80)}`);
    return json({ user: publicUser({ ...u, display_name: name, bio, gender, email }) });
  }

  if (path === "account/delete" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    const ok = u.pass_hash ? same(await passwordHash(env, body.password, u.pass_salt), u.pass_hash) : same(await tokenHash(env, u.username, body.password), u.token_hash);
    if (!ok) return fail(401, "The password is not right.", "Kata laluan tidak betul.");
    const ik = await ipKey(env, request);
    if (ik) await env.DB.prepare("INSERT INTO signups (ip_hash, kind, at) VALUES (?1, 'delete', ?2)").bind(ik, now()).run();
    await deleteUser(env, u.id, !!body.remove_comments);
    return json({ ok: true }, 200, { "set-cookie": NO_COOKIE });
  }

  if ((m = path.match(/^posts\/(\d+)\/comments$/))) {
    const postId = parseInt(m[1], 10);
    const post = await env.DB.prepare("SELECT id, slug FROM posts WHERE id=?1 AND published=1").bind(postId).first();
    if (!post) return fail(404, "No such post.", "Tiada hantaran ini.");
    const u = await currentUser(request, env);
    if (method === "GET") {
      const anon = u ? null : await anonId(request, env), ik = u ? null : await ipKey(env, request);
      const mineAnon = (k, id) => `(SELECT value FROM anon_reactions a WHERE a.kind='${k}' AND a.target_id=${id} AND (a.anon=?3 OR a.ip_hash=?4) ORDER BY a.at DESC LIMIT 1)`;
      const rows = (await env.DB.prepare(`SELECT c.id, c.body, c.created_at, c.user_id, c.parent_id, c.country, c.lang, c.is_admin, u.username, u.display_name, u.avatar, u.avatar_key, u.hue,
          ${RX("comment", "c.id", 1)} AS likes, ${RX("comment", "c.id", -1)} AS dislikes,
          COALESCE((SELECT value FROM reactions r WHERE r.kind='comment' AND r.target_id=c.id AND r.user_id=?2), ${mineAnon("comment", "c.id")}) AS mine
        FROM comments c LEFT JOIN users u ON u.id=c.user_id WHERE c.post_id=?1 AND c.deleted=0 ORDER BY c.created_at DESC LIMIT 500`).bind(postId, u ? u.id : 0, anon || "-", ik || "-").all()).results;
      const pr = await env.DB.prepare(`SELECT ${RX("post", "?1", 1)} AS likes, ${RX("post", "?1", -1)} AS dislikes,
          COALESCE((SELECT value FROM reactions WHERE kind='post' AND target_id=?1 AND user_id=?2), ${mineAnon("post", "?1")}) AS mine`).bind(postId, u ? u.id : 0, anon || "-", ik || "-").first();
      return json({ user: publicUser(u), post: pr, comments: rows.map((c) => ({
        id: c.id, parent_id: c.parent_id || 0, body: c.body, created_at: c.created_at, likes: c.likes, dislikes: c.dislikes, mine: c.mine,
        country: c.country || null, lang: c.lang || langOf(c.body), official: !!c.is_admin,
        deleted_account: !c.is_admin && !c.username, username: c.username || null, display_name: c.is_admin ? "Choutes Project" : c.username ? (c.display_name || c.username) : null,
        avatar: c.avatar || null, hue: c.username ? (c.hue == null ? hueOf(c.user_id) : c.hue) : null, avatar_url: c.avatar_key ? `/${c.avatar_key}` : null, own: !!u && !c.is_admin && c.user_id === u.id })) });
    }
    if (method === "POST") {
      if (!u) return fail(401, "Sign in to comment.", "Log masuk untuk mengulas.");
      if (u.blocked_until > now()) return blockedFail(u.blocked_until);
      const text = clean(body.body).replace(/\r\n?/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
      if (text.length < 2) return fail(400, "The comment is empty.", "Ulasan kosong.");
      if (text.length > 1000) return fail(400, "A comment has at most 1000 characters.", "Ulasan mempunyai paling banyak 1000 aksara.");
      if (now() - u.last_comment < 20) return fail(429, "Wait a few seconds before the next comment.", "Tunggu beberapa saat sebelum ulasan seterusnya.");
      if (rude(text)) return blockedFail(await strike(env, u, `comment on /p/${post.slug}: ${text.slice(0, 120)}`));
      const why = moderate(text);
      if (why) {
        await log(env, u.id, "refused", `${why[2]} on /p/${post.slug}: ${text.slice(0, 140)}`);
        if (why[2] === "promo") return blockedFail(await strike(env, u, `promotion on /p/${post.slug}: ${text.slice(0, 120)}`));
        return fail(400, why[0], why[1]);
      }
      const t0 = now();
      const recent = await env.DB.prepare("SELECT COUNT(*) AS n, SUM(created_at>?2) AS ten, SUM(body=?3) AS same FROM comments WHERE user_id=?1 AND created_at>?4").bind(u.id, t0 - 600, text, t0 - DAY).first();
      if ((recent.ten || 0) >= 5) return fail(429, "You wrote 5 comments in the last 10 minutes. Wait a little before the next one.", "Anda menulis 5 ulasan dalam 10 minit lalu. Tunggu sebentar sebelum ulasan seterusnya.");
      if ((recent.n || 0) >= 40) return fail(429, "You wrote many comments today. Thank you; write more tomorrow.", "Anda menulis banyak ulasan hari ini. Terima kasih; tulis lagi esok.");
      if ((recent.same || 0) > 0 || await env.DB.prepare("SELECT id FROM comments WHERE post_id=?1 AND body=?2 AND created_at>?3 AND deleted=0").bind(postId, text, t0 - 3600).first())
        return fail(409, "The same comment was already posted.", "Ulasan yang sama sudah disiarkan.");
      let parent = 0;
      if (body.parent_id) {
        const pc = await env.DB.prepare("SELECT id, parent_id FROM comments WHERE id=?1 AND post_id=?2 AND deleted=0").bind(parseInt(body.parent_id, 10) || 0, postId).first();
        if (!pc) return fail(404, "The comment you answer does not exist any more.", "Ulasan yang anda balas tidak wujud lagi.");
        parent = pc.parent_id || pc.id;
      }
      const r = await env.DB.prepare("INSERT INTO comments (post_id, user_id, body, created_at, parent_id, country, lang) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)").bind(postId, u.id, text, t0, parent, countryOf(request) || u.country || null, langOf(text)).run();
      await env.DB.prepare("UPDATE users SET last_comment=?1 WHERE id=?2").bind(now(), u.id).run();
      await log(env, u.id, "comment", `/p/${post.slug}#c${r.meta.last_row_id}: ${text.slice(0, 160)}`);
      return json({ id: r.meta.last_row_id });
    }
  }

  // The translation of a comment into English, Malay, or Chinese (Workers AI; kept, so each is made once).
  if ((m = path.match(/^comments\/(\d+)\/translate$/)) && method === "GET") {
    const to = new URL(request.url).searchParams.get("to");
    if (!["en", "ms", "zh"].includes(to)) return fail(400, "Not a language.", "Bukan bahasa.");
    const c = await env.DB.prepare("SELECT id, body, lang FROM comments WHERE id=?1 AND deleted=0").bind(parseInt(m[1], 10)).first();
    if (!c) return fail(404, "This comment does not exist any more.", "Ulasan ini tidak wujud lagi.");
    const from = c.lang || langOf(c.body);
    if (from === to) return json({ text: c.body, from, to });
    const kept = await env.DB.prepare("SELECT body FROM translations WHERE comment_id=?1 AND lang=?2").bind(c.id, to).first();
    if (kept) return json({ text: kept.body, from, to });
    if (!env.AI) return fail(503, "Translation is not available right now.", "Terjemahan tidak tersedia sekarang.");
    if (await limited(env, request, "translate")) return fail(429, "Too many translations from this connection. Wait a minute.", "Terlalu banyak terjemahan dari sambungan ini. Tunggu seminit.");
    try {
      const out = await env.AI.run("@cf/meta/m2m100-1.2b", { text: c.body, source_lang: from, target_lang: to });
      const text = clean(out && out.translated_text || "").trim().slice(0, 2000);
      if (!text) throw new Error("empty");
      await env.DB.prepare("INSERT OR REPLACE INTO translations (comment_id, lang, body, at) VALUES (?1, ?2, ?3, ?4)").bind(c.id, to, text, now()).run();
      return json({ text, from, to });
    } catch (e) { return fail(503, "Translation is not available right now. Try again later.", "Terjemahan tidak tersedia sekarang. Cuba lagi nanti."); }
  }

  // Report a comment to the maintainer: signed in, once per comment, not the own one.
  if ((m = path.match(/^comments\/(\d+)\/report$/)) && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return fail(401, "Sign in to report a comment.", "Log masuk untuk melaporkan ulasan.");
    const c = await env.DB.prepare("SELECT c.id, c.user_id, c.body, p.slug FROM comments c JOIN posts p ON p.id=c.post_id WHERE c.id=?1 AND c.deleted=0").bind(parseInt(m[1], 10)).first();
    if (!c) return fail(404, "This comment does not exist any more.", "Ulasan ini tidak wujud lagi.");
    if (c.user_id === u.id) return fail(400, "You cannot report your own comment.", "Anda tidak boleh melaporkan ulasan sendiri.");
    const reason = ["spam", "rude", "offtopic", "false", "other"].includes(body.reason) ? body.reason : null;
    if (!reason) return fail(400, "Choose a reason.", "Pilih sebab.");
    const note = clean(body.note).replace(/\s+/g, " ").trim().slice(0, 300);
    const today = (await env.DB.prepare("SELECT COUNT(*) AS n FROM reports WHERE reporter_id=?1 AND at>?2").bind(u.id, now() - DAY).first()).n;
    if (today >= 20) return fail(429, "You sent many reports today. Thank you; try again tomorrow.", "Anda telah menghantar banyak laporan hari ini. Terima kasih; cuba lagi esok.");
    const r = await env.DB.prepare("INSERT OR IGNORE INTO reports (comment_id, reporter_id, reason, note, at) VALUES (?1, ?2, ?3, ?4, ?5)").bind(c.id, u.id, reason, note || null, now()).run();
    if (r.meta.changes) await log(env, u.id, "report", `#c${c.id} on /p/${c.slug}: ${reason}${note ? " – " + note.slice(0, 100) : ""}`);
    return json({ ok: true, already: !r.meta.changes });
  }

  if ((m = path.match(/^users\/([a-z0-9_]{3,20})$/)) && method === "GET") {
    const p = await profileData(env, m[1]);
    return p ? json(p) : fail(404, "This user does not exist or was deleted.", "Pengguna ini tidak wujud atau telah dipadam.");
  }

  if ((m = path.match(/^comments\/(\d+)\/delete$/)) && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return signedIn(u);
    const r = await env.DB.prepare("UPDATE comments SET deleted=1 WHERE id=?1 AND user_id=?2").bind(parseInt(m[1], 10), u.id).run();
    if (r.meta.changes) await env.DB.prepare("UPDATE reports SET status='closed' WHERE comment_id=?1 AND status='open'").bind(parseInt(m[1], 10)).run();
    if (r.meta.changes) await log(env, u.id, "comment_deleted", `#c${m[1]}`);
    return json({ ok: true });
  }

  // Like or dislike: with an account, or without one (a random number in the cookie cb_anon, kept only as
  // a hash). Readers without an account are limited per connection by the RL binding (nothing is stored).
  if (path === "react" && method === "POST") {
    const u = await currentUser(request, env);
    const kind = body.kind === "comment" ? "comment" : body.kind === "post" ? "post" : null;
    const id = parseInt(body.id, 10), value = parseInt(body.value, 10);
    if (!kind || !(id > 0) || ![1, -1, 0].includes(value)) return fail(400, "Not a reaction.", "Bukan reaksi.");
    const exists = kind === "post"
      ? await env.DB.prepare("SELECT id FROM posts WHERE id=?1 AND published=1").bind(id).first()
      : await env.DB.prepare("SELECT id FROM comments WHERE id=?1 AND deleted=0").bind(id).first();
    if (!exists) return fail(404, "Not found.", "Tidak ditemui.");
    const headers = {};
    if (u) {
      if (value === 0) await env.DB.prepare("DELETE FROM reactions WHERE kind=?1 AND target_id=?2 AND user_id=?3").bind(kind, id, u.id).run();
      else await env.DB.prepare("INSERT INTO reactions (kind, target_id, user_id, value) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(kind, target_id, user_id) DO UPDATE SET value=excluded.value").bind(kind, id, u.id, value).run();
      await log(env, u.id, "react", `${value === 1 ? "like" : value === -1 ? "dislike" : "undo"} ${kind} ${id}`);
    } else {
      let raw = cookieValue(request, ANON);
      if (!raw || !/^[A-Za-z0-9_-]{32}$/.test(raw)) {
        raw = b64url(randomBytes(24));
        headers["set-cookie"] = `${ANON}=${raw}; Path=/; Max-Age=${365 * DAY}; HttpOnly; Secure; SameSite=Strict`;
      }
      const anon = await sha256(`${env.PEPPER}:anon:${raw}`), ik = await ipKey(env, request);
      // The like of this browser, or else of this connection (a new browser, or cleared cookies, changes the
      // same like instead of adding one).
      const had = await env.DB.prepare("SELECT anon FROM anon_reactions WHERE kind=?1 AND target_id=?2 AND (anon=?3 OR ip_hash=?4) ORDER BY anon=?3 DESC, at DESC LIMIT 1").bind(kind, id, anon, ik || "-").first();
      const key = had ? had.anon : anon;
      if (value === 0) await env.DB.prepare("DELETE FROM anon_reactions WHERE kind=?1 AND target_id=?2 AND (anon=?3 OR (ip_hash=?4 AND ?4<>'-'))").bind(kind, id, key, ik || "-").run();
      else await env.DB.prepare("INSERT INTO anon_reactions (kind, target_id, anon, value, at, ip_hash) VALUES (?1, ?2, ?3, ?4, ?5, ?6) ON CONFLICT(kind, target_id, anon) DO UPDATE SET value=excluded.value, at=excluded.at, ip_hash=COALESCE(excluded.ip_hash, ip_hash)").bind(kind, id, key, value, now(), ik).run();
      if (had && value !== 0 && had.anon !== anon) headers["x-already"] = "1";
    }
    const c = await env.DB.prepare(`SELECT ${RX(kind, "?1", 1)} AS likes, ${RX(kind, "?1", -1)} AS dislikes`).bind(id).first();
    return json({ likes: c.likes || 0, dislikes: c.dislikes || 0, mine: value || null, already: headers["x-already"] === "1" }, 200, headers);
  }

  if (path.startsWith("admin/")) return adminApi(request, env, path.slice(6), body);
  return fail(404, "Unknown address.", "Alamat tidak diketahui.");
}

// The own picture of an account: PNG, JPEG, or WebP of at most 500 KB.
async function avatarUpload(request, env) {
  const u = await currentUser(request, env);
  if (!u) return signedIn(u);
  if (now() - (u.last_avatar || 0) < 30) return fail(429, "Wait a moment before the next picture.", "Tunggu sebentar sebelum gambar seterusnya.");
  const len = parseInt(request.headers.get("content-length") || "0", 10);
  if (len > 600 * 1024) return fail(413, "The picture is larger than 500 KB.", "Gambar lebih besar daripada 500 KB.");
  const form = await request.formData().catch(() => null);
  const file = form && form.get("file");
  if (!file || typeof file === "string") return fail(400, "No picture.", "Tiada gambar.");
  if (file.size > 500 * 1024) return fail(413, "The picture is larger than 500 KB.", "Gambar lebih besar daripada 500 KB.");
  const head = new Uint8Array(await file.slice(0, 12).arrayBuffer());
  let type = null, ext = null;
  if (head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47) { type = "image/png"; ext = "png"; }
  else if (head[0] === 0xff && head[1] === 0xd8 && head[2] === 0xff) { type = "image/jpeg"; ext = "jpg"; }
  else if (head[0] === 0x52 && head[1] === 0x49 && head[2] === 0x46 && head[3] === 0x46 && head[8] === 0x57 && head[9] === 0x45 && head[10] === 0x42 && head[11] === 0x50) { type = "image/webp"; ext = "webp"; }
  if (!type) return fail(400, "PNG, JPEG, or WebP only.", "PNG, JPEG atau WebP sahaja.");
  const key = `av/${u.id}-${b64url(randomBytes(6))}.${ext}`;
  await env.IMG.put(key, await file.arrayBuffer(), { httpMetadata: { contentType: type, cacheControl: "public, max-age=86400" } });
  if (u.avatar_key) await env.IMG.delete(u.avatar_key).catch(() => {});
  await env.DB.prepare("UPDATE users SET avatar_key=?1, last_avatar=?2 WHERE id=?3").bind(key, now(), u.id).run();
  await log(env, u.id, "picture", `${Math.round(file.size / 1024)} KB ${ext}`);
  return json({ avatar_url: `/${key}` });
}

// ---- the maintainer (Cloudflare Access) ----------------------------------------------------------------
function b64urlDecode(s) {
  s = s.replace(/-/g, "+").replace(/_/g, "/");
  const bin = atob(s + "===".slice((s.length + 3) % 4));
  return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function accessEmail(request, env) {
  const jwt = request.headers.get("cf-access-jwt-assertion");
  if (!jwt || !env.ACCESS_AUD) return null;
  const [h, p, s] = jwt.split(".");
  if (!h || !p || !s) return null;
  let header, payload;
  try { header = JSON.parse(new TextDecoder().decode(b64urlDecode(h))); payload = JSON.parse(new TextDecoder().decode(b64urlDecode(p))); } catch (e) { return null; }
  const aud = Array.isArray(payload.aud) ? payload.aud : [payload.aud];
  if (!aud.includes(env.ACCESS_AUD) || payload.iss !== `https://${TEAM}` || !(payload.exp > now())) return null;
  const certs = await fetch(`https://${TEAM}/cdn-cgi/access/certs`, { cf: { cacheTtl: 3600 } }).then((r) => r.json());
  const jwk = (certs.keys || []).find((k) => k.kid === header.kid);
  if (!jwk) return null;
  const key = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
  const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64urlDecode(s), new TextEncoder().encode(`${h}.${p}`));
  return ok ? (payload.email || "maintainer") : null;
}
function slugify(s) {
  return String(s || "").toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9.]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 80);
}
async function adminApi(request, env, path, body) {
  let m2;
  const who = await accessEmail(request, env);
  if (!who) return fail(403, "Only the maintainer can do this.", "Hanya penyelenggara boleh melakukan ini.");
  const method = request.method;
  const url = new URL(request.url);
  let m;
  if (path === "overview" && method === "GET") {
    const t0 = now();
    const c = await env.DB.prepare(`SELECT (SELECT COUNT(*) FROM users) AS users, (SELECT COUNT(*) FROM users WHERE last_seen>?1) AS active_week,
      (SELECT COUNT(*) FROM users WHERE created_at>?1) AS new_week, (SELECT COUNT(*) FROM users WHERE blocked_until>?2) AS blocked,
      (SELECT COUNT(*) FROM comments WHERE deleted=0) AS comments, (SELECT COUNT(*) FROM comments WHERE created_at>?3 AND deleted=0) AS comments_day,
      (SELECT COUNT(*) FROM posts WHERE published=1) AS posts, (SELECT COUNT(*) FROM posts WHERE published=0) AS drafts,
      (SELECT COUNT(*) FROM reactions) + (SELECT COUNT(*) FROM anon_reactions) AS reactions, (SELECT COUNT(*) FROM reports WHERE status='open') AS reports, (SELECT COUNT(*) FROM events WHERE kind='rude' AND at>?1) AS rude_week`).bind(t0 - 7 * DAY, t0, t0 - DAY).first();
    const recent = (await env.DB.prepare("SELECT e.kind, e.detail, e.at, e.user_id, u.username FROM events e LEFT JOIN users u ON u.id=e.user_id ORDER BY e.id DESC LIMIT 40").all()).results;
    return json({ counts: c, recent, now: t0 });
  }
  if (path === "posts" && method === "GET") return json({ posts: (await env.DB.prepare("SELECT * FROM posts ORDER BY created_at DESC").all()).results });
  if (path === "posts" && method === "POST") {
    const p = body || {};
    const title = String(p.title_en || "").trim();
    if (!title) return fail(400, "The post needs a title.", "Hantaran perlukan tajuk.");
    if (!String(p.body_en || "").trim()) return fail(400, "The post needs a text.", "Hantaran perlukan teks.");
    const slug = slugify(p.slug || title) || `post-${now()}`;
    // The date and time of the post: a number (seconds), as sent by the editor; empty: now.
    const created = typeof p.created_at === "number" && p.created_at > 1e9 ? Math.floor(p.created_at)
      : p.created_at && /T\d\d:\d\d/.test(String(p.created_at)) ? Math.floor(new Date(p.created_at).getTime() / 1000) || now() : now();
    const f = ["title_en", "title_ms", "summary_en", "summary_ms", "body_en", "body_ms", "cover"].map((k) => (p[k] == null || p[k] === "" ? null : String(p[k])));
    const format = p.format === "html" ? "html" : "md";
    if (p.id) {
      await env.DB.prepare(`UPDATE posts SET slug=?1, title_en=?2, title_ms=?3, summary_en=?4, summary_ms=?5, body_en=?6, body_ms=?7, cover=?8,
          published=?9, created_at=?10, updated_at=?11, format=?12 WHERE id=?13`).bind(slug, ...f, p.published ? 1 : 0, created, now(), format, p.id).run();
      return json({ id: p.id, slug });
    }
    const dup = await env.DB.prepare("SELECT id FROM posts WHERE slug=?1").bind(slug).first();
    if (dup) return fail(409, "A post with this address exists already.", "Hantaran dengan alamat ini sudah wujud.");
    const r = await env.DB.prepare(`INSERT INTO posts (slug, title_en, title_ms, summary_en, summary_ms, body_en, body_ms, cover, published, created_at, updated_at, format)
        VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12)`).bind(slug, ...f, p.published ? 1 : 0, created, now(), format).run();
    return json({ id: r.meta.last_row_id, slug });
  }
  if ((m = path.match(/^posts\/(\d+)\/delete$/)) && method === "POST") {
    const id = parseInt(m[1], 10);
    await env.DB.batch([
      env.DB.prepare("DELETE FROM reactions WHERE kind='comment' AND target_id IN (SELECT id FROM comments WHERE post_id=?1)").bind(id),
      env.DB.prepare("DELETE FROM anon_reactions WHERE kind='comment' AND target_id IN (SELECT id FROM comments WHERE post_id=?1)").bind(id),
      env.DB.prepare("DELETE FROM comments WHERE post_id=?1").bind(id),
      env.DB.prepare("DELETE FROM reactions WHERE kind='post' AND target_id=?1").bind(id),
      env.DB.prepare("DELETE FROM anon_reactions WHERE kind='post' AND target_id=?1").bind(id),
      env.DB.prepare("DELETE FROM posts WHERE id=?1").bind(id),
    ]);
    return json({ ok: true });
  }
  if (path === "preview" && method === "POST") return json({ html: bodyHTML({ format: body.format === "html" ? "html" : "md", body_en: body.text || "" }) });
  if ((m2 = path.match(/^comments\/(\d+)\/reply$/)) && method === "POST") {
    const c = await env.DB.prepare("SELECT id, parent_id, post_id FROM comments WHERE id=?1 AND deleted=0").bind(parseInt(m2[1], 10)).first();
    if (!c) return fail(404, "This comment does not exist any more.", "Ulasan ini tidak wujud lagi.");
    const text = clean(body.body).replace(/\r\n?/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
    if (text.length < 2 || text.length > 2000) return fail(400, "A reply has 2 to 2000 characters.", "Balasan mempunyai 2 hingga 2000 aksara.");
    const r = await env.DB.prepare("INSERT INTO comments (post_id, user_id, body, created_at, parent_id, country, lang, is_admin) VALUES (?1, 0, ?2, ?3, ?4, NULL, ?5, 1)")
      .bind(c.post_id, text, now(), c.parent_id || c.id, langOf(text)).run();
    return json({ id: r.meta.last_row_id });
  }
  if (path === "comments" && method === "GET") {
    const rows = (await env.DB.prepare(`SELECT c.id, c.body, c.created_at, c.deleted, c.post_id, c.parent_id, c.is_admin, c.country, p.slug, u.id AS user_id, u.username, u.display_name, u.ip
        FROM comments c LEFT JOIN users u ON u.id=c.user_id JOIN posts p ON p.id=c.post_id ORDER BY c.created_at DESC LIMIT 300`).all()).results;
    return json({ comments: rows, now: now() });
  }
  if ((m = path.match(/^comments\/(\d+)\/delete$/)) && method === "POST") {
    await env.DB.prepare("UPDATE comments SET deleted=1 WHERE id=?1").bind(parseInt(m[1], 10)).run();
    await env.DB.prepare("UPDATE reports SET status='removed' WHERE comment_id=?1 AND status='open'").bind(parseInt(m[1], 10)).run();
    return json({ ok: true });
  }
  if (path === "reports" && method === "GET") {
    const rows = (await env.DB.prepare(`SELECT r.id, r.reason, r.note, r.at, r.status, r.comment_id, c.body, c.deleted, c.created_at AS comment_at, p.slug,
        a.id AS author_id, a.username AS author, r.reporter_id, b.username AS reporter,
        (SELECT COUNT(*) FROM reports x WHERE x.comment_id=r.comment_id) AS times
      FROM reports r JOIN comments c ON c.id=r.comment_id JOIN posts p ON p.id=c.post_id LEFT JOIN users a ON a.id=c.user_id LEFT JOIN users b ON b.id=r.reporter_id
      ORDER BY (r.status='open') DESC, r.at DESC LIMIT 300`).all()).results;
    return json({ reports: rows, now: now() });
  }
  if ((m = path.match(/^reports\/(\d+)\/(dismiss|remove)$/)) && method === "POST") {
    const r = await env.DB.prepare("SELECT * FROM reports WHERE id=?1").bind(parseInt(m[1], 10)).first();
    if (!r) return fail(404, "No such report.", "Tiada laporan ini.");
    if (m[2] === "remove") await env.DB.prepare("UPDATE comments SET deleted=1 WHERE id=?1").bind(r.comment_id).run();
    await env.DB.prepare("UPDATE reports SET status=?1 WHERE comment_id=?2 AND status='open'").bind(m[2] === "remove" ? "removed" : "dismissed", r.comment_id).run();
    return json({ ok: true });
  }
  if (path === "users" && method === "GET") {
    const q = (url.searchParams.get("q") || "").trim().toLowerCase().slice(0, 40);
    const rows = (await env.DB.prepare(`SELECT u.id, u.username, u.display_name, u.avatar, u.avatar_key, u.hue, u.email, u.ip, u.country, u.created_at, u.last_seen, u.blocked_until, u.strikes,
        (u.pass_hash IS NOT NULL) AS has_password,
        (SELECT COUNT(*) FROM comments c WHERE c.user_id=u.id AND c.deleted=0) AS comments,
        (SELECT COUNT(*) FROM reactions r WHERE r.user_id=u.id) AS reactions,
        (SELECT COUNT(*) FROM sessions s WHERE s.user_id=u.id AND s.expires>?2) AS sessions
      FROM users u WHERE (?1='' OR u.username LIKE '%' || ?1 || '%' OR lower(u.display_name) LIKE '%' || ?1 || '%' OR u.email LIKE '%' || ?1 || '%' OR u.ip LIKE ?1 || '%') ORDER BY u.last_seen DESC LIMIT 500`).bind(q, now()).all()).results;
    return json({ users: rows, now: now() });
  }
  if ((m = path.match(/^users\/(\d+)$/)) && method === "GET") {
    const id = parseInt(m[1], 10);
    const u = await env.DB.prepare(`SELECT id, username, display_name, avatar, avatar_key, hue, email, ip, country, reg_ip, reg_country, bio, gender, created_at, last_seen, blocked_until, strikes, last_strike, terms_at,
        (pass_hash IS NOT NULL) AS has_password, fails, last_fail FROM users WHERE id=?1`).bind(id).first();
    if (!u) return fail(404, "No such account.", "Tiada akaun ini.");
    const events = (await env.DB.prepare("SELECT kind, detail, at FROM events WHERE user_id=?1 ORDER BY id DESC LIMIT 300").bind(id).all()).results;
    const comments = (await env.DB.prepare("SELECT c.id, c.body, c.created_at, c.deleted, p.slug FROM comments c JOIN posts p ON p.id=c.post_id WHERE c.user_id=?1 ORDER BY c.created_at DESC LIMIT 200").bind(id).all()).results;
    const reactions = (await env.DB.prepare("SELECT kind, target_id, value FROM reactions WHERE user_id=?1 ORDER BY rowid DESC LIMIT 200").bind(id).all()).results;
    const sessions = (await env.DB.prepare("SELECT COUNT(*) AS n FROM sessions WHERE user_id=?1 AND expires>?2").bind(id, now()).first()).n;
    return json({ user: u, events, comments, reactions, sessions, now: now() });
  }
  if ((m = path.match(/^users\/(\d+)\/(block|signout|picture|rename|delete)$/)) && method === "POST") {
    const id = parseInt(m[1], 10), act = m[2];
    const u = await env.DB.prepare("SELECT * FROM users WHERE id=?1").bind(id).first();
    if (!u) return fail(404, "No such account.", "Tiada akaun ini.");
    if (act === "block") {
      const days = Math.max(0, Math.min(3650, parseInt(body.days, 10) || 0));
      await env.DB.prepare("UPDATE users SET blocked_until=?1 WHERE id=?2").bind(days ? now() + days * DAY : 0, id).run();
      await log(env, id, days ? "blocked_by_admin" : "unblocked_by_admin", days ? `${days} days` : null);
    } else if (act === "signout") {
      await env.DB.prepare("DELETE FROM sessions WHERE user_id=?1").bind(id).run();
      await log(env, id, "signed_out_by_admin", null);
    } else if (act === "picture") {
      if (u.avatar_key) await env.IMG.delete(u.avatar_key).catch(() => {});
      await env.DB.prepare("UPDATE users SET avatar_key=NULL WHERE id=?1").bind(id).run();
      await log(env, id, "picture_removed_by_admin", null);
    } else if (act === "rename") {
      await env.DB.prepare("UPDATE users SET display_name=username, bio=NULL WHERE id=?1").bind(id).run();
      await log(env, id, "name_reset_by_admin", u.display_name);
    } else if (act === "delete") {
      await deleteUser(env, id, body.comments === "delete");
    }
    return json({ ok: true });
  }
  return fail(404, "Unknown address.", "Alamat tidak diketahui.");
}
async function upload(request, env) {
  if (!(await accessEmail(request, env))) return fail(403, "Only the maintainer can do this.", "Hanya penyelenggara boleh melakukan ini.");
  const form = await request.formData().catch(() => null);
  const file = form && form.get("file");
  if (!file || typeof file === "string") return fail(400, "No picture.", "Tiada gambar.");
  const types = { "image/png": "png", "image/jpeg": "jpg", "image/webp": "webp", "image/gif": "gif" };
  const ext = types[file.type];
  if (!ext) return fail(400, "PNG, JPEG, WebP, or GIF only.", "PNG, JPEG, WebP atau GIF sahaja.");
  if (file.size > 10 * 1024 * 1024) return fail(400, "A picture has at most 10 MB.", "Gambar paling besar 10 MB.");
  const key = `img/${new Date().toISOString().slice(0, 10)}-${b64url(randomBytes(6))}.${ext}`;
  await env.IMG.put(key, file.stream(), { httpMetadata: { contentType: file.type, cacheControl: "public, max-age=31536000, immutable" } });
  return json({ url: `/${key}` });
}

// ---- every day: accounts not used for 30 days, old sessions, and the activity older than 90 days --------
async function daily(env) {
  const t0 = now();
  const old = (await env.DB.prepare("SELECT id FROM users WHERE MAX(COALESCE(last_seen, 0), created_at) < ?1 LIMIT 500").bind(t0 - 30 * DAY).all()).results;
  for (const u of old) await deleteUser(env, u.id, false);
  await env.DB.batch([
    env.DB.prepare("DELETE FROM sessions WHERE expires<?1").bind(t0),
    env.DB.prepare("DELETE FROM events WHERE at<?1").bind(t0 - 90 * DAY),
    env.DB.prepare("DELETE FROM signups WHERE at<?1").bind(t0 - 60 * DAY),
    env.DB.prepare("DELETE FROM translations WHERE comment_id IN (SELECT id FROM comments WHERE deleted=1)"),
  ]);
  return old.length;
}

// ---- requests ------------------------------------------------------------------------------------
async function assetProxy(request, url, ctx) {
  const r = await fetch(SITE + url.pathname + url.search, { cf: { cacheTtl: 86400, cacheEverything: true } });
  const h = new Headers(r.headers);
  h.delete("set-cookie");
  return new Response(r.body, { status: r.status, headers: h });
}
function staticFile(text, type) {
  return new Response(text, { headers: { "content-type": type, "cache-control": "public, max-age=604800", ...SECURITY } });
}
async function r2File(env, key, ctx) {
  const obj = await env.IMG.get(key);
  if (!obj) return null;
  const h = new Headers();
  obj.writeHttpMetadata(h);
  h.set("etag", obj.httpEtag);
  h.set("x-content-type-options", "nosniff");
  h.set("content-security-policy", "default-src 'none'; img-src 'self'; style-src 'unsafe-inline'");
  return new Response(obj.body, { headers: h });
}

export default {
  async fetch(request, env, ctx) {
    const res = await handle(request, env, ctx);
    // The country of the visitor (two letters from Cloudflare; nothing is kept): the page chooses
    // English, Malay, or Chinese with it until the visitor chooses a language.
    if (!(res.headers.get("content-type") || "").startsWith("text/html")) return res;
    const cc = countryOf(request);
    return new HTMLRewriter().on("html", { element(e) { e.setAttribute("data-cc", cc || ""); } }).transform(res);
  },
  async scheduled(event, env, ctx) {
    ctx.waitUntil(daily(env));
  },
};

async function handle(request, env, ctx) {
  {
    const url = new URL(request.url);
    const path = url.pathname;
    if (url.hostname !== "blog.choutes.com" && !url.hostname.endsWith(".workers.dev")) return Response.redirect(HOST + path + url.search, 301);
    try {
      if (path.startsWith("/api/")) {
        if (path === "/api/admin/upload" && request.method === "POST") return sameOrigin(request) ? upload(request, env) : fail(403, "Not allowed.", "Tidak dibenarkan.");
        return await api(request, env, ctx, path.slice(5));
      }
      if (request.method !== "GET" && request.method !== "HEAD") return new Response("405 Method Not Allowed\n", { status: 405 });
      if (path === "/" || path === "/index.html") return listPage(request, env, ctx);
      let m = path.match(/^\/p\/([a-z0-9.-]{1,100})\/?$/);
      if (m) return postPage(env, ctx, m[1]);
      if (path === "/account") return accountPage(ctx, env.TURNSTILE_SITE);
      if ((m = path.match(/^\/u\/([a-z0-9_]{3,20})\/?$/))) return profilePage(env, ctx, m[1]);
      if (path === "/admin" || path === "/admin/") return adminPage(ctx);
      if (path === "/feed.xml") return feed(request, env, ctx);
      if (path === `/static/blog.js`) return staticFile(CLIENT_JS, "text/javascript; charset=utf-8");
      if (path === `/static/admin.js`) return staticFile(ADMIN_JS, "text/javascript; charset=utf-8");
      if (path === `/static/blog.css`) return staticFile(BLOG_CSS, "text/css; charset=utf-8");
      if (path.startsWith("/assets/") || path === "/favicon.ico") return assetProxy(request, url, ctx);
      if ((m = path.match(/^\/((?:img|av)\/[A-Za-z0-9._-]+)$/))) return (await r2File(env, m[1], ctx)) || notFound(ctx);
      if (path === "/robots.txt") return new Response("User-agent: *\nDisallow: /admin\nDisallow: /api/\nDisallow: /account\n", { headers: { "content-type": "text/plain" } });
      return notFound(ctx);
    } catch (e) {
      return new Response("The news cannot be shown right now. Try again in a moment.\n", { status: 503, headers: { "content-type": "text/plain; charset=utf-8" } });
    }
  }
}
