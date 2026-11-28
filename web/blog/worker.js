// blog.choutes.com: News & Updates of Choutes Project (Worker choutes-blog).
//   Posts: written by the maintainer on /admin (Cloudflare Access: only the maintainer can open it),
//   with pictures (R2 bucket choutes-blog), in English and Malay.
//   Readers: an account is a username and a token (no e-mail, no password). The token is shown once
//   when the account is made; without it the account cannot be used again. Signed-in readers can
//   comment, and like or dislike posts and comments. A rude comment is not posted and blocks comments
//   for 7 days; doing it again within a year blocks comments for a year.
//   The design (header, footer, styles) is the one of choutes.com: /blog-shell.html of choutes.com,
//   and /assets/* from choutes.com through this Worker.
// Bindings: DB (D1 choutes-blog), IMG (R2 choutes-blog), PEPPER (secret), TURNSTILE_SECRET (secret),
// TURNSTILE_SITE, ACCESS_AUD.
const CLIENT_JS = "/* blog.choutes.com: comments, likes and dislikes, and the account page. */\n(function () {\n  \"use strict\";\n  var root = document.documentElement;\n  function ms() { return root.getAttribute(\"lang\") === \"ms\"; }\n  function both(en, m) { return '<span lang=\"en\">' + en + '</span><span lang=\"ms\">' + m + \"</span>\"; }\n  function esc(s) { return String(s == null ? \"\" : s).replace(/[&<>\"']/g, function (c) { return { \"&\": \"&amp;\", \"<\": \"&lt;\", \">\": \"&gt;\", '\"': \"&quot;\", \"'\": \"&#39;\" }[c]; }); }\n  function api(path, body) {\n    return fetch(\"/api/\" + path, body === undefined ? { credentials: \"same-origin\" } : {\n      method: \"POST\", credentials: \"same-origin\", headers: { \"content-type\": \"application/json\" }, body: JSON.stringify(body)\n    }).then(function (r) {\n      return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) { var e = new Error(d.error || r.status); e.data = d; throw e; } return d; });\n    });\n  }\n  function errText(e) { var d = e.data || {}; return d.error ? both(esc(d.error), esc(d.error_ms || d.error)) : both(\"Something went wrong. Try again.\", \"Sesuatu tidak kena. Cuba lagi.\"); }\n  function when(sec) {\n    var d = new Date(sec * 1000), diff = Date.now() / 1000 - sec;\n    if (diff < 60) return both(\"just now\", \"baru sahaja\");\n    if (diff < 3600) { var mi = Math.floor(diff / 60); return both(mi + \" min ago\", mi + \" min lalu\"); }\n    if (diff < 86400) { var h = Math.floor(diff / 3600); return both(h + \" h ago\", h + \" jam lalu\"); }\n    return both(esc(d.toLocaleDateString(\"en-GB\", { day: \"numeric\", month: \"short\", year: \"numeric\" })), esc(d.toLocaleDateString(\"ms-MY\", { day: \"numeric\", month: \"short\", year: \"numeric\" })));\n  }\n  function avatar(a, size) {\n    var p = String(a || \"stand-violet\").split(\"-\");\n    return '<span class=\"bl-av bl-av-' + esc(p[1] || \"violet\") + '\" style=\"width:' + size + \"px;height:\" + size + 'px\"><img src=\"/assets/img/mascot-' + esc(p[0] || \"stand\") + '.svg\" alt=\"\"></span>';\n  }\n  var UP = '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7\"/></svg>';\n  var DOWN = '<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M17 13V4h3v9zM17 13l-4 8a2 2 0 01-2-2v-4H5.5a2 2 0 01-2-2.3l1.2-7A2 2 0 016.7 4H17\"/></svg>';\n  var me = null;\n\n  function reactBar(kind, id, likes, dislikes, mine) {\n    return '<div class=\"bl-rx\" data-kind=\"' + kind + '\" data-id=\"' + id + '\">' +\n      '<button type=\"button\" class=\"bl-rx-btn' + (mine === 1 ? \" on\" : \"\") + '\" data-v=\"1\" aria-pressed=\"' + (mine === 1) + '\" title=\"Like\">' + UP + \"<b>\" + (likes || 0) + \"</b></button>\" +\n      '<button type=\"button\" class=\"bl-rx-btn' + (mine === -1 ? \" on\" : \"\") + '\" data-v=\"-1\" aria-pressed=\"' + (mine === -1) + '\" title=\"Dislike\">' + DOWN + \"<b>\" + (dislikes || 0) + \"</b></button></div>\";\n  }\n  document.addEventListener(\"click\", function (e) {\n    var b = e.target.closest(\".bl-rx-btn\");\n    if (!b) return;\n    var bar = b.closest(\".bl-rx\");\n    if (!me) { location.href = \"/account?next=\" + encodeURIComponent(location.pathname + \"#comments\"); return; }\n    var v = parseInt(b.getAttribute(\"data-v\"), 10);\n    if (b.classList.contains(\"on\")) v = 0;\n    api(\"react\", { kind: bar.getAttribute(\"data-kind\"), id: parseInt(bar.getAttribute(\"data-id\"), 10), value: v }).then(function (d) {\n      bar.outerHTML = reactBar(bar.getAttribute(\"data-kind\"), bar.getAttribute(\"data-id\"), d.likes, d.dislikes, d.mine);\n    }).catch(function () {});\n  });\n\n  // ---- a post: reactions and comments ----\n  var box = document.querySelector(\".bl-comments\");\n  if (box) {\n    var postId = box.getAttribute(\"data-post\");\n    var list = box.querySelector(\".bl-comment-list\"), form = box.querySelector(\".bl-comment-form\");\n    var rx = document.querySelector(\".bl-react\");\n    function load() {\n      api(\"posts/\" + postId + \"/comments\").then(function (d) {\n        me = d.user;\n        if (rx) rx.innerHTML = '<span class=\"bl-rx-label\">' + both(\"Was this helpful?\", \"Adakah ini membantu?\") + \"</span>\" + reactBar(\"post\", postId, d.post.likes, d.post.dislikes, d.post.mine);\n        drawForm();\n        list.innerHTML = d.comments.length ? d.comments.map(function (c) {\n          return '<article class=\"bl-c\" id=\"c' + c.id + '\">' + avatar(c.avatar, 40) + '<div class=\"bl-c-main\"><header><strong>' + esc(c.display_name) + \"</strong>\" +\n            (c.display_name !== c.username ? ' <span class=\"bl-muted\">@' + esc(c.username) + \"</span>\" : \"\") + ' <span class=\"bl-muted\">\u00b7 ' + when(c.created_at) + \"</span></header>\" +\n            '<p class=\"bl-c-text\">' + esc(c.body).replace(/\\n/g, \"<br>\") + \"</p><footer>\" + reactBar(\"comment\", c.id, c.likes, c.dislikes, c.mine) +\n            (c.own ? '<button type=\"button\" class=\"linklike bl-c-del\" data-id=\"' + c.id + '\">' + both(\"Delete\", \"Padam\") + \"</button>\" : \"\") + \"</footer></div></article>\";\n        }).join(\"\") : '<p class=\"bl-muted\">' + both(\"No comments yet.\", \"Belum ada ulasan.\") + \"</p>\";\n      }).catch(function () { list.innerHTML = '<p class=\"bl-muted\">' + both(\"The comments cannot be loaded right now.\", \"Ulasan tidak dapat dimuatkan sekarang.\") + \"</p>\"; });\n    }\n    function drawForm() {\n      if (!me) {\n        form.innerHTML = '<p class=\"bl-note\">' + both(\"Sign in to comment, and to like or dislike.\", \"Log masuk untuk mengulas, dan untuk suka atau tidak suka.\") +\n          ' <a href=\"/account?next=' + encodeURIComponent(location.pathname + \"#comments\") + '\">' + both(\"Sign in or create an account\", \"Log masuk atau buat akaun\") + \"</a></p>\";\n        return;\n      }\n      if (me.blocked_until) {\n        var d = new Date(me.blocked_until * 1000).toISOString().slice(0, 10);\n        form.innerHTML = '<p class=\"bl-note bl-warn\">' + both(\"You cannot comment until \" + d + \".\", \"Anda tidak boleh mengulas sehingga \" + d + \".\") + \"</p>\";\n        return;\n      }\n      if (form.querySelector(\"textarea\")) return;\n      form.innerHTML = '<div class=\"bl-c-new\">' + avatar(me.avatar, 40) + '<form><textarea maxlength=\"1000\" rows=\"3\" required placeholder=\"Write a comment\" data-placeholder-en=\"Write a comment\" data-placeholder-ms=\"Tulis ulasan\"></textarea>' +\n        '<div class=\"bl-c-actions\"><span class=\"bl-muted bl-count\">0 / 1000</span><button class=\"btn btn-light btn-small\" type=\"submit\">' + both(\"Comment\", \"Ulas\") + \"</button></div>\" +\n        '<p class=\"bl-msg\" aria-live=\"polite\"></p></form></div>';\n      var ta = form.querySelector(\"textarea\"), msg = form.querySelector(\".bl-msg\");\n      ta.placeholder = ms() ? \"Tulis ulasan\" : \"Write a comment\";\n      ta.addEventListener(\"input\", function () { form.querySelector(\".bl-count\").textContent = ta.value.length + \" / 1000\"; });\n      form.querySelector(\"form\").addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        msg.innerHTML = \"\";\n        api(\"posts/\" + postId + \"/comments\", { body: ta.value }).then(function () { ta.value = \"\"; form.querySelector(\".bl-count\").textContent = \"0 / 1000\"; load(); })\n          .catch(function (err) { msg.innerHTML = errText(err); if (err.data && err.data.blocked_until) { me.blocked_until = err.data.blocked_until; drawForm(); } });\n      });\n    }\n    list.addEventListener(\"click\", function (e) {\n      var b = e.target.closest(\".bl-c-del\");\n      if (b && confirmDelete(b)) api(\"comments/\" + b.getAttribute(\"data-id\") + \"/delete\", {}).then(load);\n    });\n    function confirmDelete(b) {\n      if (b.getAttribute(\"data-sure\")) return true;\n      b.setAttribute(\"data-sure\", \"1\");\n      b.innerHTML = both(\"Delete for good?\", \"Padam terus?\");\n      return false;\n    }\n    load();\n  }\n\n  // ---- the account page ----\n  var acc = document.getElementById(\"bl-account\");\n  if (acc) {\n    var next = new URLSearchParams(location.search).get(\"next\");\n    if (!next || next.charAt(0) !== \"/\" || next.charAt(1) === \"/\") next = \"/\";\n    var site = acc.getAttribute(\"data-turnstile\"), widget = null;\n    function signedOut() {\n      acc.innerHTML = '<div class=\"bl-acc-grid\">' +\n        '<form class=\"bl-panel\" id=\"bl-login\"><h2>' + both(\"Sign in\", \"Log masuk\") + \"</h2>\" +\n        '<label>' + both(\"Username\", \"Nama pengguna\") + '<input name=\"username\" autocomplete=\"username\" required maxlength=\"20\"></label>' +\n        '<label>' + both(\"Token\", \"Token\") + '<input name=\"token\" autocomplete=\"current-password\" required spellcheck=\"false\" placeholder=\"XXXX-XXXX-\u2026\"></label>' +\n        '<button class=\"btn btn-light\" type=\"submit\">' + both(\"Sign in\", \"Log masuk\") + '</button><p class=\"bl-msg\" aria-live=\"polite\"></p></form>' +\n        '<form class=\"bl-panel\" id=\"bl-register\"><h2>' + both(\"Create an account\", \"Buat akaun\") + \"</h2>\" +\n        '<label>' + both(\"Username\", \"Nama pengguna\") + '<input name=\"username\" autocomplete=\"username\" required maxlength=\"20\" pattern=\"[a-zA-Z0-9_]{3,20}\"></label>' +\n        '<p class=\"bl-muted small\">' + both(\"3 to 20 letters, digits, or _. It cannot be changed later; your display name can.\", \"3 hingga 20 huruf, digit atau _. Ia tidak boleh ditukar kemudian; nama paparan boleh.\") + \"</p>\" +\n        '<div class=\"bl-ts\"></div><button class=\"btn btn-glass\" type=\"submit\">' + both(\"Create account\", \"Buat akaun\") + '</button><p class=\"bl-msg\" aria-live=\"polite\"></p></form></div>';\n      var login = acc.querySelector(\"#bl-login\"), reg = acc.querySelector(\"#bl-register\");\n      login.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        var m = login.querySelector(\".bl-msg\"); m.innerHTML = \"\";\n        api(\"login\", { username: login.username.value, token: login.token.value }).then(function () { location.href = next; }).catch(function (err) { m.innerHTML = errText(err); });\n      });\n      function renderTs() {\n        if (!site || widget !== null || !window.turnstile) return;\n        widget = window.turnstile.render(reg.querySelector(\".bl-ts\"), { sitekey: site, theme: root.getAttribute(\"data-theme\") === \"light\" ? \"light\" : \"dark\", language: ms() ? \"ms\" : \"en\" });\n      }\n      var tries = 0, wait = setInterval(function () { if (window.turnstile || ++tries > 50) { clearInterval(wait); renderTs(); } }, 200);\n      reg.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        var m = reg.querySelector(\".bl-msg\"); m.innerHTML = \"\";\n        var ts = site && window.turnstile && widget !== null ? window.turnstile.getResponse(widget) : \"\";\n        api(\"register\", { username: reg.username.value, turnstile: ts }).then(function (d) { showToken(d.username, d.token); })\n          .catch(function (err) { m.innerHTML = errText(err); if (window.turnstile && widget !== null) window.turnstile.reset(widget); });\n      });\n    }\n    function showToken(username, token) {\n      acc.innerHTML = '<div class=\"bl-panel bl-token\"><h2>' + both(\"Your account is ready\", \"Akaun anda sudah sedia\") + \"</h2>\" +\n        '<p>' + both(\"Username:\", \"Nama pengguna:\") + \" <strong>\" + esc(username) + \"</strong></p>\" +\n        '<p class=\"bl-warn\">' + both(\"This is your token. Write it down or keep it in a password manager now: it is shown only this once. Without it you can never sign in to this account again, and nobody can send it to you.\",\n          \"Ini token anda. Tulis atau simpan dalam pengurus kata laluan sekarang: ia ditunjukkan sekali ini sahaja. Tanpanya anda tidak boleh log masuk ke akaun ini lagi, dan tiada sesiapa boleh menghantarnya kepada anda.\") + \"</p>\" +\n        '<div class=\"pk-code bl-tok\"><code>' + esc(token) + '</code><button type=\"button\" class=\"copy\" data-copy=\"' + esc(token) + '\">' + both(\"Copy\", \"Salin\") + \"</button></div>\" +\n        '<label class=\"bl-check\"><input type=\"checkbox\" id=\"bl-saved\"> ' + both(\"I have saved my token.\", \"Saya sudah menyimpan token saya.\") + \"</label>\" +\n        '<button class=\"btn btn-light\" type=\"button\" id=\"bl-continue\" disabled>' + both(\"Continue\", \"Teruskan\") + \"</button></div>\";\n      var c = acc.querySelector(\"#bl-continue\");\n      acc.querySelector(\"#bl-saved\").addEventListener(\"change\", function (e) { c.disabled = !e.target.checked; });\n      acc.querySelector(\".copy\").addEventListener(\"click\", function (e) {\n        var t = e.currentTarget;\n        if (navigator.clipboard) navigator.clipboard.writeText(t.getAttribute(\"data-copy\")).then(function () { t.innerHTML = both(\"Copied\", \"Disalin\"); });\n      });\n      c.addEventListener(\"click\", function () { api(\"me\").then(function (d) { me = d.user; signedIn(d.avatars); }); });\n    }\n    function signedIn(av) {\n      var opts = \"\";\n      av.poses.forEach(function (p) { av.colours.forEach(function (c) {\n        var v = p + \"-\" + c;\n        opts += '<label class=\"bl-av-opt\"><input type=\"radio\" name=\"avatar\" value=\"' + v + '\"' + (me.avatar === v ? \" checked\" : \"\") + \">\" + avatar(v, 48) + \"</label>\";\n      }); });\n      acc.innerHTML = '<form class=\"bl-panel\" id=\"bl-profile\"><div class=\"bl-me\">' + avatar(me.avatar, 56) + \"<div><strong>\" + esc(me.display_name) + '</strong><span class=\"bl-muted\">@' + esc(me.username) + \"</span></div></div>\" +\n        (me.blocked_until ? '<p class=\"bl-warn\">' + both(\"You cannot comment until \" + new Date(me.blocked_until * 1000).toISOString().slice(0, 10) + \".\", \"Anda tidak boleh mengulas sehingga \" + new Date(me.blocked_until * 1000).toISOString().slice(0, 10) + \".\") + \"</p>\" : \"\") +\n        '<label>' + both(\"Display name\", \"Nama paparan\") + '<input name=\"display_name\" maxlength=\"32\" value=\"' + esc(me.display_name) + '\"></label>' +\n        '<fieldset><legend>' + both(\"Picture\", \"Gambar\") + '</legend><div class=\"bl-av-grid\">' + opts + \"</div></fieldset>\" +\n        '<div class=\"btn-row\"><button class=\"btn btn-light\" type=\"submit\">' + both(\"Save\", \"Simpan\") + '</button><a class=\"btn btn-glass\" href=\"' + esc(next) + '\">' + both(\"Back to the news\", \"Kembali ke berita\") + \"</a></div>\" +\n        '<p class=\"bl-msg\" aria-live=\"polite\"></p>' +\n        '<div class=\"bl-acc-foot\"><button type=\"button\" class=\"linklike\" id=\"bl-logout\">' + both(\"Sign out\", \"Log keluar\") + '</button>' +\n        '<button type=\"button\" class=\"linklike bl-danger\" id=\"bl-delete\">' + both(\"Delete my account\", \"Padam akaun saya\") + \"</button></div></form>\";\n      var f = acc.querySelector(\"#bl-profile\");\n      f.addEventListener(\"submit\", function (e) {\n        e.preventDefault();\n        var m = f.querySelector(\".bl-msg\"); m.innerHTML = \"\";\n        var a = f.querySelector(\"input[name=avatar]:checked\");\n        api(\"profile\", { display_name: f.display_name.value, avatar: a ? a.value : me.avatar }).then(function (d) { me = d.user; signedIn(av); acc.querySelector(\".bl-msg\").innerHTML = both(\"Saved.\", \"Disimpan.\"); })\n          .catch(function (err) { m.innerHTML = errText(err); });\n      });\n      acc.querySelector(\"#bl-logout\").addEventListener(\"click\", function () { api(\"logout\", {}).then(function () { me = null; signedOut(); }); });\n      acc.querySelector(\"#bl-delete\").addEventListener(\"click\", function (e) {\n        var b = e.currentTarget;\n        if (!b.getAttribute(\"data-sure\")) { b.setAttribute(\"data-sure\", \"1\"); b.innerHTML = both(\"Delete the account and all its comments for good?\", \"Padam akaun dan semua ulasannya terus?\"); return; }\n        api(\"account/delete\", {}).then(function () { me = null; signedOut(); });\n      });\n    }\n    api(\"me\").then(function (d) { me = d.user; if (me) signedIn(d.avatars); else signedOut(); }).catch(signedOut);\n  }\n\n  // The account link of the side box shows who is signed in.\n  var link = document.querySelector(\"[data-bl-account]\");\n  if (link && !box) api(\"me\").then(function (d) { if (d.user) link.innerHTML = both(\"Signed in as \", \"Log masuk sebagai \") + esc(d.user.display_name); }).catch(function () {});\n  else if (link) setTimeout(function () { if (me) link.innerHTML = both(\"Signed in as \", \"Log masuk sebagai \") + esc(me.display_name); }, 1500);\n  document.querySelectorAll(\"[data-set-lang]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n    document.querySelectorAll(\"[data-placeholder-en]\").forEach(function (i) { i.placeholder = i.getAttribute(ms() ? \"data-placeholder-ms\" : \"data-placeholder-en\"); });\n  }); });\n})();\n";
const ADMIN_JS = "/* blog.choutes.com/admin: write posts, add pictures, and look after the comments (only the maintainer,\n   through Cloudflare Access). */\n(function () {\n  \"use strict\";\n  var app = document.getElementById(\"bl-admin\");\n  if (!app) return;\n  function esc(s) { return String(s == null ? \"\" : s).replace(/[&<>\"']/g, function (c) { return { \"&\": \"&amp;\", \"<\": \"&lt;\", \">\": \"&gt;\", '\"': \"&quot;\", \"'\": \"&#39;\" }[c]; }); }\n  function api(path, body, raw) {\n    var o = { credentials: \"same-origin\" };\n    if (body !== undefined) { o.method = \"POST\"; if (raw) o.body = body; else { o.headers = { \"content-type\": \"application/json\" }; o.body = JSON.stringify(body); } }\n    return fetch(\"/api/admin/\" + path, o).then(function (r) {\n      return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) throw new Error(d.error || (\"HTTP \" + r.status)); return d; });\n    });\n  }\n  function day(sec) { return new Date(sec * 1000).toISOString().slice(0, 10); }\n  var posts = [];\n\n  function tabs(active) {\n    return '<div class=\"bl-tabs\"><button type=\"button\" data-tab=\"posts\"' + (active === \"posts\" ? ' class=\"on\"' : \"\") + '>Posts</button>' +\n      '<button type=\"button\" data-tab=\"new\"' + (active === \"new\" ? ' class=\"on\"' : \"\") + '>New post</button>' +\n      '<button type=\"button\" data-tab=\"comments\"' + (active === \"comments\" ? ' class=\"on\"' : \"\") + '>Comments and accounts</button>' +\n      '<a class=\"bl-tab-link\" href=\"/\" target=\"_blank\" rel=\"noopener\">Open the blog \u2197</a></div>';\n  }\n  app.addEventListener(\"click\", function (e) {\n    var b = e.target.closest(\"[data-tab]\");\n    if (b) { var k = b.getAttribute(\"data-tab\"); if (k === \"posts\") showPosts(); else if (k === \"new\") edit(null); else showComments(); }\n  });\n\n  function showPosts() {\n    app.innerHTML = tabs(\"posts\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"posts\").then(function (d) {\n      posts = d.posts;\n      app.innerHTML = tabs(\"posts\") + '<div class=\"table-scroll\"><table class=\"req\"><thead><tr><th>Date</th><th>Title</th><th>Address</th><th>State</th><th></th></tr></thead><tbody>' +\n        posts.map(function (p) {\n          return \"<tr><td>\" + day(p.created_at) + \"</td><td>\" + esc(p.title_en) + \"</td><td><a href=\\\"/p/\" + esc(p.slug) + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(p.slug) + \"</a></td><td>\" +\n            (p.published ? \"Published\" : \"<b>Draft</b>\") + '</td><td><button type=\"button\" class=\"btn btn-glass btn-small\" data-edit=\"' + p.id + '\">Edit</button></td></tr>';\n        }).join(\"\") + \"</tbody></table></div>\";\n      app.querySelectorAll(\"[data-edit]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n        edit(posts.filter(function (p) { return String(p.id) === b.getAttribute(\"data-edit\"); })[0]);\n      }); });\n    }).catch(function (e) { app.innerHTML = tabs(\"posts\") + '<p class=\"bl-warn\">' + esc(e.message) + \"</p>\"; });\n  }\n\n  function field(name, label, value, opts) {\n    opts = opts || {};\n    var input = opts.area ? '<textarea name=\"' + name + '\" rows=\"' + (opts.rows || 4) + '\"' + (opts.mono ? ' class=\"mono\"' : \"\") + \">\" + esc(value || \"\") + \"</textarea>\"\n      : '<input name=\"' + name + '\" value=\"' + esc(value || \"\") + '\"' + (opts.type ? ' type=\"' + opts.type + '\"' : \"\") + \">\";\n    return '<label class=\"bl-field' + (opts.wide ? \" wide\" : \"\") + '\"><span>' + label + \"</span>\" + input + (opts.help ? \"<small>\" + opts.help + \"</small>\" : \"\") + \"</label>\";\n  }\n  function edit(p) {\n    p = p || { published: 1, format: \"md\" };\n    var html = p.format === \"html\";\n    app.innerHTML = tabs(p.id ? \"\" : \"new\") + '<form class=\"bl-editor\">' +\n      '<h2>' + (p.id ? \"Edit: \" + esc(p.title_en) : \"New post\") + \"</h2>\" +\n      '<div class=\"bl-grid2\">' + field(\"title_en\", \"Title (English)\", p.title_en) + field(\"title_ms\", \"Title (Malay, optional)\", p.title_ms) +\n      field(\"summary_en\", \"Summary (English)\", p.summary_en, { help: \"One or two sentences for the list of posts.\" }) + field(\"summary_ms\", \"Summary (Malay, optional)\", p.summary_ms) +\n      field(\"slug\", \"Address (/p/\u2026)\", p.slug, { help: \"Made from the title when empty.\" }) + field(\"created_at\", \"Date\", p.created_at ? day(p.created_at) : new Date().toISOString().slice(0, 10), { type: \"date\" }) + \"</div>\" +\n      field(\"cover\", \"Cover picture (optional)\", p.cover, { wide: true, help: \"Upload a picture below and press Use as cover, or paste an address.\" }) +\n      '<div class=\"bl-upload\"><input type=\"file\" accept=\"image/png,image/jpeg,image/webp,image/gif\" id=\"bl-file\"><button type=\"button\" class=\"btn btn-glass btn-small\" id=\"bl-up\">Upload picture</button>' +\n      '<span class=\"bl-muted\" id=\"bl-up-msg\"></span></div>' +\n      (html ? '<p class=\"bl-muted\">This post was imported from the old News page and is written in HTML.</p>' :\n        '<p class=\"bl-muted small\">Text: <code># Heading</code>, <code>**bold**</code>, <code>*italic*</code>, <code>- list</code>, <code>[link](https://\u2026)</code>, <code>![picture](/img/\u2026)</code>, <code>&gt; quote</code>, <code>```code```</code>.</p>') +\n      '<div class=\"bl-grid2\">' + field(\"body_en\", \"Text (English)\", p.body_en, { area: true, rows: 18, mono: true }) + field(\"body_ms\", \"Text (Malay, optional)\", p.body_ms, { area: true, rows: 18, mono: true }) + \"</div>\" +\n      '<label class=\"bl-check\"><input type=\"checkbox\" name=\"published\"' + (p.published ? \" checked\" : \"\") + \"> Published (unticked: a draft only you can see here)</label>\" +\n      '<div class=\"btn-row\"><button class=\"btn btn-light\" type=\"submit\">' + (p.id ? \"Save\" : \"Publish\") + '</button><button class=\"btn btn-glass\" type=\"button\" id=\"bl-prev\">Preview</button>' +\n      (p.id ? '<button class=\"btn btn-ghost bl-danger\" type=\"button\" id=\"bl-del\">Delete post</button>' : \"\") + '</div><p class=\"bl-msg\" aria-live=\"polite\"></p>' +\n      '<div class=\"bl-preview bl-body\" hidden></div></form>';\n    var f = app.querySelector(\"form\"), msg = f.querySelector(\".bl-msg\");\n    var lastUpload = \"\";\n    f.querySelector(\"#bl-up\").addEventListener(\"click\", function () {\n      var file = f.querySelector(\"#bl-file\").files[0], um = f.querySelector(\"#bl-up-msg\");\n      if (!file) { um.textContent = \"Choose a picture first.\"; return; }\n      var fd = new FormData(); fd.append(\"file\", file);\n      um.textContent = \"Uploading\u2026\";\n      api(\"upload\", fd, true).then(function (d) {\n        lastUpload = d.url;\n        um.innerHTML = 'Uploaded: <code>' + esc(d.url) + '</code> <button type=\"button\" class=\"linklike\" id=\"bl-ins\">Insert in the text</button> \u00b7 <button type=\"button\" class=\"linklike\" id=\"bl-cov\">Use as cover</button>';\n        um.querySelector(\"#bl-ins\").addEventListener(\"click\", function () {\n          var ta = f.body_en; var s = ta.selectionStart || ta.value.length;\n          ta.value = ta.value.slice(0, s) + (html ? '\\n<figure><img src=\"' + lastUpload + '\" alt=\"\"></figure>\\n' : \"\\n![](\" + lastUpload + \")\\n\") + ta.value.slice(s);\n        });\n        um.querySelector(\"#bl-cov\").addEventListener(\"click\", function () { f.cover.value = lastUpload; });\n      }).catch(function (e) { um.textContent = e.message; });\n    });\n    f.querySelector(\"#bl-prev\").addEventListener(\"click\", function () {\n      var pv = f.querySelector(\".bl-preview\");\n      api(\"preview\", { text: f.body_en.value, format: p.format }).then(function (d) { pv.innerHTML = d.html; pv.hidden = false; });\n    });\n    if (p.id) f.querySelector(\"#bl-del\").addEventListener(\"click\", function (e) {\n      var b = e.currentTarget;\n      if (!b.getAttribute(\"data-sure\")) { b.setAttribute(\"data-sure\", \"1\"); b.textContent = \"Delete it and its comments for good?\"; return; }\n      api(\"posts/\" + p.id + \"/delete\", {}).then(showPosts);\n    });\n    f.addEventListener(\"submit\", function (e) {\n      e.preventDefault();\n      msg.textContent = \"Saving\u2026\";\n      var data = { id: p.id, format: p.format };\n      [\"title_en\", \"title_ms\", \"summary_en\", \"summary_ms\", \"slug\", \"created_at\", \"cover\", \"body_en\", \"body_ms\"].forEach(function (k) { data[k] = f[k].value; });\n      data.published = f.published.checked;\n      api(\"posts\", data).then(function (d) { msg.innerHTML = 'Saved: <a href=\"/p/' + esc(d.slug) + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(d.slug) + \"</a>\"; p.id = d.id; p.slug = d.slug; })\n        .catch(function (err) { msg.textContent = err.message; });\n    });\n  }\n\n  function showComments() {\n    app.innerHTML = tabs(\"comments\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"comments\").then(function (d) {\n      var t0 = d.now;\n      function state(u) { return u.blocked_until > t0 ? \"Blocked until \" + day(u.blocked_until) : \"Can comment\"; }\n      app.innerHTML = tabs(\"comments\") + \"<h2>Latest comments</h2>\" + (d.comments.length ? '<div class=\"bl-mod\">' + d.comments.map(function (c) {\n        return '<div class=\"bl-mod-row' + (c.deleted ? \" gone\" : \"\") + '\"><div><strong>' + esc(c.display_name || c.username) + '</strong> <span class=\"bl-muted\">@' + esc(c.username) + \" \u00b7 \" + day(c.created_at) +\n          ' \u00b7 <a href=\"/p/' + esc(c.slug) + '#comments\" target=\"_blank\" rel=\"noopener\">/p/' + esc(c.slug) + \"</a>\" + (c.deleted ? \" \u00b7 deleted\" : \"\") + \"</span><p>\" + esc(c.body) + \"</p></div>\" +\n          (c.deleted ? \"\" : '<button type=\"button\" class=\"btn btn-ghost btn-small\" data-del=\"' + c.id + '\">Delete</button>') + \"</div>\";\n      }).join(\"\") + \"</div>\" : '<p class=\"bl-muted\">No comments yet.</p>') +\n        \"<h2>Accounts</h2>\" + '<div class=\"table-scroll\"><table class=\"req\"><thead><tr><th>Username</th><th>Name</th><th>Since</th><th>Rude texts</th><th>State</th><th></th></tr></thead><tbody>' +\n        d.users.map(function (u) {\n          return \"<tr><td>@\" + esc(u.username) + \"</td><td>\" + esc(u.display_name || \"\") + \"</td><td>\" + day(u.created_at) + \"</td><td>\" + u.strikes + \"</td><td>\" + state(u) + \"</td><td>\" +\n            '<button type=\"button\" class=\"btn btn-ghost btn-small\" data-block=\"' + u.id + '\" data-days=\"7\">7 days</button> ' +\n            '<button type=\"button\" class=\"btn btn-ghost btn-small\" data-block=\"' + u.id + '\" data-days=\"365\">1 year</button> ' +\n            '<button type=\"button\" class=\"btn btn-ghost btn-small\" data-block=\"' + u.id + '\" data-days=\"0\">Unblock</button></td></tr>';\n        }).join(\"\") + \"</tbody></table></div>\";\n      app.querySelectorAll(\"[data-del]\").forEach(function (b) { b.addEventListener(\"click\", function () { api(\"comments/\" + b.getAttribute(\"data-del\") + \"/delete\", {}).then(showComments); }); });\n      app.querySelectorAll(\"[data-block]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n        api(\"users/\" + b.getAttribute(\"data-block\") + \"/block\", { days: parseInt(b.getAttribute(\"data-days\"), 10) }).then(showComments);\n      }); });\n    }).catch(function (e) { app.innerHTML = tabs(\"comments\") + '<p class=\"bl-warn\">' + esc(e.message) + \"</p>\"; });\n  }\n\n  showPosts();\n})();\n";
const BLOG_CSS = "/* blog.choutes.com: on top of the styles of choutes.com */\n.bl-section { padding-top: clamp(28px, 4vw, 48px); }\n.bl-layout { display: grid; grid-template-columns: minmax(0, 1fr) 300px; gap: clamp(24px, 4vw, 48px); align-items: start; }\n.bl-main { min-width: 0; }\n.bl-side { display: grid; gap: 16px; position: sticky; top: 88px; }\n.bl-box { border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); padding: 18px 20px; }\n.bl-box h2 { font: 600 .78rem/1 var(--font-text); letter-spacing: .12em; text-transform: uppercase; color: var(--muted); margin: 0 0 10px; }\n.bl-box p { color: var(--muted); font-size: .92rem; margin: 0 0 12px; }\n.bl-links { display: flex; gap: 8px; flex-wrap: wrap; }\n.bl-search { display: flex; gap: 8px; margin-bottom: 22px; }\n.bl-search input { flex: 1; min-width: 0; height: 40px; padding: 0 12px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .95rem var(--font-text); }\n.bl-list { display: grid; gap: 18px; }\n.bl-card { display: grid; grid-template-columns: 220px minmax(0, 1fr); border: 1px solid var(--line); border-radius: var(--radius-l); background: var(--surface); overflow: hidden; }\n.bl-card:not(:has(.bl-cover)) { grid-template-columns: 1fr; }\n.bl-cover img { width: 100%; height: 100%; min-height: 150px; object-fit: cover; display: block; }\n.bl-card-body { padding: 20px 24px; min-width: 0; }\n.bl-card h2 { font-size: 1.35rem; margin: 6px 0 8px; }\n.bl-card h2 a { color: var(--text); text-decoration: none; }\n.bl-card h2 a:hover { color: var(--accent-text); }\n.bl-card p { color: var(--muted); margin: 0 0 12px; }\n.bl-meta { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; font-size: .9rem; }\n.bl-more { font-weight: 600; text-decoration: none; }\n.bl-counts { color: var(--muted); }\n.bl-pager { display: flex; justify-content: space-between; margin-top: 22px; }\n.bl-empty, .bl-muted { color: var(--muted); }\n.bl-muted.small, .bl-panel .small { font-size: .85rem; }\n.bl-back { display: inline-block; margin-bottom: 16px; font-weight: 600; text-decoration: none; }\n.bl-post h1 { font-size: clamp(1.8rem, 4vw, 2.6rem); margin: 6px 0 18px; }\n.bl-hero { margin: 0 0 22px; }\n.bl-hero img, .bl-body img { width: 100%; height: auto; border-radius: 12px; border: 1px solid var(--line); }\n.bl-body { font-size: 1.02rem; line-height: 1.7; overflow-wrap: anywhere; }\n.bl-body h2 { font-size: 1.5rem; margin: 30px 0 10px; }\n.bl-body h3 { font-size: 1.15rem; margin: 24px 0 8px; }\n.bl-body figure { margin: 18px 0; }\n.bl-body pre { overflow-x: auto; }\n.bl-body blockquote { margin: 16px 0; padding: 8px 16px; border-left: 3px solid var(--accent); background: var(--tint); border-radius: 0 10px 10px 0; }\n.bl-body .news-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 16px 0; }\n.bl-body .news-shot img { width: 100%; height: auto; }\n.bl-body .news-sum { padding: 12px 16px; border-radius: 12px; background: var(--tint); overflow-wrap: anywhere; }\n.bl-react { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; margin: 28px 0 8px; padding: 14px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }\n.bl-rx-label { color: var(--muted); font-size: .92rem; }\n.bl-rx { display: inline-flex; gap: 6px; }\n.bl-rx-btn { display: inline-flex; align-items: center; gap: 6px; height: 32px; padding: 0 10px; border-radius: 999px; border: 1px solid var(--line-strong); background: transparent; color: var(--muted); font: 600 .85rem var(--font-text); cursor: pointer; }\n.bl-rx-btn svg { width: 16px; height: 16px; }\n.bl-rx-btn:hover { border-color: var(--accent); color: var(--text); }\n.bl-rx-btn.on { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }\n.bl-comments { margin-top: 28px; }\n.bl-comments h2 { font-size: 1.4rem; margin: 0 0 14px; }\n.bl-note { padding: 12px 16px; border-radius: 12px; background: var(--tint); }\n.bl-warn { color: var(--danger, #e5484d); font-weight: 600; }\n.bl-c-new { display: grid; grid-template-columns: 40px 1fr; gap: 12px; margin-bottom: 18px; }\n.bl-c-new textarea { width: 100%; min-height: 84px; padding: 10px 12px; border-radius: 12px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .95rem/1.5 var(--font-text); resize: vertical; }\n.bl-c-actions { display: flex; justify-content: space-between; align-items: center; margin-top: 8px; }\n.bl-c { display: grid; grid-template-columns: 40px minmax(0, 1fr); gap: 12px; padding: 14px 0; border-top: 1px solid var(--line); }\n.bl-c header { font-size: .92rem; }\n.bl-c-text { margin: 4px 0 8px; overflow-wrap: anywhere; }\n.bl-c footer { display: flex; align-items: center; gap: 14px; }\n.bl-c .bl-rx-btn { height: 28px; padding: 0 8px; font-size: .8rem; }\n.bl-av { display: inline-grid; place-items: end center; border-radius: 50%; overflow: hidden; flex: none; }\n.bl-av img { width: 70%; height: auto; }\n.bl-av-violet { background: #7C5CFF; } .bl-av-blue { background: #3E7BFA; } .bl-av-teal { background: #13A8A0; }\n.bl-av-green { background: #3BA55C; } .bl-av-orange { background: #F08A24; } .bl-av-pink { background: #E0529C; }\n.bl-msg { min-height: 1.2em; margin: 8px 0 0; font-size: .92rem; }\n.bl-acc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }\n.bl-panel { display: grid; gap: 12px; align-content: start; border: 1px solid var(--line); border-radius: var(--radius-l); background: var(--surface); padding: 22px 24px; }\n.bl-panel h2 { font-size: 1.25rem; margin: 0; }\n.bl-panel label, .bl-field { display: grid; gap: 6px; font-size: .88rem; font-weight: 600; color: var(--muted); }\n.bl-panel input:not([type=checkbox]):not([type=radio]), .bl-field input, .bl-field textarea {\n  height: 42px; padding: 0 12px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .95rem var(--font-text); }\n.bl-field textarea { height: auto; padding: 10px 12px; line-height: 1.5; }\n.bl-field textarea.mono { font: .88rem/1.5 var(--font-mono); }\n.bl-field small { font-weight: 400; }\n.bl-field.wide { margin-top: 12px; }\n.bl-check { display: flex !important; align-items: center; gap: 8px; color: var(--text) !important; font-weight: 500 !important; }\n.bl-tok code { font-size: 1.05rem; letter-spacing: .04em; }\n.bl-me { display: flex; align-items: center; gap: 14px; }\n.bl-me strong { display: block; font-size: 1.1rem; }\n.bl-av-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(56px, 1fr)); gap: 8px; }\n.bl-av-opt { display: grid !important; place-items: center; padding: 4px; border-radius: 12px; border: 2px solid transparent; cursor: pointer; }\n.bl-av-opt input { position: absolute; opacity: 0; pointer-events: none; }\n.bl-av-opt:has(input:checked) { border-color: var(--accent); }\n.bl-panel fieldset { border: 0; padding: 0; margin: 0; }\n.bl-panel legend { font-size: .88rem; font-weight: 600; color: var(--muted); margin-bottom: 6px; }\n.bl-acc-foot { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; padding-top: 10px; border-top: 1px solid var(--line); }\n.bl-danger { color: var(--danger, #e5484d) !important; }\n.bl-rules { margin-top: 28px; color: var(--muted); }\n.bl-rules h2 { font-size: 1.1rem; color: var(--text); }\n.bl-tabs { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 20px; align-items: center; }\n.bl-tabs button { height: 38px; padding: 0 14px; border-radius: 10px; border: 1px solid var(--line-strong); background: transparent; color: var(--text); font: 600 .9rem var(--font-text); cursor: pointer; }\n.bl-tabs button.on { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }\n.bl-tab-link { margin-left: auto; font-weight: 600; }\n.bl-editor { display: grid; gap: 14px; }\n.bl-grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }\n.bl-upload { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }\n.bl-preview { border: 1px dashed var(--line-strong); border-radius: 12px; padding: 16px 20px; }\n.bl-mod { display: grid; gap: 8px; margin-bottom: 28px; }\n.bl-mod-row { display: flex; justify-content: space-between; gap: 14px; padding: 12px 14px; border: 1px solid var(--line); border-radius: 12px; background: var(--surface); }\n.bl-mod-row p { margin: 6px 0 0; overflow-wrap: anywhere; }\n.bl-mod-row.gone { opacity: .5; }\n@media (max-width: 980px) {\n  .bl-layout { grid-template-columns: 1fr; }\n  .bl-side { position: static; }\n}\n@media (max-width: 700px) {\n  .bl-card { grid-template-columns: 1fr; }\n  .bl-cover img { min-height: 0; aspect-ratio: 16 / 9; height: auto; }\n  .bl-acc-grid, .bl-grid2, .bl-body .news-pair { grid-template-columns: 1fr; }\n}\n";

