// blog.choutes.com: News & Updates of ChoutesOS (Worker choutes-blog).
//   Posts: written by the maintainer on /admin (Cloudflare Access: only the maintainer can open it),
//   with pictures (R2 bucket choutes-blog), in English and Malay.
//   Readers: like, dislike, and share a post. There are no reader accounts and no comments. One like or
//   dislike per post for each browser (a random number in a cookie) or connection (a keyed hash of the IP
//   address; the address itself is not kept).
//   The design (header, footer, styles) is the one of choutes.com: /blog-shell.html of choutes.com,
//   and /assets/* from choutes.com through this Worker.
// Bindings: DB (D1 choutes-blog), IMG (R2 choutes-blog), PEPPER (secret), RL (rate limit), ACCESS_AUD.
const CLIENT_JS = "/* blog.choutes.com: like, dislike, and share. */\n(function () {\n  \"use strict\";\n  var root = document.documentElement;\n  function lang3() { var l = root.getAttribute(\"lang\"); return l === \"ms\" || l === \"zh\" ? l : \"en\"; }\n  var ZH = {\"Copy the address\":\"\u590d\u5236\u5730\u5740\",\"Download\":\"\u4e0b\u8f7d\",\"Download ChoutesOS\":\"\u4e0b\u8f7d ChoutesOS\",\"Follow the news\":\"\u5173\u6ce8\u65b0\u95fb\",\"In the feed now\":\"\u8ba2\u9605\u6e90\u4e2d\u7684\u5185\u5bb9\",\"Just now\":\"\u521a\u521a\",\"Latest\":\"\u6700\u65b0\",\"Link copied\":\"\u94fe\u63a5\u5df2\u590d\u5236\",\"More news\":\"\u66f4\u591a\u65b0\u95fb\",\"New versions, updates, and what is coming\":\"\u65b0\u7248\u672c\u3001\u66f4\u65b0\u4ee5\u53ca\u5373\u5c06\u63a8\u51fa\u7684\u5185\u5bb9\",\"Newer\":\"\u8f83\u65b0\",\"News\":\"\u65b0\u95fb\",\"No post matches your search.\":\"\u6ca1\u6709\u4e0e\u60a8\u7684\u641c\u7d22\u5339\u914d\u7684\u6587\u7ae0\u3002\",\"No posts yet.\":\"\u8fd8\u6ca1\u6709\u6587\u7ae0\u3002\",\"Older\":\"\u8f83\u65e7\",\"Older news\":\"\u8f83\u65e9\u7684\u65b0\u95fb\",\"Page not found\":\"\u627e\u4e0d\u5230\u9875\u9762\",\"Rate ChoutesOS\":\"\u4e3a ChoutesOS \u8bc4\u5206\",\"Read the story\":\"\u9605\u8bfb\u5168\u6587\",\"Report a problem\":\"\u62a5\u544a\u95ee\u9898\",\"Search\":\"\u641c\u7d22\",\"Something went wrong. Try again.\":\"\u51fa\u4e86\u70b9\u95ee\u9898\u3002\u8bf7\u91cd\u8bd5\u3002\",\"The fastest way is the #bug-reports channel on Discord. GitHub issues work too.\":\"\u6700\u5feb\u7684\u65b9\u5f0f\u662f Discord \u4e0a\u7684 #bug-reports \u9891\u9053\u3002\u4e5f\u53ef\u4ee5\u4f7f\u7528 GitHub issues\u3002\",\"The newest version of ChoutesOS.\":\"ChoutesOS \u7684\u6700\u65b0\u7248\u672c\u3002\",\"This page does not exist. <a href=\\\"/\\\">See all news</a>.\":\"\u6b64\u9875\u9762\u4e0d\u5b58\u5728\u3002<a href=\\\"/\\\">\u67e5\u770b\u6240\u6709\u65b0\u95fb</a>\u3002\",\"Top stories\":\"\u70ed\u95e8\u6587\u7ae0\",\"Tried it? A review on DistroScope or SourceForge takes a minute and helps other people find ChoutesOS.\":\"\u7528\u8fc7\u4e86\u5417\uff1f\u5728 DistroScope \u6216 SourceForge \u4e0a\u5199\u4e00\u6761\u8bc4\u4ef7\u53ea\u9700\u4e00\u5206\u949f\uff0c\u8fd8\u80fd\u5e2e\u52a9\u5176\u4ed6\u4eba\u53d1\u73b0 ChoutesOS\u3002\",\"View the XML\":\"\u67e5\u770b XML\",\"Was this helpful?\":\"\u8fd9\u7bc7\u6587\u7ae0\u6709\u5e2e\u52a9\u5417\uff1f\",\"You already reacted from this connection; your earlier choice was changed.\":\"\u60a8\u5df2\u7ecf\u4ece\u6b64\u7f51\u7edc\u8fde\u63a5\u505a\u51fa\u8fc7\u53cd\u5e94\uff1b\u4e4b\u524d\u7684\u9009\u62e9\u5df2\u88ab\u66f4\u6539\u3002\",\"updated\":\"\u66f4\u65b0\u4e8e\",\"News &amp; Updates\":\"\u65b0\u95fb\u4e0e\u66f4\u65b0\",\"News & Updates\":\"\u65b0\u95fb\u4e0e\u66f4\u65b0\",\"This is the RSS feed of the news of ChoutesOS. Add its address to a feed reader app, and every new post appears there by itself. No e-mail is needed.\":\"\u8fd9\u662f ChoutesOS \u65b0\u95fb\u7684 RSS \u8ba2\u9605\u6e90\u3002\u5c06\u5176\u5730\u5740\u6dfb\u52a0\u5230\u8ba2\u9605\u9605\u8bfb\u5668\u5e94\u7528\u4e2d\uff0c\u6bcf\u7bc7\u65b0\u6587\u7ae0\u90fd\u4f1a\u81ea\u52a8\u51fa\u73b0\u5728\u90a3\u91cc\u3002\u65e0\u9700\u7535\u5b50\u90ae\u4ef6\u3002\"};\n  function both3(en, m, z) { return '<span lang=\"en\" data-hz>' + en + '</span><span lang=\"ms\">' + m + '</span><span lang=\"zh\">' + z + \"</span>\"; }\n  function both(en, m) {\n    var z = ZH[en];\n    if (z) return '<span lang=\"en\" data-hz>' + en + '</span><span lang=\"ms\">' + m + '</span><span lang=\"zh\">' + z + \"</span>\";\n    return '<span lang=\"en\">' + en + '</span><span lang=\"ms\">' + m + \"</span>\";\n  }\n  function esc(s) { return String(s == null ? \"\" : s).replace(/[&<>\"']/g, function (c) { return { \"&\": \"&amp;\", \"<\": \"&lt;\", \">\": \"&gt;\", '\"': \"&quot;\", \"'\": \"&#39;\" }[c]; }); }\n  function api(path, body) {\n    return fetch(\"/api/\" + path, body === undefined ? { credentials: \"same-origin\" } : {\n      method: \"POST\", credentials: \"same-origin\", headers: { \"content-type\": \"application/json\" }, body: JSON.stringify(body)\n    }).then(function (r) {\n      return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) { var e = new Error(d.error || r.status); e.data = d; throw e; } return d; });\n    });\n  }\n  function errText(e) { var d = e.data || {}; return d.error ? both(esc(d.error), esc(d.error_ms || d.error)) : both(\"Something went wrong. Try again.\", \"Sesuatu tidak kena. Cuba lagi.\"); }\n  // \"Just now\", \"5 minutes ago\", \"2 hours ago\", \"3 days ago\", \"2 weeks ago\"; after 30 days the date.\n  function when(sec) {\n    var s = Math.max(0, Math.floor(Date.now() / 1000 - sec));\n    var ZHU = { minit: \"\u5206\u949f\", jam: \"\u5c0f\u65f6\", hari: \"\u5929\", minggu: \"\u5468\" };\n    var n = function (v, one, many, m) { return both3(v + \" \" + (v === 1 ? one : many) + \" ago\", v + \" \" + m + \" lalu\", v + \" \" + ZHU[m] + \"\u524d\"); };\n    if (s < 60) return both(\"Just now\", \"Baru sahaja\");\n    if (s < 3600) return n(Math.floor(s / 60), \"minute\", \"minutes\", \"minit\");\n    if (s < 86400) return n(Math.floor(s / 3600), \"hour\", \"hours\", \"jam\");\n    if (s < 7 * 86400) return n(Math.floor(s / 86400), \"day\", \"days\", \"hari\");\n    if (s < 30 * 86400) return n(Math.floor(s / 604800), \"week\", \"weeks\", \"minggu\");\n    var d = new Date(sec * 1000), o = { day: \"numeric\", month: \"long\", year: \"numeric\", timeZone: \"Asia/Kuala_Lumpur\" };\n    return both3(esc(d.toLocaleDateString(\"en-GB\", o)), esc(d.toLocaleDateString(\"ms-MY\", o)), esc(d.toLocaleDateString(\"zh-CN\", o)));\n  }\n  function tick() {\n    document.querySelectorAll(\"time[data-ts]\").forEach(function (el) { el.innerHTML = when(parseInt(el.getAttribute(\"data-ts\"), 10)); });\n  }\n  setInterval(tick, 60000);\n\n  // ---- like and dislike ----\n  var NAMES = { \"1\": { en: \"Like\", ms: \"Suka\", zh: \"\\u8d5e\" }, \"-1\": { en: \"Dislike\", ms: \"Tidak suka\", zh: \"\\u8e29\" } };\n  function names() {\n    document.querySelectorAll(\".bl-rx-btn\").forEach(function (b) {\n      var n = NAMES[b.getAttribute(\"data-v\")][lang3()];\n      b.title = n; b.setAttribute(\"aria-label\", n);\n    });\n  }\n  function draw(bar, d) {\n    bar.querySelectorAll(\".bl-rx-btn\").forEach(function (b) {\n      var v = parseInt(b.getAttribute(\"data-v\"), 10), on = d.mine === v;\n      b.classList.toggle(\"on\", on);\n      b.setAttribute(\"aria-pressed\", on ? \"true\" : \"false\");\n      b.querySelector(\"b\").textContent = (v === 1 ? d.likes : d.dislikes) || 0;\n    });\n  }\n  function note(bar, html, info) {\n    var box = bar.closest(\".bl-react\"), old = box.querySelector(\".bl-rx-err\");\n    if (old) old.remove();\n    if (html) box.insertAdjacentHTML(\"beforeend\", '<span class=\"bl-rx-err' + (info ? \" bl-rx-info\" : \"\") + '\" role=\"status\">' + html + \"</span>\");\n  }\n  names();\n  document.querySelectorAll(\".bl-rx\").forEach(function (bar) {\n    api(\"posts/\" + bar.getAttribute(\"data-id\") + \"/reactions\").then(function (d) { draw(bar, d); }).catch(function () {});\n  });\n\n  // ---- share: the share menu of the device, or else the link is copied ----\n  function copy(text) {\n    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);\n    return new Promise(function (ok, no) {\n      var ta = document.createElement(\"textarea\");\n      ta.value = text; ta.style.position = \"fixed\"; ta.style.opacity = \"0\";\n      document.body.appendChild(ta); ta.select();\n      var done = document.execCommand(\"copy\");\n      ta.remove();\n      if (done) ok(); else no();\n    });\n  }\n  function copied(el, url) {\n    var was = el.getAttribute(\"data-was\");\n    if (was === null) { was = el.innerHTML; el.setAttribute(\"data-was\", was); }\n    copy(url).then(function () {\n      el.innerHTML = both(\"Link copied\", \"Pautan disalin\");\n      clearTimeout(el._t);\n      el._t = setTimeout(function () { el.innerHTML = was; }, 2500);\n    }).catch(function () { window.prompt(\"\", url); });\n  }\n  document.addEventListener(\"click\", function (e) {\n    var c = e.target.closest(\"[data-copy]\");\n    if (c) { copied(c, c.getAttribute(\"data-copy\")); return; }\n    var s = e.target.closest(\".bl-share\");\n    if (s) {\n      var url = s.getAttribute(\"data-url\"), title = s.getAttribute(lang3() === \"ms\" ? \"data-title-ms\" : \"data-title\");\n      if (navigator.share) navigator.share({ title: title, url: url }).catch(function (err) { if (err && err.name !== \"AbortError\") copied(s, url); });\n      else copied(s, url);\n      return;\n    }\n    var b = e.target.closest(\".bl-rx-btn\");\n    if (!b) return;\n    var bar = b.closest(\".bl-rx\");\n    api(\"react\", { id: parseInt(bar.getAttribute(\"data-id\"), 10), value: b.classList.contains(\"on\") ? 0 : parseInt(b.getAttribute(\"data-v\"), 10) }).then(function (d) {\n      draw(bar, d);\n      note(bar, d.already ? both(\"You already reacted from this connection; your earlier choice was changed.\", \"Anda sudah memberi reaksi dari sambungan ini; pilihan anda sebelum ini telah ditukar.\") : \"\", true);\n    }).catch(function (err) { note(bar, errText(err)); });\n  });\n\n  new MutationObserver(names).observe(root, { attributes: true, attributeFilter: [\"lang\"] });\n  document.querySelectorAll(\"[data-set-lang]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n    document.querySelectorAll(\"[data-placeholder-en]\").forEach(function (i) { i.placeholder = i.getAttribute(lang3() === \"ms\" ? \"data-placeholder-ms\" : \"data-placeholder-en\"); });\n  }); });\n})();\n";
const ADMIN_JS = "/* blog.choutes.com/admin: write posts and add pictures (only the maintainer, through Cloudflare Access). */\n(function () {\n  \"use strict\";\n  var app = document.getElementById(\"bl-admin\");\n  if (!app) return;\n  function esc(s) { return String(s == null ? \"\" : s).replace(/[&<>\"']/g, function (c) { return { \"&\": \"&amp;\", \"<\": \"&lt;\", \">\": \"&gt;\", '\"': \"&quot;\", \"'\": \"&#39;\" }[c]; }); }\n  function api(path, body, raw) {\n    var o = { credentials: \"same-origin\" };\n    if (body !== undefined) { o.method = \"POST\"; if (raw) o.body = body; else { o.headers = { \"content-type\": \"application/json\" }; o.body = JSON.stringify(body); } }\n    return fetch(\"/api/admin/\" + path, o).then(function (r) {\n      return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) throw new Error(d.error || (\"HTTP \" + r.status)); return d; });\n    });\n  }\n  function day(sec) { return sec ? new Date(sec * 1000).toISOString().slice(0, 10) : \"\u2013\"; }\n  // Local date and time for the editor (datetime-local), and back to seconds.\n  function localInput(sec) { var d = new Date((sec || Date.now() / 1000) * 1000); d.setMinutes(d.getMinutes() - d.getTimezoneOffset()); return d.toISOString().slice(0, 16); }\n  var posts = [];\n\n  function tabs(active) {\n    var t = function (k, label) { return '<button type=\"button\" data-tab=\"' + k + '\"' + (active === k ? ' class=\"on\"' : \"\") + \">\" + label + \"</button>\"; };\n    return '<div class=\"bl-tabs\">' + t(\"overview\", \"Overview\") + t(\"posts\", \"Posts\") + t(\"new\", \"New post\") +\n      '<a class=\"bl-tab-link\" href=\"/\" target=\"_blank\" rel=\"noopener\">Open the blog \u2197</a></div>';\n  }\n  app.addEventListener(\"click\", function (e) {\n    var b = e.target.closest(\"[data-tab]\");\n    if (b) { var k = b.getAttribute(\"data-tab\"); if (k === \"overview\") showOverview(); else if (k === \"posts\") showPosts(); else edit(null); }\n  });\n  function fail(where) { return function (e) { app.innerHTML = tabs(where) + '<p class=\"bl-warn\">' + esc(e.message) + \"</p>\"; }; }\n\n  function showOverview() {\n    app.innerHTML = tabs(\"overview\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"overview\").then(function (d) {\n      var c = d.counts;\n      var tile = function (n, label) { return '<div class=\"bl-stat\"><b>' + (n || 0) + \"</b><span>\" + label + \"</span></div>\"; };\n      app.innerHTML = tabs(\"overview\") + '<div class=\"bl-stats-grid\">' +\n        tile(c.posts, \"posts\") + tile(c.drafts, \"drafts\") + tile(c.likes, \"likes\") + tile(c.dislikes, \"dislikes\") + \"</div>\";\n    }).catch(fail(\"overview\"));\n  }\n\n  function showPosts() {\n    app.innerHTML = tabs(\"posts\") + '<p class=\"bl-muted\">Loading\u2026</p>';\n    api(\"posts\").then(function (d) {\n      posts = d.posts;\n      app.innerHTML = tabs(\"posts\") + '<div class=\"table-scroll\"><table class=\"req\"><thead><tr><th>Date</th><th>Title</th><th>Address</th><th>State</th><th></th></tr></thead><tbody>' +\n        posts.map(function (p) {\n          return \"<tr><td>\" + day(p.created_at) + \"</td><td>\" + esc(p.title_en) + \"</td><td><a href=\\\"/p/\" + esc(p.slug) + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(p.slug) + \"</a></td><td>\" +\n            (p.published ? \"Published\" : \"<b>Draft</b>\") + '</td><td><button type=\"button\" class=\"btn btn-glass btn-small\" data-edit=\"' + p.id + '\">Edit</button></td></tr>';\n        }).join(\"\") + \"</tbody></table></div>\";\n      app.querySelectorAll(\"[data-edit]\").forEach(function (b) { b.addEventListener(\"click\", function () {\n        edit(posts.filter(function (p) { return String(p.id) === b.getAttribute(\"data-edit\"); })[0]);\n      }); });\n    }).catch(fail(\"posts\"));\n  }\n\n  function field(name, label, value, opts) {\n    opts = opts || {};\n    var input = opts.area ? '<textarea name=\"' + name + '\" rows=\"' + (opts.rows || 4) + '\"' + (opts.mono ? ' class=\"mono\"' : \"\") + \">\" + esc(value || \"\") + \"</textarea>\"\n      : '<input name=\"' + name + '\" value=\"' + esc(value || \"\") + '\"' + (opts.type ? ' type=\"' + opts.type + '\"' : \"\") + \">\";\n    return '<label class=\"bl-field' + (opts.wide ? \" wide\" : \"\") + '\"><span>' + label + \"</span>\" + input + (opts.help ? \"<small>\" + opts.help + \"</small>\" : \"\") + \"</label>\";\n  }\n  function edit(p) {\n    p = p || { published: 1, format: \"md\" };\n    var html = p.format === \"html\";\n    app.innerHTML = tabs(p.id ? \"\" : \"new\") + '<form class=\"bl-editor\">' +\n      '<h2>' + (p.id ? \"Edit: \" + esc(p.title_en) : \"New post\") + \"</h2>\" +\n      '<div class=\"bl-grid2\">' + field(\"title_en\", \"Title (English)\", p.title_en) + field(\"title_ms\", \"Title (Malay, optional)\", p.title_ms) +\n      field(\"summary_en\", \"Summary (English)\", p.summary_en, { help: \"One or two sentences for the list of posts.\" }) + field(\"summary_ms\", \"Summary (Malay, optional)\", p.summary_ms) +\n      field(\"slug\", \"Address (/p/\u2026)\", p.slug, { help: \"Made from the title when empty.\" }) + field(\"created_at\", \"Date and time\", p.id ? localInput(p.created_at) : \"\", { type: \"datetime-local\", help: p.id ? \"Your local time.\" : \"Empty: the moment you publish.\" }) + \"</div>\" +\n      field(\"cover\", \"Cover picture (optional)\", p.cover, { wide: true, help: \"Upload a picture below and press Use as cover, or paste an address.\" }) +\n      '<div class=\"bl-upload\"><input type=\"file\" accept=\"image/png,image/jpeg,image/webp,image/gif\" id=\"bl-file\"><button type=\"button\" class=\"btn btn-glass btn-small\" id=\"bl-up\">Upload picture</button>' +\n      '<span class=\"bl-muted\" id=\"bl-up-msg\"></span></div>' +\n      (html ? '<p class=\"bl-muted\">This post was imported from the old News page and is written in HTML.</p>' :\n        '<p class=\"bl-muted small\">Text: <code># Heading</code>, <code>**bold**</code>, <code>*italic*</code>, <code>- list</code>, <code>[link](https://\u2026)</code>, <code>![picture](/img/\u2026)</code>, <code>&gt; quote</code>, <code>```code```</code>.</p>') +\n      '<div class=\"bl-grid2\">' + field(\"body_en\", \"Text (English)\", p.body_en, { area: true, rows: 18, mono: true }) + field(\"body_ms\", \"Text (Malay, optional)\", p.body_ms, { area: true, rows: 18, mono: true }) + \"</div>\" +\n      '<label class=\"bl-check\"><input type=\"checkbox\" name=\"published\"' + (p.published ? \" checked\" : \"\") + \"> Published (unticked: a draft only you can see here)</label>\" +\n      '<div class=\"btn-row\"><button class=\"btn btn-light\" type=\"submit\">' + (p.id ? \"Save\" : \"Publish\") + '</button><button class=\"btn btn-glass\" type=\"button\" id=\"bl-prev\">Preview</button>' +\n      (p.id ? '<button class=\"btn btn-ghost bl-danger\" type=\"button\" id=\"bl-del\">Delete post</button>' : \"\") + '</div><p class=\"bl-msg\" aria-live=\"polite\"></p>' +\n      '<div class=\"bl-preview bl-body\" hidden></div></form>';\n    var f = app.querySelector(\"form\"), msg = f.querySelector(\".bl-msg\");\n    var lastUpload = \"\";\n    f.querySelector(\"#bl-up\").addEventListener(\"click\", function () {\n      var file = f.querySelector(\"#bl-file\").files[0], um = f.querySelector(\"#bl-up-msg\");\n      if (!file) { um.textContent = \"Choose a picture first.\"; return; }\n      var fd = new FormData(); fd.append(\"file\", file);\n      um.textContent = \"Uploading\u2026\";\n      api(\"upload\", fd, true).then(function (d) {\n        lastUpload = d.url;\n        um.innerHTML = 'Uploaded: <code>' + esc(d.url) + '</code> <button type=\"button\" class=\"linklike\" id=\"bl-ins\">Insert in the text</button> \u00b7 <button type=\"button\" class=\"linklike\" id=\"bl-cov\">Use as cover</button>';\n        um.querySelector(\"#bl-ins\").addEventListener(\"click\", function () {\n          var ta = f.body_en; var s = ta.selectionStart || ta.value.length;\n          ta.value = ta.value.slice(0, s) + (html ? '\\n<figure><img src=\"' + lastUpload + '\" alt=\"\"></figure>\\n' : \"\\n![](\" + lastUpload + \")\\n\") + ta.value.slice(s);\n        });\n        um.querySelector(\"#bl-cov\").addEventListener(\"click\", function () { f.cover.value = lastUpload; });\n      }).catch(function (e) { um.textContent = e.message; });\n    });\n    f.querySelector(\"#bl-prev\").addEventListener(\"click\", function () {\n      var pv = f.querySelector(\".bl-preview\");\n      api(\"preview\", { text: f.body_en.value, format: p.format }).then(function (d) { pv.innerHTML = d.html; pv.hidden = false; });\n    });\n    if (p.id) f.querySelector(\"#bl-del\").addEventListener(\"click\", function (e) {\n      var b = e.currentTarget;\n      if (!b.getAttribute(\"data-sure\")) { b.setAttribute(\"data-sure\", \"1\"); b.textContent = \"Delete it for good?\"; return; }\n      api(\"posts/\" + p.id + \"/delete\", {}).then(showPosts);\n    });\n    f.addEventListener(\"submit\", function (e) {\n      e.preventDefault();\n      msg.textContent = \"Saving\u2026\";\n      var data = { id: p.id, format: p.format };\n      [\"title_en\", \"title_ms\", \"summary_en\", \"summary_ms\", \"slug\", \"cover\", \"body_en\", \"body_ms\"].forEach(function (k) { data[k] = f[k].value; });\n      data.created_at = f.created_at.value ? Math.floor(new Date(f.created_at.value).getTime() / 1000) : (p.id ? p.created_at : 0);\n      data.published = f.published.checked;\n      api(\"posts\", data).then(function (d) { msg.innerHTML = 'Saved: <a href=\"/p/' + esc(d.slug) + '\" target=\"_blank\" rel=\"noopener\">/p/' + esc(d.slug) + \"</a>\"; p.id = d.id; p.slug = d.slug; })\n        .catch(function (err) { msg.textContent = err.message; });\n    });\n  }\n\n  showOverview();\n})();\n";
const BLOG_CSS = "/* ---- the masthead ---- */\n.bl-mast { padding: clamp(18px, 3vw, 30px) 0 0; }\n.bl-mast-top { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; padding-bottom: 10px; border-bottom: 1px solid var(--line); color: var(--muted); font-size: .84rem; }\n.bl-mast-links { display: flex; gap: 16px; }\n.bl-mast-links a { color: var(--muted); text-decoration: none; font-weight: 600; }\n.bl-mast-links a:hover { color: var(--text); }\n.bl-mast-title { display: block; text-align: center; padding: clamp(14px, 2.4vw, 24px) 0 clamp(10px, 1.6vw, 16px); color: var(--text); text-decoration: none;\n  font: 700 clamp(2rem, 6vw, 3.8rem)/1 var(--font-display); letter-spacing: -.035em; }\n.bl-mast-title span { font-weight: 500; color: var(--muted); }\n.bl-mast-title b { font-weight: 700; color: var(--text); }\n.bl-mast-bar { display: flex; justify-content: space-between; align-items: center; gap: 14px; flex-wrap: wrap; padding: 10px 0; border-top: 3px double var(--line-strong); border-bottom: 1px solid var(--line-strong); }\n.bl-mast-sub { color: var(--muted); font-size: .88rem; text-transform: uppercase; letter-spacing: .1em; font-weight: 600; }\n.bl-mast.small .bl-mast-title { font-size: clamp(1.5rem, 3.6vw, 2.2rem); padding: 12px 0 10px; }\n.bl-search { display: flex; gap: 8px; min-width: min(100%, 320px); }\n.bl-search input { flex: 1; min-width: 0; height: 36px; padding: 0 12px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .92rem var(--font-text); }\n\n/* ---- the front page ---- */\n.bl-section { padding-top: clamp(22px, 3vw, 34px); }\n.bl-section-title { display: flex; align-items: center; gap: 12px; margin: clamp(28px, 4vw, 44px) 0 16px; font: 700 .8rem/1 var(--font-text); letter-spacing: .14em; text-transform: uppercase; color: var(--text); }\n.bl-section-title::after { content: \"\"; flex: 1; height: 1px; background: var(--line-strong); }\n.bl-kicker { display: block; color: var(--accent-text); font: 700 .76rem/1.3 var(--font-text); letter-spacing: .1em; text-transform: uppercase; }\n.bl-stats { color: var(--muted); font-size: .84rem; white-space: nowrap; }\n.bl-lead { display: grid; grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr); gap: clamp(18px, 3vw, 36px); align-items: center; padding-bottom: clamp(20px, 3vw, 30px); border-bottom: 1px solid var(--line); }\n.bl-lead:not(:has(.bl-lead-img)) { grid-template-columns: 1fr; }\n.bl-lead-img img, .bl-tile-img img, .bl-row-img img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; border-radius: var(--radius-m); border: 1px solid var(--line); background: var(--surface); }\n.bl-lead h2 { font: 700 clamp(1.6rem, 3.4vw, 2.5rem)/1.12 var(--font-display); letter-spacing: -.025em; margin: 10px 0 12px; }\n.bl-lead h2 a, .bl-tile h3 a, .bl-row h3 a { color: var(--text); text-decoration: none; }\n.bl-lead h2 a:hover, .bl-tile h3 a:hover, .bl-row h3 a:hover { color: var(--accent-text); }\n.bl-lead p { color: var(--muted); font-size: 1.05rem; line-height: 1.6; margin: 0 0 16px; }\n.bl-meta { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; font-size: .92rem; }\n.bl-more { font-weight: 600; text-decoration: none; }\n.bl-tiles { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(16px, 2.4vw, 28px); }\n.bl-tile { display: grid; gap: 8px; align-content: start; min-width: 0; }\n.bl-tile + .bl-tile { border-left: 1px solid var(--line); padding-left: clamp(16px, 2.4vw, 28px); }\n.bl-tile-img { margin-bottom: 4px; }\n.bl-tile h3 { font: 600 1.14rem/1.3 var(--font-display); margin: 0; }\n.bl-tile p { color: var(--muted); font-size: .93rem; margin: 0; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }\n.bl-columns { display: grid; grid-template-columns: minmax(0, 1fr) 300px; gap: clamp(24px, 4vw, 48px); align-items: start; }\n.bl-columns > div:empty { display: none; }\n.bl-columns:has(> div:empty) { grid-template-columns: 1fr; margin-top: 24px; }\n.bl-columns:has(> div:empty) .bl-side { grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); position: static; }\n.bl-rows { display: grid; }\n.bl-row { display: grid; grid-template-columns: 130px minmax(0, 1fr) 150px; gap: 18px; align-items: start; padding: 16px 0; border-top: 1px solid var(--line); }\n.bl-row:first-child { border-top: 0; padding-top: 0; }\n.bl-row:not(:has(.bl-row-img)) { grid-template-columns: 130px minmax(0, 1fr); }\n.bl-row .bl-kicker { color: var(--muted); padding-top: 4px; }\n.bl-row h3 { font: 600 1.08rem/1.3 var(--font-display); margin: 0 0 6px; }\n.bl-row p { color: var(--muted); font-size: .92rem; margin: 0; }\n.bl-pager { display: flex; justify-content: space-between; margin-top: 28px; padding-top: 18px; border-top: 1px solid var(--line); }\n.bl-empty, .bl-muted { color: var(--muted); }\n.bl-muted.small { font-size: .85rem; margin: 0; }\n\n/* ---- the side column ---- */\n.bl-side { display: grid; gap: 14px; position: sticky; top: calc(var(--head-h) + 20px); }\n.bl-box { border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); padding: 18px 20px; }\n.bl-box h2 { font: 700 .76rem/1 var(--font-text); letter-spacing: .12em; text-transform: uppercase; color: var(--muted); margin: 0 0 10px; }\n.bl-box p { color: var(--muted); font-size: .92rem; margin: 0 0 12px; }\n.bl-links { display: flex; gap: 8px; flex-wrap: wrap; }\n\n/* ---- a story ---- */\n.bl-post-section { padding-top: clamp(18px, 2.6vw, 28px); }\n.bl-main { min-width: 0; }\n.bl-post-head { padding-bottom: 18px; margin-bottom: 22px; border-bottom: 1px solid var(--line); }\n.bl-post h1 { font: 700 clamp(1.9rem, 4.4vw, 2.9rem)/1.1 var(--font-display); letter-spacing: -.03em; margin: 10px 0 14px; }\n.bl-standfirst { font-size: clamp(1.08rem, 1.8vw, 1.25rem); line-height: 1.55; color: var(--muted); margin: 0 0 16px; max-width: 40em; }\n.bl-byline { display: flex; align-items: center; gap: 10px; font-weight: 600; font-size: .92rem; }\n.bl-byline img { border-radius: 8px; }\n.bl-share { margin-left: auto; height: 32px; padding: 0 12px; border-radius: 999px; border: 1px solid var(--line-strong); background: transparent; color: var(--muted); font: 600 .84rem var(--font-text); cursor: pointer; }\n.bl-share:hover { color: var(--text); border-color: var(--accent); }\n.bl-hero { margin: 0 0 24px; }\n.bl-hero img, .bl-body img { width: 100%; height: auto; border-radius: 12px; border: 1px solid var(--line); }\n.bl-body { font-size: 1.05rem; line-height: 1.75; overflow-wrap: anywhere; max-width: 46em; }\n.bl-body > p:first-child::first-letter { float: left; font: 700 3.3em/.85 var(--font-display); margin: .06em .1em 0 0; color: var(--accent-text); }\n.bl-body h2 { font-size: 1.5rem; margin: 32px 0 10px; }\n.bl-body h3 { font-size: 1.18rem; margin: 24px 0 8px; }\n.bl-body figure { margin: 20px 0; }\n.bl-body figcaption { color: var(--muted); font-size: .88rem; margin-top: 6px; }\n.bl-body pre { overflow-x: auto; }\n.bl-body blockquote { margin: 18px 0; padding: 8px 18px; border-left: 3px solid var(--accent); background: var(--tint); border-radius: 0 10px 10px 0; }\n.bl-body .news-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 16px 0; }\n.bl-body .news-shot img { width: 100%; height: auto; }\n.bl-body .news-sum { padding: 12px 16px; border-radius: 12px; background: var(--tint); overflow-wrap: anywhere; }\n.bl-prevnext { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin: 26px 0 6px; }\n.bl-prevnext a { display: grid; gap: 4px; padding: 14px 16px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); color: var(--text); text-decoration: none; font-weight: 600; }\n.bl-prevnext a:hover { border-color: var(--accent); }\n.bl-prevnext a.next { text-align: right; }\n.bl-prevnext small { color: var(--muted); font-weight: 600; font-size: .8rem; text-transform: uppercase; letter-spacing: .08em; }\n\n/* ---- likes and dislikes ---- */\n.bl-react { display: flex; align-items: center; gap: 14px; flex-wrap: wrap; margin: 30px 0 8px; padding: 14px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }\n.bl-rx-label { color: var(--muted); font-size: .92rem; }\n.bl-rx { display: inline-flex; gap: 6px; }\n.bl-rx-btn { display: inline-flex; align-items: center; gap: 6px; height: 32px; padding: 0 10px; border-radius: 999px; border: 1px solid var(--line-strong); background: transparent; color: var(--muted); font: 600 .85rem var(--font-text); cursor: pointer; }\n.bl-rx-btn svg { width: 16px; height: 16px; }\n.bl-rx-btn:hover { border-color: var(--accent); color: var(--text); }\n.bl-rx-btn.on { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }\n.bl-warn { color: var(--bad); font-weight: 600; }\n\n/* ---- fields ---- */\n.wrap.narrow { max-width: 760px; }\n.bl-msg { min-height: 1.2em; margin: 2px 0 0; font-size: .92rem; }\n.bl-field { display: grid; gap: 6px; font-size: .88rem; font-weight: 600; color: var(--muted); }\n.bl-field input, .bl-field textarea {\n  height: 42px; padding: 0 12px; border-radius: 10px; border: 1px solid var(--line-strong); background: var(--bg); color: var(--text); font: 500 .95rem var(--font-text); }\n.btn-danger { background: var(--bad); color: #fff; border: 0; }\n.btn-danger:hover { filter: brightness(1.08); }\n.bl-field textarea { height: auto; padding: 10px 12px; line-height: 1.5; }\n.bl-field textarea.mono { font: .88rem/1.5 var(--font-mono); }\n.bl-field small { font-weight: 400; }\n.bl-field.wide { margin-top: 12px; }\n.bl-check { display: flex !important; align-items: center; gap: 8px; color: var(--text) !important; font-weight: 500 !important; }\n.bl-danger { color: var(--bad) !important; }\n.bl-tabs { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 4px; align-items: center; }\n.bl-tabs button { height: 38px; padding: 0 14px; border-radius: 10px; border: 1px solid var(--line-strong); background: transparent; color: var(--text); font: 600 .9rem var(--font-text); cursor: pointer; }\n.bl-tabs button.on { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }\n.bl-tab-link { margin-left: auto; font-weight: 600; }\n\n/* ---- admin ---- */\n#bl-admin .bl-tabs { margin-bottom: 20px; }\n#bl-admin h2 { font-size: 1.25rem; margin: 26px 0 12px; }\n.bl-editor { display: grid; gap: 14px; }\n.bl-grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }\n.bl-upload { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }\n.bl-preview { border: 1px dashed var(--line-strong); border-radius: 12px; padding: 16px 20px; }\n.bl-stats-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; margin-bottom: 12px; }\n.bl-stat { display: grid; gap: 4px; padding: 14px 16px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }\n.bl-stat b { font: 700 1.6rem/1 var(--font-display); }\n.bl-stat span { color: var(--muted); font-size: .85rem; }\n\n@media (max-width: 980px) {\n  .bl-columns { grid-template-columns: 1fr; }\n  .bl-side { position: static; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }\n}\n@media (max-width: 760px) {\n  .bl-lead { grid-template-columns: 1fr; }\n  .bl-tiles { grid-template-columns: 1fr; }\n  .bl-tile + .bl-tile { border-left: 0; padding-left: 0; border-top: 1px solid var(--line); padding-top: 18px; }\n  .bl-row, .bl-row:not(:has(.bl-row-img)) { grid-template-columns: minmax(0, 1fr) 96px; }\n  .bl-row:not(:has(.bl-row-img)) { grid-template-columns: 1fr; }\n  .bl-row .bl-kicker { grid-column: 1 / -1; padding: 0; }\n  .bl-grid2, .bl-body .news-pair, .bl-prevnext { grid-template-columns: 1fr; }\n  .bl-prevnext a.next { text-align: left; }\n  .bl-mast-top { justify-content: center; }\n  .bl-mast-bar { justify-content: center; }\n  .bl-mast-sub { text-align: center; }\n  .bl-search { width: 100%; }\n}\n\n/* ---- small parts ---- */\n.bl-ico svg { width: 20px; height: 20px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }\n.bl-msg:empty { display: none; }\n.bl-ico { display: inline-grid; place-items: center; flex: none; width: 38px; height: 38px; border-radius: 11px; background: var(--tint); color: var(--accent-text); }\n.bl-ico.big { width: 52px; height: 52px; border-radius: 14px; }\n.bl-ico.big svg { width: 26px; height: 26px; }\n.bl-ico.ok { background: color-mix(in srgb, var(--ok) 16%, transparent); color: var(--ok); }\n\n/* ---- the feed page ---- */\n.bl-feed-head { display: grid; grid-template-columns: 52px minmax(0, 1fr); gap: 18px; align-items: start; }\n.bl-feed-head h1 { font: 700 clamp(1.7rem, 3.6vw, 2.4rem)/1.1 var(--font-display); letter-spacing: -.03em; margin: 2px 0 10px; }\n.bl-feed-head p { margin: 0; max-width: 40em; }\n.bl-feed-url { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-top: 22px; padding: 14px; border: 1px solid var(--line); border-radius: var(--radius-m); background: var(--surface); }\n.bl-feed-url code { flex: 1 1 240px; min-width: 0; padding: 8px 12px; border-radius: 8px; background: var(--bg); border: 1px solid var(--line); font: 600 .95rem var(--font-mono); overflow-wrap: anywhere; }\n\n@media (max-width: 420px) {\n  .bl-feed-head { grid-template-columns: 1fr; gap: 12px; }\n}\n\n/* ---- the review box ---- */\n.bl-box-review { border-color: color-mix(in srgb, var(--accent) 45%, var(--line)); background: radial-gradient(140% 120% at 0% 0%, color-mix(in srgb, var(--accent) 16%, transparent), transparent 65%), var(--surface); }\n.bl-stars { display: flex; gap: 4px; margin: 0 0 10px; color: #F5B83D; }\n.bl-stars svg { width: 18px; height: 18px; fill: currentColor; }\n.bl-rx-err { margin-left: 8px; color: var(--bad); font-size: .82rem; }\n\n/* ---- covers for posts without a picture ---- */\n.bl-ph { position: relative; display: grid; place-items: center; aspect-ratio: 16 / 9; border-radius: var(--radius-m); overflow: hidden; border: 1px solid var(--line); text-decoration: none; color: #fff;\n  background: radial-gradient(120% 120% at 0% 0%, #8B5CF6, transparent 55%), radial-gradient(120% 120% at 100% 100%, #3E7BFA, transparent 55%), #1A1433; }\n.bl-ph-1 { background: radial-gradient(120% 120% at 100% 0%, #8B5CF6, transparent 55%), radial-gradient(120% 120% at 0% 100%, #E0529C, transparent 55%), #1E1430; }\n.bl-ph-2 { background: radial-gradient(120% 120% at 0% 100%, #8B5CF6, transparent 55%), radial-gradient(120% 120% at 100% 0%, #13A8A0, transparent 55%), #121B2E; }\n.bl-ph-3 { background: radial-gradient(120% 120% at 50% 0%, #6D28D9, transparent 60%), radial-gradient(120% 120% at 50% 100%, #3E7BFA, transparent 60%), #15152B; }\n.bl-ph::after { content: \"\"; position: absolute; inset: 0; background-image: linear-gradient(rgba(255,255,255,.06) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.06) 1px, transparent 1px); background-size: 28px 28px; mask-image: radial-gradient(closest-side, #000, transparent); }\n.bl-ph-in { position: relative; z-index: 1; display: flex; align-items: center; gap: 12px; }\n.bl-ph-in img { width: 44px; height: 44px; filter: drop-shadow(0 6px 16px rgba(0,0,0,.35)); }\n.bl-ph-in span { display: grid; text-align: left; line-height: 1.15; }\n.bl-ph-in b { font: 700 1rem var(--font-display); letter-spacing: -.01em; }\n.bl-ph-in em { font: 600 .86rem var(--font-mono); font-style: normal; opacity: .8; }\n.bl-lead-img.bl-ph .bl-ph-in img { width: 64px; height: 64px; }\n.bl-lead-img.bl-ph .bl-ph-in b { font-size: 1.4rem; }\n.bl-lead-img.bl-ph .bl-ph-in em { font-size: 1rem; }\n.bl-row-img.bl-ph .bl-ph-in { gap: 0; }\n.bl-row-img.bl-ph .bl-ph-in span { display: none; }\n.bl-row-img.bl-ph .bl-ph-in img { width: 32px; height: 32px; }\n\n/* ---- likes and dislikes in the lists ---- */\n.bl-stats { display: inline-flex; gap: 12px; color: var(--muted); font-size: .84rem; }\n.bl-stats span { display: inline-flex; align-items: center; gap: 4px; }\n.bl-stats svg { width: 14px; height: 14px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }\n\n/* tiles: the same width for each, with a line between them */\n.bl-tiles { --tg: clamp(16px, 2.4vw, 28px); gap: var(--tg); }\n.bl-tile { position: relative; }\n.bl-tile + .bl-tile { border-left: 0; padding-left: 0; }\n.bl-tile + .bl-tile::before { content: \"\"; position: absolute; top: 0; bottom: 0; left: calc(var(--tg) / -2); border-left: 1px solid var(--line); }\n@media (max-width: 760px) { .bl-tile + .bl-tile::before { display: none; } .bl-tile + .bl-tile { border-top: 1px solid var(--line); padding-top: 18px; } }\n.bl-rx-info { color: var(--muted); }\n\n/* ---- like, dislike, and share under a story ---- */\n.bl-react { gap: 12px; }\n.bl-react .bl-rx-btn, .bl-react .bl-share { height: 40px; padding: 0 16px; font-size: .92rem; }\n.bl-react .bl-rx-btn svg, .bl-share svg { width: 18px; height: 18px; fill: none; stroke: currentColor; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }\n.bl-react .bl-share { display: inline-flex; align-items: center; gap: 8px; }\n.bl-react .bl-rx-err { flex-basis: 100%; margin: 0; }\n@media (max-width: 560px) { .bl-react .bl-rx-label { flex-basis: 100%; } }\n";

const SITE = "https://choutes.com";
const HOST = "https://blog.choutes.com";
const TEAM = "red-feather-63c2.cloudflareaccess.com";
const DISCORD = "https://discord.gg/nYdsKv7Fra";
const V = "18";                      // version of the client files and of the edge cache keys
const DAY = 86400;
const SECURITY = {
  "strict-transport-security": "max-age=31536000",
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), serial=(), bluetooth=(), hid=(), display-capture=(), interest-cohort=()",
  "x-frame-options": "SAMEORIGIN",
  "cross-origin-opener-policy": "same-origin-allow-popups",
  "x-permitted-cross-domain-policies": "none",
};
// The cookie: "__Host-" keeps it on blog.choutes.com only, over HTTPS; Strict: never sent by other websites.
const ANON = "__Host-cb_anon";

// ---- small helpers -------------------------------------------------------------------------------
const now = () => Math.floor(Date.now() / 1000);
function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
// Chinese (Simplified) of the texts of the pages; a text without one is shown in English.
const ZH = {"Copy the address":"复制地址","Download":"下载","Download ChoutesOS":"下载 ChoutesOS","Follow the news":"关注新闻","In the feed now":"订阅源中的内容","Just now":"刚刚","Latest":"最新","Link copied":"链接已复制","More news":"更多新闻","New versions, updates, and what is coming":"新版本、更新以及即将推出的内容","Newer":"较新","News":"新闻","No post matches your search.":"没有与您的搜索匹配的文章。","No posts yet.":"还没有文章。","Older":"较旧","Older news":"较早的新闻","Page not found":"找不到页面","Rate ChoutesOS":"为 ChoutesOS 评分","Read the story":"阅读全文","Report a problem":"报告问题","Search":"搜索","Something went wrong. Try again.":"出了点问题。请重试。","The fastest way is the #bug-reports channel on Discord. GitHub issues work too.":"最快的方式是 Discord 上的 #bug-reports 频道。也可以使用 GitHub issues。","The newest version of ChoutesOS.":"ChoutesOS 的最新版本。","This page does not exist. <a href=\"/\">See all news</a>.":"此页面不存在。<a href=\"/\">查看所有新闻</a>。","Top stories":"热门文章","Tried it? A review on DistroScope or SourceForge takes a minute and helps other people find ChoutesOS.":"用过了吗？在 DistroScope 或 SourceForge 上写一条评价只需一分钟，还能帮助其他人发现 ChoutesOS。","View the XML":"查看 XML","Was this helpful?":"这篇文章有帮助吗？","You already reacted from this connection; your earlier choice was changed.":"您已经从此网络连接做出过反应；之前的选择已被更改。","updated":"更新于","News &amp; Updates":"新闻与更新","News & Updates":"新闻与更新","This is the RSS feed of the news of ChoutesOS. Add its address to a feed reader app, and every new post appears there by itself. No e-mail is needed.":"这是 ChoutesOS 新闻的 RSS 订阅源。将其地址添加到订阅阅读器应用中，每篇新文章都会自动出现在那里。无需电子邮件。"};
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
<title>@@TITLE@@ — ChoutesOS</title><meta name="description" content="@@DESC@@"><link rel="canonical" href="https://blog.choutes.com/@@PATH@@">
<link rel="stylesheet" href="/assets/css/site.css"><link rel="icon" href="/assets/img/icon.svg" type="image/svg+xml"></head>
<body><header class="site-header"><div class="wrap bar"><a class="brand" href="https://choutes.com/"><img class="logo-dark" src="/assets/img/logo-white.png" width="129" height="44" alt="ChoutesOS"><img class="logo-light" src="/assets/img/logo-dark.png" width="129" height="44" alt="ChoutesOS"></a></div></header>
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