const SITE = "https://choutes.com";
const HOST = "https://blog.choutes.com";
const TEAM = "red-feather-63c2.cloudflareaccess.com";
const DISCORD = "https://discord.gg/nYdsKv7Fra";
const V = "6";                       // version of the client files and of the edge cache keys
const DAY = 86400;
const PER_PAGE = 10;
const AVATAR_POSES = ["stand", "wave", "celebrate", "explorer"];
const AVATAR_COLOURS = ["violet", "blue", "teal", "green", "orange", "pink"];
const SECURITY = {
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), interest-cohort=()",
  "x-frame-options": "SAMEORIGIN",
};

// ---- small helpers -------------------------------------------------------------------------------
const now = () => Math.floor(Date.now() / 1000);
function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
function t(en, ms) { return `<span lang="en">${en}</span><span lang="ms">${ms}</span>`; }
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
  return t(esc(en), esc(ms));
}
function sameOrigin(request) {
  const o = request.headers.get("origin");
  return !o || o === HOST;
}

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

async function page(ctx, { title, titleMs, desc, path, body, status, noindex, image }) {
  let s = await shell(ctx);
  const ttl = esc(title), ttlMs = esc(titleMs || title);
  s = s.split("@@TITLE_MS@@").join(ttlMs).split("@@TITLE@@").join(ttl).split("@@DESC@@").join(esc(desc || ""))
       .split("@@PATH@@").join(esc(path || ""));
  if (image) s = s.replace(/https:\/\/choutes\.com\/assets\/img\/og-image\.jpg/g, image.startsWith("/") ? HOST + image : image);
  if (noindex && !s.includes('name="robots"')) s = s.replace("</head>", '<meta name="robots" content="noindex">\n</head>');
  s = s.replace("</head>", `<link rel="stylesheet" href="/static/blog.css?v=${V}">\n<link rel="alternate" type="application/rss+xml" title="Choutes Project News &amp; Updates" href="/feed.xml">\n</head>`);
  s = s.replace("@@BODY@@", body);
  return new Response(s, { status: status || 200, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-cache", ...SECURITY } });
}

function head(eyebrowEn, eyebrowMs, h1, lead) {
  return `<section class="page-head"><div class="mesh" aria-hidden="true"><i></i><i></i><i></i><i></i></div><div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap"><span class="eyebrow">${t(eyebrowEn, eyebrowMs)}</span><h1>${h1}</h1>${lead ? `<p class="lead">${lead}</p>` : ""}</div></section>`;
}

const SIDE = `<aside class="bl-side">
  <div class="bl-box"><h2>${t("Report a problem", "Laporkan masalah")}</h2>
    <p>${t("The fastest way is the #bug-reports channel on Discord. GitHub issues work too.", "Cara paling pantas ialah saluran #bug-reports di Discord. Isu GitHub juga boleh digunakan.")}</p>
    <div class="bl-links"><a class="btn btn-light btn-small" href="${DISCORD}" target="_blank" rel="noopener">Discord</a>
    <a class="btn btn-glass btn-small" href="https://github.com/Choutes-Project/Choutes-Project/issues/new?template=bug_report.yml" target="_blank" rel="noopener">GitHub</a></div></div>
  <div class="bl-box"><h2>${t("Your account", "Akaun anda")}</h2>
    <p>${t("Sign in with a username and a token to comment, and to like or dislike posts and comments. No e-mail and no password.", "Log masuk dengan nama pengguna dan token untuk mengulas, dan suka atau tidak suka hantaran dan ulasan. Tiada e-mel dan tiada kata laluan.")}</p>
    <a class="btn btn-glass btn-small" href="/account" data-bl-account>${t("Sign in or create an account", "Log masuk atau buat akaun")}</a></div>
  <div class="bl-box"><h2>${t("Follow", "Ikuti")}</h2>
    <p>${t('New posts come in the <a href="/feed.xml">RSS feed</a> and on the <a href="' + DISCORD + '" target="_blank" rel="noopener">Discord server</a>.', 'Hantaran baharu ada dalam <a href="/feed.xml">suapan RSS</a> dan di <a href="' + DISCORD + '" target="_blank" rel="noopener">pelayan Discord</a>.')}</p></div>
</aside>`;

function card(p) {
  const cover = p.cover ? `<a class="bl-cover" href="/p/${esc(p.slug)}"><img src="${esc(p.cover)}" alt="" loading="lazy"></a>` : "";
  return `<article class="bl-card">${cover}<div class="bl-card-body"><span class="news-date">${dateText(p.created_at)}</span>
    <h2><a href="/p/${esc(p.slug)}">${both(p.title_en, p.title_ms)}</a></h2>
    ${p.summary_en ? `<p>${both(p.summary_en, p.summary_ms)}</p>` : ""}
    <div class="bl-meta"><a class="bl-more" href="/p/${esc(p.slug)}">${t("Read more", "Baca lagi")}</a>
    <span class="bl-counts" title="Likes, dislikes, comments">▲ ${p.likes || 0} · ▼ ${p.dislikes || 0} · 💬 ${p.comments || 0}</span></div></div></article>`;
}

async function listPage(request, env, ctx) {
  const url = new URL(request.url);
  const n = Math.max(1, parseInt(url.searchParams.get("page") || "1", 10) || 1);
  const q = (url.searchParams.get("q") || "").trim().slice(0, 60);
  const where = q ? "AND (title_en LIKE ?1 OR title_ms LIKE ?1 OR summary_en LIKE ?1 OR body_en LIKE ?1 OR body_ms LIKE ?1)" : "";
  const args = q ? [`%${q}%`] : [];
  const rows = (await env.DB.prepare(`SELECT p.*,
      (SELECT COUNT(*) FROM reactions r WHERE r.kind='post' AND r.target_id=p.id AND r.value=1) AS likes,
      (SELECT COUNT(*) FROM reactions r WHERE r.kind='post' AND r.target_id=p.id AND r.value=-1) AS dislikes,
      (SELECT COUNT(*) FROM comments c WHERE c.post_id=p.id AND c.deleted=0) AS comments
    FROM posts p WHERE published=1 ${where} ORDER BY created_at DESC LIMIT ${PER_PAGE + 1} OFFSET ${(n - 1) * PER_PAGE}`).bind(...args).all()).results;
  const more = rows.length > PER_PAGE;
  const list = rows.slice(0, PER_PAGE).map(card).join("") ||
    `<p class="bl-empty">${q ? t("No post matches your search.", "Tiada hantaran sepadan dengan carian anda.") : t("No posts yet.", "Belum ada hantaran.")}</p>`;
  const qs = (k) => `?${q ? "q=" + encodeURIComponent(q) + "&" : ""}page=${k}`;
  const pager = (n > 1 || more) ? `<nav class="bl-pager">${n > 1 ? `<a class="btn btn-glass btn-small" href="${qs(n - 1)}">${t("Newer", "Lebih baharu")}</a>` : "<span></span>"}${more ? `<a class="btn btn-glass btn-small" href="${qs(n + 1)}">${t("Older", "Lebih lama")}</a>` : ""}</nav>` : "";
  const body = head("News &amp; Updates", "Berita &amp; Kemas Kini", t("News &amp; Updates", "Berita &amp; Kemas Kini"),
      t("New versions of Choutes Project, updates for installed computers, and what is coming.", "Versi baharu Choutes Project, kemas kini untuk komputer yang dipasang, dan apa yang akan datang.")) +
    `<section class="section bl-section"><div class="wrap bl-layout"><div class="bl-main">
      <form class="bl-search" action="/" role="search"><input type="search" name="q" value="${esc(q)}" placeholder="Search the news" data-placeholder-en="Search the news" data-placeholder-ms="Cari berita" aria-label="Search the news"><button class="btn btn-light btn-small" type="submit">${t("Search", "Cari")}</button></form>
      <div class="bl-list">${list}</div>${pager}</div>${SIDE}</div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: "News & Updates", titleMs: "Berita & Kemas Kini", desc: "News and updates of Choutes Project: new versions, the updates for installed computers, and what is coming.", path: n > 1 ? qs(n) : "", body });
}

async function postPage(env, ctx, slug) {
  const p = await env.DB.prepare("SELECT * FROM posts WHERE slug=?1 AND published=1").bind(slug).first();
  if (!p) return notFound(ctx);
  const html = bodyHTML(p);
  const hero = p.cover && !html.includes(p.cover.replace(/\.webp$/, "")) ? `<figure class="bl-hero"><img src="${esc(p.cover)}" alt=""></figure>` : "";
  const body = `<section class="section bl-section bl-post-section"><div class="wrap bl-layout"><div class="bl-main">
    <a class="bl-back" href="/">← ${t("All news", "Semua berita")}</a>
    <article class="bl-post" data-post="${p.id}">
      <span class="news-date">${dateText(p.created_at)}${p.updated_at > p.created_at + DAY ? ` · ${t("updated", "dikemas kini")} ${dateText(p.updated_at)}` : ""}</span>
      <h1>${both(p.title_en, p.title_ms)}</h1>
      ${hero}
      <div class="bl-body">${html}</div>
      <div class="bl-react" data-kind="post" data-id="${p.id}"></div>
    </article>
    <section class="bl-comments" id="comments" data-post="${p.id}" data-slug="${esc(p.slug)}">
      <h2>${t("Comments", "Ulasan")}</h2><div class="bl-comment-form"></div><div class="bl-comment-list"><p class="bl-muted">${t("Loading the comments…", "Memuatkan ulasan…")}</p></div>
    </section></div>${SIDE}</div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: p.title_en, titleMs: p.title_ms || p.title_en, desc: p.summary_en || p.title_en, path: `p/${p.slug}`, body, image: p.cover });
}