// Content Security Policy: only this site and the pictures of choutes.com; inline scripts of the frame are
// allowed by their hash.
async function csp(html) {
  const hashes = [];
  const re = /<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/g;
  let m;
  while ((m = re.exec(html))) {
    const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(m[1]));
    hashes.push(`'sha256-${btoa(String.fromCharCode(...new Uint8Array(d)))}'`);
  }
  return [`default-src 'self'`, `script-src 'self' https://choutes.com ${hashes.join(" ")}`, `style-src 'self' 'unsafe-inline'`,
    `img-src 'self' data: https://choutes.com`, `font-src 'self'`, `connect-src 'self'`, `frame-src 'none'`,
    `form-action 'self'`, `base-uri 'self'`, `object-src 'none'`, `frame-ancestors 'self'`, `worker-src 'none'`, `manifest-src 'self'`, `upgrade-insecure-requests`].join("; ");
}

async function page(ctx, { title, titleMs, desc, path, body, status, noindex, image }) {
  let s = await shell(ctx);
  const ttl = esc(title), ttlMs = esc(titleMs || title);
  s = s.split("@@TITLE_MS@@").join(ttlMs).split("@@TITLE@@").join(ttl).split("@@DESC@@").join(esc(desc || ""))
       .split("@@PATH@@").join(esc(path || ""));
  if (image) s = s.replace(/https:\/\/choutes\.com\/assets\/img\/og-image\.jpg/g, image.startsWith("/") ? HOST + image : image);
  if (noindex && !s.includes('name="robots"')) s = s.replace("</head>", '<meta name="robots" content="noindex">\n</head>');
  s = s.replace("</head>", `<link rel="stylesheet" href="/static/blog.css?v=${V}">\n<link rel="alternate" type="application/rss+xml" title="ChoutesOS News &amp; Updates" href="/feed.xml">\n</head>`);
  // The loading screen comes from choutes.com itself, so its pictures are the ones the browser has already.
  s = s.replace('src="/assets/js/splash.js', 'src="https://choutes.com/assets/js/splash.js');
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
    <a class="bl-mast-title" href="/"><span>ChoutesOS</span> <b>${t("News", "Berita")}</b></a>
    <div class="bl-mast-bar"><span class="bl-mast-sub">${t("New versions, updates, and what is coming", "Versi baharu, kemas kini, dan apa yang akan datang")}</span>
    <form class="bl-search" action="/" role="search"><input type="search" name="q" value="${esc(q || "")}" placeholder="Search the news" data-placeholder-en="Search the news" data-placeholder-ms="Cari berita" aria-label="Search the news"><button class="btn btn-light btn-small" type="submit">${t("Search", "Cari")}</button></form></div>
  </div></section>`;
}

const SIDE = `<aside class="bl-side">
  <div class="bl-box"><h2>${t("Report a problem", "Laporkan masalah")}</h2>
    <p>${t("The fastest way is the #bug-reports channel on Discord. GitHub issues work too.", "Cara paling pantas ialah saluran #bug-reports di Discord. Isu GitHub juga boleh digunakan.")}</p>
    <div class="bl-links"><a class="btn btn-light btn-small" href="${DISCORD}" target="_blank" rel="noopener">Discord</a>
    <a class="btn btn-glass btn-small" href="https://github.com/ChoutesOS/ChoutesOS/issues/new?template=bug_report.yml" target="_blank" rel="noopener">GitHub</a></div></div>
  <div class="bl-box bl-box-review"><h2>${t("Rate ChoutesOS", "Nilai ChoutesOS")}</h2>
    <div class="bl-stars" aria-hidden="true">${'<svg viewBox="0 0 24 24"><path d="M12 2.8l2.8 5.8 6.4.9-4.6 4.5 1.1 6.3L12 17.3l-5.7 3 1.1-6.3-4.6-4.5 6.4-.9z"/></svg>'.repeat(5)}</div>
    <p>${t("Tried it? A review on DistroScope or SourceForge takes a minute and helps other people find ChoutesOS.", "Sudah mencuba? Ulasan di DistroScope atau SourceForge hanya seminit dan membantu orang lain menemui ChoutesOS.")}</p>
    <div class="bl-links"><a class="btn btn-light btn-small" href="https://www.distroscope.com/en/distro/choutes-os/" target="_blank" rel="noopener">DistroScope</a>
    <a class="btn btn-glass btn-small" href="https://sourceforge.net/projects/choutes-project/reviews/" target="_blank" rel="noopener">SourceForge</a></div></div>
  <div class="bl-box"><h2>${t("Download", "Muat turun")}</h2>
    <p>${t("The newest version of ChoutesOS.", "Versi terbaharu ChoutesOS.")}</p>
    <a class="btn btn-glass btn-small" href="${SITE}/download.html">${t("Download ChoutesOS", "Muat turun ChoutesOS")}</a></div>
</aside>`;

// Likes and dislikes of a post.
const RX = (id, v) => `(SELECT COUNT(*) FROM anon_reactions WHERE kind='post' AND target_id=${id} AND value=${v})`;
const COUNTS = `${RX("p.id", 1)} AS likes, ${RX("p.id", -1)} AS dislikes`;
// A post without a picture gets a cover of its own: the ChoutesOS mark, and the version in its title.
function cover(p, cls) {
  if (p.cover) return `<a class="${cls}" href="/p/${esc(p.slug)}" tabindex="-1" aria-hidden="true"><img src="${esc(p.cover)}" alt="" loading="lazy"></a>`;
  const ver = (String(p.title_en || "").match(/\d{4}\.\d{2}\.\d{2}/) || String(p.slug || "").match(/\d{4}\.\d{2}\.\d{2}/) || [""])[0];
  return `<a class="${cls} bl-ph bl-ph-${(p.id || 0) % 4}" href="/p/${esc(p.slug)}" tabindex="-1" aria-hidden="true"><span class="bl-ph-in"><img src="/assets/img/icon.svg" alt="" width="44" height="44">
    <span><b>ChoutesOS</b>${ver ? `<em>${esc(ver)}</em>` : `<em>${t("News", "Berita")}</em>`}</span></span></a>`;
}
const I_UP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11v9H4v-9zM7 11l4-8a2 2 0 012 2v4h5.5a2 2 0 012 2.3l-1.2 7A2 2 0 0117.3 20H7"/></svg>';
const I_DOWN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17 13V4h3v9zM17 13l-4 8a2 2 0 01-2-2v-4H5.5a2 2 0 01-2-2.3l1.2-7A2 2 0 016.7 4H17"/></svg>';
const I_SHARE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 15V4M8 7.5L12 3.5l4 4M6 11H5v9h14v-9h-1"/></svg>';
function stats(p) {
  return `<span class="bl-stats"><span title="Likes">${I_UP}${p.likes || 0}</span><span title="Dislikes">${I_DOWN}${p.dislikes || 0}</span></span>`;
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
  return page(ctx, { title: "News & Updates", titleMs: "Berita & Kemas Kini", desc: "News and updates of ChoutesOS: new versions, the updates for installed computers, and what is coming.", path: n > 1 || q ? qs(n) : "", body });
}

function readingTime(html) {
  const words = String(html || "").replace(/<span lang="ms">[\s\S]*?<\/span>|<div lang="ms">[\s\S]*?<\/div>/g, "").replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
  const m = Math.max(1, Math.round(words / 200));
  return t3(`${m} min read`, `${m} min bacaan`, `阅读约 ${m} 分钟`);
}

// The like and dislike buttons; blog.js marks the choice of this reader.
function reactBar(p) {
  const b = (v, icon, n, label) => `<button type="button" class="bl-rx-btn" data-v="${v}" aria-pressed="false" aria-label="${label}" title="${label}">${icon}<b>${n || 0}</b></button>`;
  return `<span class="bl-rx" data-id="${p.id}">${b(1, I_UP, p.likes, "Like")}${b(-1, I_DOWN, p.dislikes, "Dislike")}</span>`;
}

async function postPage(env, ctx, slug) {
  const p = await env.DB.prepare(`SELECT p.*, ${COUNTS} FROM posts p WHERE slug=?1 AND published=1`).bind(slug).first();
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
      <div class="bl-byline"><img src="/assets/img/icon.svg" alt="" width="28" height="28"><span>ChoutesOS</span></div></div>
      ${hero}
      <div class="bl-body">${html}</div>
      <div class="bl-react" data-id="${p.id}"><span class="bl-rx-label">${t("Was this helpful?", "Adakah ini membantu?")}</span><span class="bl-rx-slot">${reactBar(p)}</span>
        <button type="button" class="bl-share" data-url="${HOST}/p/${esc(p.slug)}" data-title="${esc(p.title_en)}" data-title-ms="${esc(p.title_ms || p.title_en)}">${I_SHARE}<span>${t3("Share", "Kongsi", "分享")}</span></button></div>
    </article>
    ${nav}
    </div>${SIDE}</div>
    ${others.length ? `<h2 class="bl-section-title">${t("More news", "Berita lain")}</h2><div class="bl-tiles">${others.map(tile).join("")}</div>` : ""}
    </div></section>
    <script src="/static/blog.js?v=${V}" defer></script>`;
  return page(ctx, { title: p.title_en, titleMs: p.title_ms || p.title_en, desc: p.summary_en || p.title_en, path: `p/${p.slug}`, body, image: p.cover });
}

const ICON_RSS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19h.01M5 11a8 8 0 018 8M5 4a15 15 0 0115 15"/></svg>';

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
      <div class="bl-feed-head"><span class="bl-ico big">${ICON_RSS}</span><div><h1>${t("Follow the news", "Ikuti berita")}</h1>
      <p class="bl-muted">${t("This is the RSS feed of the news of ChoutesOS. Add its address to a feed reader app, and every new post appears there by itself. No e-mail is needed.",
        "Ini suapan RSS berita ChoutesOS. Tambah alamatnya ke aplikasi pembaca suapan, dan setiap hantaran baharu muncul di sana dengan sendirinya. Tiada e-mel diperlukan.")}</p></div></div>
      <div class="bl-feed-url"><code>${HOST}/feed.xml</code><button type="button" class="btn btn-light btn-small" data-copy="${HOST}/feed.xml">${t("Copy the address", "Salin alamat")}</button>
      <a class="btn btn-glass btn-small" href="/feed.xml?xml">${t("View the XML", "Lihat XML")}</a></div>
      <h2 class="bl-section-title">${t("In the feed now", "Dalam suapan sekarang")}</h2><div class="bl-rows">${list}</div></div>${SIDE}</div></div></section>
      <script src="/static/blog.js?v=${V}" defer></script>`;
    return page(ctx, { title: "RSS feed", titleMs: "Suapan RSS", desc: "The RSS feed of the news of ChoutesOS.", path: "feed.xml", body, noindex: true });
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
  <title>ChoutesOS News &amp; Updates</title>
  <link>${HOST}/</link>
  <atom:link href="${HOST}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>New versions, updates, and what is coming for ChoutesOS.</description>
  <language>en</language>
  <lastBuildDate>${last}</lastBuildDate>
  <image><url>${SITE}/assets/img/apple-touch-icon.png</url><title>ChoutesOS News &amp; Updates</title><link>${HOST}/</link></image>${items}
</channel>
</rss>
`, { headers: { "content-type": "application/rss+xml; charset=utf-8", "cache-control": "public, max-age=300", "vary": "sec-fetch-dest", "x-content-type-options": "nosniff" } });
}