async function accountPage(ctx, turnstileSite) {
  const body = head("Account", "Akaun", t("Your account", "Akaun anda"),
      t("A username and a token: no e-mail and no password. Keep the token safe: it is the only way to sign in, and it cannot be sent again.",
        "Nama pengguna dan token: tiada e-mel dan tiada kata laluan. Simpan token dengan selamat: ia satu-satunya cara untuk log masuk, dan ia tidak boleh dihantar semula.")) +
    `<section class="section bl-section"><div class="wrap narrow"><div id="bl-account" data-turnstile="${esc(turnstileSite || "")}"><p class="bl-muted">${t("Loading…", "Memuatkan…")}</p></div>
    <div class="bl-rules"><h2>${t("The rules", "Peraturan")}</h2><ul>
      <li>${t("This is a place for news and updates of Choutes Project: comment on the posts, ask about them, report what you see.", "Ini tempat untuk berita dan kemas kini Choutes Project: ulas hantaran, tanya tentangnya, laporkan apa yang anda lihat.")}</li>
      <li>${t("Be kind. A rude comment is not posted, and you cannot comment for 7 days. If it happens again within a year, you cannot comment for a year.", "Bersopan. Ulasan kasar tidak dihantar, dan anda tidak boleh mengulas selama 7 hari. Jika ia berlaku lagi dalam setahun, anda tidak boleh mengulas selama setahun.")}</li>
      <li>${t('Problems with Choutes Project are solved fastest in the #bug-reports channel on <a href="' + DISCORD + '" target="_blank" rel="noopener">Discord</a>.', 'Masalah Choutes Project diselesaikan paling pantas di saluran #bug-reports di <a href="' + DISCORD + '" target="_blank" rel="noopener">Discord</a>.')}</li>
      <li>${t('What is kept about you is in the <a href="https://choutes.com/privacy.html">Privacy Policy</a>.', 'Apa yang disimpan tentang anda ada dalam <a href="https://choutes.com/privacy.html">Dasar Privasi</a>.')}</li>
    </ul></div></div></section>
    ${turnstileSite ? '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit" async defer></script>' : ""}
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: "Account", titleMs: "Akaun", desc: "Sign in to the news of Choutes Project.", path: "account", body, noindex: true });
}

async function adminPage(ctx) {
  const body = head("Admin", "Admin", "News &amp; Updates: admin", "") +
    `<section class="section bl-section"><div class="wrap"><div id="bl-admin"><p class="bl-muted">Loading…</p></div></div></section>
    <script src="/static/admin.js?v=${V}" defer></script>`;
  return page(ctx, { title: "Admin", desc: "", path: "admin", body, noindex: true });
}

async function notFound(ctx) {
  return page(ctx, { title: "Page not found", titleMs: "Halaman tidak ditemui", desc: "This page does not exist.", path: "", status: 404, noindex: true,
    body: head("News &amp; Updates", "Berita &amp; Kemas Kini", t("Page not found", "Halaman tidak ditemui"),
      t('This page does not exist. <a href="/">See all news</a>.', 'Halaman ini tidak wujud. <a href="/">Lihat semua berita</a>.')) });
}

async function feed(env) {
  const rows = (await env.DB.prepare("SELECT * FROM posts WHERE published=1 ORDER BY created_at DESC LIMIT 20").all()).results;
  const items = rows.map((p) => `<item><title>${esc(p.title_en)}</title><link>${HOST}/p/${esc(p.slug)}</link><guid>${HOST}/p/${esc(p.slug)}</guid>` +
    `<pubDate>${new Date(p.created_at * 1000).toUTCString()}</pubDate><description>${esc(p.summary_en || "")}</description></item>`).join("");
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Choutes Project News &amp; Updates</title><link>${HOST}/</link>` +
    `<description>News and updates of Choutes Project</description><language>en</language>${items}</channel></rss>`,
    { headers: { "content-type": "application/rss+xml; charset=utf-8", "cache-control": "public, max-age=300" } });
}