// ---- readers: likes and dislikes, without an account ---------------------------------------------------
function cookieValue(request, name) {
  const m = (request.headers.get("cookie") || "").match(new RegExp("(?:^|; )" + name + "=([^;]*)"));
  return m ? m[1] : null;
}
// The limit per connection (the binding RL keeps nothing).
async function limited(env, request) {
  if (!env.RL) return false;
  const { success } = await env.RL.limit({ key: "react:" + (request.headers.get("cf-connecting-ip") || "-") });
  return !success;
}
async function anonId(request, env) {
  const raw = cookieValue(request, ANON);
  return raw && /^[A-Za-z0-9_-]{32}$/.test(raw) ? sha256(`${env.PEPPER}:anon:${raw}`) : null;
}
function ipOf(request) { return (request.headers.get("cf-connecting-ip") || "").slice(0, 45) || null; }
function countryOf(request) { const c = request.cf && request.cf.country; return /^[A-Z]{2}$/.test(c || "") && c !== "XX" && c !== "T1" ? c : null; }
// A keyed hash of the IP address (the address itself is not kept).
async function ipKey(env, request) { const ip = ipOf(request); return ip ? sha256(`${env.PEPPER}:ip:${ip}`) : null; }
async function api(request, env, ctx, path) {
  const method = request.method;
  if (method !== "GET" && !sameOrigin(request)) return fail(403, "Not allowed.", "Tidak dibenarkan.");
  if (method === "POST" && parseInt(request.headers.get("content-length") || "0", 10) > 32 * 1024) return fail(413, "The request is too large.", "Permintaan terlalu besar.");
  if (method === "POST" && !path.startsWith("admin/") && !/^application\/json\b/.test(request.headers.get("content-type") || "")) return fail(415, "Not allowed.", "Tidak dibenarkan.");
  if (method === "POST" && path === "react" && await limited(env, request)) return fail(429, "Too many tries from this connection. Wait a minute.", "Terlalu banyak cubaan dari sambungan ini. Tunggu seminit.");
  const body = method === "POST" ? await request.json().catch(() => ({})) : {};
  if (!body || typeof body !== "object" || Array.isArray(body)) return fail(400, "Not allowed.", "Tidak dibenarkan.");
  let m;

  // The latest posts, for the home page of choutes.com.
  if (path === "posts" && method === "GET") {
    const n = Math.max(1, Math.min(6, parseInt(new URL(request.url).searchParams.get("limit") || "3", 10) || 3));
    const rows = (await env.DB.prepare(`SELECT slug, title_en, title_ms, summary_en, summary_ms, cover, created_at FROM posts WHERE published=1 ORDER BY created_at DESC LIMIT ${n}`).all()).results;
    return json({ posts: rows }, 200, { "cache-control": "public, max-age=60", "access-control-allow-origin": "*" });
  }

  // The likes and dislikes of a post, and the choice of this reader.
  if ((m = path.match(/^posts\/(\d+)\/reactions$/)) && method === "GET") {
    const id = parseInt(m[1], 10);
    if (!(await env.DB.prepare("SELECT id FROM posts WHERE id=?1 AND published=1").bind(id).first())) return fail(404, "No such post.", "Tiada hantaran ini.");
    const r = await env.DB.prepare(`SELECT ${RX("?1", 1)} AS likes, ${RX("?1", -1)} AS dislikes,
        (SELECT value FROM anon_reactions WHERE kind='post' AND target_id=?1 AND (anon=?2 OR ip_hash=?3) ORDER BY anon=?2 DESC, at DESC LIMIT 1) AS mine`)
      .bind(id, await anonId(request, env) || "-", await ipKey(env, request) || "-").first();
    return json({ likes: r.likes || 0, dislikes: r.dislikes || 0, mine: r.mine || null });
  }

  // Like, dislike, or undo it: a random number in the cookie, kept only as a hash.
  if (path === "react" && method === "POST") {
    const id = parseInt(body.id, 10), value = parseInt(body.value, 10);
    if (!(id > 0) || ![1, -1, 0].includes(value)) return fail(400, "Not a reaction.", "Bukan reaksi.");
    if (!(await env.DB.prepare("SELECT id FROM posts WHERE id=?1 AND published=1").bind(id).first())) return fail(404, "Not found.", "Tidak ditemui.");
    const headers = {};
    let raw = cookieValue(request, ANON);
    if (!raw || !/^[A-Za-z0-9_-]{32}$/.test(raw)) {
      raw = b64url(randomBytes(24));
      headers["set-cookie"] = `${ANON}=${raw}; Path=/; Max-Age=${365 * DAY}; HttpOnly; Secure; SameSite=Strict`;
    }
    const anon = await sha256(`${env.PEPPER}:anon:${raw}`), ik = await ipKey(env, request);
    // The like of this browser, or else of this connection (a new browser, or cleared cookies, changes the
    // same like instead of adding one).
    const had = await env.DB.prepare("SELECT anon FROM anon_reactions WHERE kind='post' AND target_id=?1 AND (anon=?2 OR ip_hash=?3) ORDER BY anon=?2 DESC, at DESC LIMIT 1").bind(id, anon, ik || "-").first();
    const key = had ? had.anon : anon;
    if (value === 0) await env.DB.prepare("DELETE FROM anon_reactions WHERE kind='post' AND target_id=?1 AND (anon=?2 OR (ip_hash=?3 AND ?3<>'-'))").bind(id, key, ik || "-").run();
    else await env.DB.prepare("INSERT INTO anon_reactions (kind, target_id, anon, value, at, ip_hash) VALUES ('post', ?1, ?2, ?3, ?4, ?5) ON CONFLICT(kind, target_id, anon) DO UPDATE SET value=excluded.value, at=excluded.at, ip_hash=COALESCE(excluded.ip_hash, ip_hash)").bind(id, key, value, now(), ik).run();
    const c = await env.DB.prepare(`SELECT ${RX("?1", 1)} AS likes, ${RX("?1", -1)} AS dislikes`).bind(id).first();
    return json({ likes: c.likes || 0, dislikes: c.dislikes || 0, mine: value || null, already: !!had && value !== 0 && had.anon !== anon }, 200, headers);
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
  const who = await accessEmail(request, env);
  if (!who) return fail(403, "Only the maintainer can do this.", "Hanya penyelenggara boleh melakukan ini.");
  const method = request.method;
  let m;
  if (path === "overview" && method === "GET") {
    return json({ counts: await env.DB.prepare(`SELECT (SELECT COUNT(*) FROM posts WHERE published=1) AS posts, (SELECT COUNT(*) FROM posts WHERE published=0) AS drafts,
      (SELECT COUNT(*) FROM anon_reactions WHERE kind='post' AND value=1) AS likes, (SELECT COUNT(*) FROM anon_reactions WHERE kind='post' AND value=-1) AS dislikes`).first() });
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
      env.DB.prepare("DELETE FROM anon_reactions WHERE kind='post' AND target_id=?1").bind(id),
      env.DB.prepare("DELETE FROM posts WHERE id=?1").bind(id),
    ]);
    return json({ ok: true });
  }
  if (path === "preview" && method === "POST") return json({ html: bodyHTML({ format: body.format === "html" ? "html" : "md", body_en: body.text || "" }) });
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
      if (path === "/admin" || path === "/admin/") return adminPage(ctx);
      if (path === "/feed.xml") return feed(request, env, ctx);
      if (path === `/static/blog.js`) return staticFile(CLIENT_JS, "text/javascript; charset=utf-8");
      if (path === `/static/admin.js`) return staticFile(ADMIN_JS, "text/javascript; charset=utf-8");
      if (path === `/static/blog.css`) return staticFile(BLOG_CSS, "text/css; charset=utf-8");
      if (path.startsWith("/assets/") || path === "/favicon.ico") return assetProxy(request, url, ctx);
      if ((m = path.match(/^\/(img\/[A-Za-z0-9._-]+)$/))) return (await r2File(env, m[1], ctx)) || notFound(ctx);
      if (path === "/robots.txt") return new Response("User-agent: *\nDisallow: /admin\nDisallow: /api/\n", { headers: { "content-type": "text/plain" } });
      return notFound(ctx);
    } catch (e) {
      return new Response("The news cannot be shown right now. Try again in a moment.\n", { status: 503, headers: { "content-type": "text/plain; charset=utf-8" } });
    }
  }
}