// ---- accounts ----------------------------------------------------------------------------------------
const tokenHash = (env, username, token) => sha256(`${env.PEPPER}:${username}:${normToken(token)}`);
function cookieValue(request, name) {
  const m = (request.headers.get("cookie") || "").match(new RegExp("(?:^|; )" + name + "=([^;]*)"));
  return m ? m[1] : null;
}
async function currentUser(request, env) {
  const raw = cookieValue(request, "cb_session");
  if (!raw) return null;
  const s = await env.DB.prepare("SELECT u.* FROM sessions s JOIN users u ON u.id=s.user_id WHERE s.hash=?1 AND s.expires>?2")
    .bind(await sha256(raw), now()).first();
  return s || null;
}
function publicUser(u) {
  if (!u) return null;
  return { id: u.id, username: u.username, display_name: u.display_name || u.username, avatar: u.avatar,
           blocked_until: u.blocked_until > now() ? u.blocked_until : 0 };
}
async function startSession(env, userId) {
  const raw = b64url(randomBytes(32));
  const expires = now() + 180 * DAY;
  await env.DB.prepare("INSERT INTO sessions (hash, user_id, expires) VALUES (?1, ?2, ?3)").bind(await sha256(raw), userId, expires).run();
  await env.DB.prepare("DELETE FROM sessions WHERE expires<?1").bind(now()).run();
  return `cb_session=${raw}; Path=/; Max-Age=${180 * DAY}; HttpOnly; Secure; SameSite=Lax`;
}
async function turnstileOK(env, token, request) {
  if (!env.TURNSTILE_SECRET) return true;
  if (!token) return false;
  const form = new FormData();
  form.append("secret", env.TURNSTILE_SECRET);
  form.append("response", token);
  const ip = request.headers.get("cf-connecting-ip");
  if (ip) form.append("remoteip", ip);
  const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: form });
  const d = await r.json().catch(() => ({}));
  return !!d.success;
}
const USERNAME = /^[a-z0-9_]{3,20}$/;
const RESERVED = new Set(["admin", "administrator", "choutes", "choutesproject", "choutes_project", "moderator", "mod", "staff", "official", "support", "root", "system"]);

// A rude text: the user may not comment for 7 days, or for a year when it happens again within a year.
async function strike(env, u) {
  const t0 = now();
  const repeat = u.strikes > 0 && t0 - u.last_strike < 365 * DAY;
  const until = t0 + (repeat ? 365 : 7) * DAY;
  await env.DB.prepare("UPDATE users SET strikes=strikes+1, last_strike=?1, blocked_until=MAX(blocked_until, ?2) WHERE id=?3").bind(t0, until, u.id).run();
  return until;
}
function blockedFail(until) {
  const d = new Date(until * 1000).toISOString().slice(0, 10);
  return fail(403, `You cannot comment until ${d}.`, `Anda tidak boleh mengulas sehingga ${d}.`, { blocked_until: until });
}

async function api(request, env, ctx, path) {
  const method = request.method;
  if (method !== "GET" && !sameOrigin(request)) return fail(403, "Not allowed.", "Tidak dibenarkan.");
  const body = method === "POST" ? await request.json().catch(() => ({})) : {};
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
    if (!(await turnstileOK(env, body.turnstile, request))) return fail(400, "The check that you are a person did not pass. Try again.", "Semakan bahawa anda manusia tidak lulus. Cuba lagi.");
    const exists = await env.DB.prepare("SELECT id FROM users WHERE username=?1").bind(username).first();
    if (exists) return fail(409, "This username is taken.", "Nama pengguna ini sudah diambil.");
    const token = newToken();
    const avatar = `${AVATAR_POSES[Math.floor(Math.random() * AVATAR_POSES.length)]}-${AVATAR_COLOURS[Math.floor(Math.random() * AVATAR_COLOURS.length)]}`;
    const r = await env.DB.prepare("INSERT INTO users (username, token_hash, display_name, avatar, created_at) VALUES (?1, ?2, ?3, ?4, ?5)")
      .bind(username, await tokenHash(env, username, token), username, avatar, now()).run();
    const cookie = await startSession(env, r.meta.last_row_id);
    return json({ username, token }, 200, { "set-cookie": cookie });
  }

  if (path === "login" && method === "POST") {
    const username = String(body.username || "").trim().toLowerCase();
    const u = await env.DB.prepare("SELECT * FROM users WHERE username=?1").bind(username).first();
    const bad = () => fail(401, "The username or the token is not right.", "Nama pengguna atau token tidak betul.");
    if (!u) return bad();
    if (u.fails >= 5 && now() - (u.last_fail || 0) < 900) return fail(429, "Too many tries. Wait 15 minutes.", "Terlalu banyak cubaan. Tunggu 15 minit.");
    if ((await tokenHash(env, username, body.token)) !== u.token_hash) {
      await env.DB.prepare("UPDATE users SET fails=CASE WHEN ?2-last_fail>900 THEN 1 ELSE fails+1 END, last_fail=?2 WHERE id=?1").bind(u.id, now()).run();
      return bad();
    }
    await env.DB.prepare("UPDATE users SET fails=0 WHERE id=?1").bind(u.id).run();
    return json({ user: publicUser(u) }, 200, { "set-cookie": await startSession(env, u.id) });
  }

  if (path === "logout" && method === "POST") {
    const raw = cookieValue(request, "cb_session");
    if (raw) await env.DB.prepare("DELETE FROM sessions WHERE hash=?1").bind(await sha256(raw)).run();
    return json({ ok: true }, 200, { "set-cookie": "cb_session=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax" });
  }

  if (path === "profile" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return fail(401, "Sign in first.", "Log masuk dahulu.");
    const name = String(body.display_name || "").replace(/\s+/g, " ").trim().slice(0, 32) || u.username;
    const [pose, colour] = String(body.avatar || "").split("-");
    if (!AVATAR_POSES.includes(pose) || !AVATAR_COLOURS.includes(colour)) return fail(400, "Choose one of the pictures.", "Pilih salah satu gambar.");
    if (rude(name)) {
      const until = await strike(env, u);
      return fail(400, `This name is rude, so you cannot comment until ${new Date(until * 1000).toISOString().slice(0, 10)}.`,
                  `Nama ini kasar, jadi anda tidak boleh mengulas sehingga ${new Date(until * 1000).toISOString().slice(0, 10)}.`);
    }
    if (/choutes/i.test(name.replace(/\s/g, "")) || /^(admin|moderator|official)$/i.test(name)) return fail(400, "This name cannot be used.", "Nama ini tidak boleh digunakan.");
    await env.DB.prepare("UPDATE users SET display_name=?1, avatar=?2 WHERE id=?3").bind(name, `${pose}-${colour}`, u.id).run();
    return json({ user: publicUser({ ...u, display_name: name, avatar: `${pose}-${colour}` }) });
  }

  if (path === "account/delete" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return fail(401, "Sign in first.", "Log masuk dahulu.");
    await env.DB.batch([
      env.DB.prepare("DELETE FROM reactions WHERE user_id=?1").bind(u.id),
      env.DB.prepare("DELETE FROM comments WHERE user_id=?1").bind(u.id),
      env.DB.prepare("DELETE FROM sessions WHERE user_id=?1").bind(u.id),
      env.DB.prepare("DELETE FROM users WHERE id=?1").bind(u.id),
    ]);
    return json({ ok: true }, 200, { "set-cookie": "cb_session=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax" });
  }

  if ((m = path.match(/^posts\/(\d+)\/comments$/))) {
    const postId = parseInt(m[1], 10);
    const post = await env.DB.prepare("SELECT id FROM posts WHERE id=?1 AND published=1").bind(postId).first();
    if (!post) return fail(404, "No such post.", "Tiada hantaran ini.");
    const u = await currentUser(request, env);
    if (method === "GET") {
      const rows = (await env.DB.prepare(`SELECT c.id, c.body, c.created_at, c.user_id, u.username, u.display_name, u.avatar,
          (SELECT COUNT(*) FROM reactions r WHERE r.kind='comment' AND r.target_id=c.id AND r.value=1) AS likes,
          (SELECT COUNT(*) FROM reactions r WHERE r.kind='comment' AND r.target_id=c.id AND r.value=-1) AS dislikes,
          (SELECT value FROM reactions r WHERE r.kind='comment' AND r.target_id=c.id AND r.user_id=?2) AS mine
        FROM comments c JOIN users u ON u.id=c.user_id WHERE c.post_id=?1 AND c.deleted=0 ORDER BY c.created_at DESC LIMIT 200`).bind(postId, u ? u.id : 0).all()).results;
      const pr = await env.DB.prepare(`SELECT
          (SELECT COUNT(*) FROM reactions WHERE kind='post' AND target_id=?1 AND value=1) AS likes,
          (SELECT COUNT(*) FROM reactions WHERE kind='post' AND target_id=?1 AND value=-1) AS dislikes,
          (SELECT value FROM reactions WHERE kind='post' AND target_id=?1 AND user_id=?2) AS mine`).bind(postId, u ? u.id : 0).first();
      return json({ user: publicUser(u), post: pr, comments: rows.map((c) => ({ ...c, own: !!u && c.user_id === u.id, display_name: c.display_name || c.username })) });
    }
    if (method === "POST") {
      if (!u) return fail(401, "Sign in to comment.", "Log masuk untuk mengulas.");
      if (u.blocked_until > now()) return blockedFail(u.blocked_until);
      const text = String(body.body || "").replace(/\r\n?/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
      if (text.length < 2) return fail(400, "The comment is empty.", "Ulasan kosong.");
      if (text.length > 1000) return fail(400, "A comment has at most 1000 characters.", "Ulasan mempunyai paling banyak 1000 aksara.");
      if (now() - u.last_comment < 20) return fail(429, "Wait a few seconds before the next comment.", "Tunggu beberapa saat sebelum ulasan seterusnya.");
      if (rude(text)) return blockedFail(await strike(env, u));
      const r = await env.DB.prepare("INSERT INTO comments (post_id, user_id, body, created_at) VALUES (?1, ?2, ?3, ?4)").bind(postId, u.id, text, now()).run();
      await env.DB.prepare("UPDATE users SET last_comment=?1 WHERE id=?2").bind(now(), u.id).run();
      return json({ id: r.meta.last_row_id });
    }
  }

  if ((m = path.match(/^comments\/(\d+)\/delete$/)) && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return fail(401, "Sign in first.", "Log masuk dahulu.");
    await env.DB.prepare("UPDATE comments SET deleted=1 WHERE id=?1 AND user_id=?2").bind(parseInt(m[1], 10), u.id).run();
    return json({ ok: true });
  }

  if (path === "react" && method === "POST") {
    const u = await currentUser(request, env);
    if (!u) return fail(401, "Sign in to like or dislike.", "Log masuk untuk suka atau tidak suka.");
    const kind = body.kind === "comment" ? "comment" : body.kind === "post" ? "post" : null;
    const id = parseInt(body.id, 10), value = parseInt(body.value, 10);
    if (!kind || !(id > 0) || ![1, -1, 0].includes(value)) return fail(400, "Not a reaction.", "Bukan reaksi.");
    const exists = kind === "post"
      ? await env.DB.prepare("SELECT id FROM posts WHERE id=?1 AND published=1").bind(id).first()
      : await env.DB.prepare("SELECT id FROM comments WHERE id=?1 AND deleted=0").bind(id).first();
    if (!exists) return fail(404, "Not found.", "Tidak ditemui.");
    if (value === 0) await env.DB.prepare("DELETE FROM reactions WHERE kind=?1 AND target_id=?2 AND user_id=?3").bind(kind, id, u.id).run();
    else await env.DB.prepare("INSERT INTO reactions (kind, target_id, user_id, value) VALUES (?1, ?2, ?3, ?4) ON CONFLICT(kind, target_id, user_id) DO UPDATE SET value=excluded.value").bind(kind, id, u.id, value).run();
    const c = await env.DB.prepare("SELECT SUM(value=1) AS likes, SUM(value=-1) AS dislikes FROM reactions WHERE kind=?1 AND target_id=?2").bind(kind, id).first();
    return json({ likes: c.likes || 0, dislikes: c.dislikes || 0, mine: value || null });
  }

  if (path.startsWith("admin/")) return adminApi(request, env, path.slice(6), body);
  return fail(404, "Unknown address.", "Alamat tidak diketahui.");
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
  if (!(await accessEmail(request, env))) return fail(403, "Only the maintainer can do this.", "Hanya penyelenggara boleh melakukan ini.");
  const method = request.method;
  let m;
  if (path === "posts" && method === "GET") {
    return json({ posts: (await env.DB.prepare("SELECT * FROM posts ORDER BY created_at DESC").all()).results });
  }
  if (path === "posts" && method === "POST") {
    const p = body || {};
    const title = String(p.title_en || "").trim();
    if (!title) return fail(400, "The post needs a title.", "Hantaran perlukan tajuk.");
    if (!String(p.body_en || "").trim()) return fail(400, "The post needs a text.", "Hantaran perlukan teks.");
    const slug = slugify(p.slug || title) || `post-${now()}`;
    const created = p.created_at ? Math.floor(new Date(p.created_at).getTime() / 1000) || now() : now();
    const f = ["title_en", "title_ms", "summary_en", "summary_ms", "body_en", "body_ms", "cover"].map((k) => (p[k] == null ? null : String(p[k])));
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
      env.DB.prepare("DELETE FROM comments WHERE post_id=?1").bind(id),
      env.DB.prepare("DELETE FROM reactions WHERE kind='post' AND target_id=?1").bind(id),
      env.DB.prepare("DELETE FROM posts WHERE id=?1").bind(id),
    ]);
    return json({ ok: true });
  }
  if (path === "preview" && method === "POST") return json({ html: bodyHTML({ format: body.format === "html" ? "html" : "md", body_en: body.text || "" }) });
  if (path === "upload" && method === "POST") return fail(400, "Send the picture as a file.", "Hantar gambar sebagai fail.");
  if (path === "comments" && method === "GET") {
    const rows = (await env.DB.prepare(`SELECT c.id, c.body, c.created_at, c.deleted, c.post_id, p.slug, u.id AS user_id, u.username, u.display_name,
        u.blocked_until, u.strikes FROM comments c JOIN users u ON u.id=c.user_id JOIN posts p ON p.id=c.post_id ORDER BY c.created_at DESC LIMIT 200`).all()).results;
    const users = (await env.DB.prepare("SELECT id, username, display_name, created_at, blocked_until, strikes FROM users ORDER BY created_at DESC LIMIT 300").all()).results;
    return json({ comments: rows, users, now: now() });
  }
  if ((m = path.match(/^comments\/(\d+)\/delete$/)) && method === "POST") {
    await env.DB.prepare("UPDATE comments SET deleted=1 WHERE id=?1").bind(parseInt(m[1], 10)).run();
    return json({ ok: true });
  }
  if ((m = path.match(/^users\/(\d+)\/block$/)) && method === "POST") {
    const days = Math.max(0, Math.min(3650, parseInt(body.days, 10) || 0));
    await env.DB.prepare("UPDATE users SET blocked_until=?1 WHERE id=?2").bind(days ? now() + days * DAY : 0, parseInt(m[1], 10)).run();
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

// ---- requests ------------------------------------------------------------------------------------
async function assetProxy(request, url, ctx) {
  const target = SITE + url.pathname + url.search;
  const r = await fetch(target, { cf: { cacheTtl: 86400, cacheEverything: true } });
  const h = new Headers(r.headers);
  h.delete("set-cookie");
  return new Response(r.body, { status: r.status, headers: h });
}
function staticFile(text, type) {
  return new Response(text, { headers: { "content-type": type, "cache-control": "public, max-age=604800", ...SECURITY } });
}

export default {
  async fetch(request, env, ctx) {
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
      if (path === "/admin" || path === "/admin/") return adminPage(ctx);
      if (path === "/feed.xml") return feed(env);
      if (path === `/static/blog.js`) return staticFile(CLIENT_JS, "text/javascript; charset=utf-8");
      if (path === `/static/admin.js`) return staticFile(ADMIN_JS, "text/javascript; charset=utf-8");
      if (path === `/static/blog.css`) return staticFile(BLOG_CSS, "text/css; charset=utf-8");
      if (path.startsWith("/assets/") || path === "/favicon.ico") return assetProxy(request, url, ctx);
      if ((m = path.match(/^\/(img\/[A-Za-z0-9._-]+)$/))) {
        const obj = await env.IMG.get(m[1]);
        if (!obj) return notFound(ctx);
        const h = new Headers();
        obj.writeHttpMetadata(h);
        h.set("etag", obj.httpEtag);
        return new Response(obj.body, { headers: h });
      }
      if (path === "/robots.txt") return new Response("User-agent: *\nDisallow: /admin\nDisallow: /api/\nDisallow: /account\n", { headers: { "content-type": "text/plain" } });
      return notFound(ctx);
    } catch (e) {
      return new Response("The news cannot be shown right now. Try again in a moment.\n", { status: 503, headers: { "content-type": "text/plain; charset=utf-8" } });
    }
  },
};
