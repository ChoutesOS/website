// help.choutes.com (Cloudflare Pages): the pages of the Help Center.
const OLD = { "/choutesos-store.html": "/software.html", "/choutesos-store": "/software",
  "/driver-manager.html": "/drivers.html", "/driver-manager": "/drivers",
  "/system-health.html": "/task-manager.html", "/system-health": "/task-manager",
  "/game-center.html": "/gaming.html", "/game-center": "/gaming",
  "/kernel-manager.html": "/kernels-and-boot.html", "/kernel-manager": "/kernels-and-boot" };
const SECURITY = {
  "x-content-type-options": "nosniff",
  "referrer-policy": "strict-origin-when-cross-origin",
  "permissions-policy": "camera=(), microphone=(), geolocation=(), interest-cohort=()",
};
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "wiki.choutes.com") {
      url.hostname = "help.choutes.com";
      return Response.redirect(url.toString(), 301);
    }
    if (OLD[url.pathname]) return Response.redirect(new URL(OLD[url.pathname] + url.search, url).toString(), 301);
    const res = await env.ASSETS.fetch(request);
    let out = new Response(res.body, res);
    for (const [k, v] of Object.entries(SECURITY)) out.headers.set(k, v);
    const type = out.headers.get("content-type") || "";
    if (type.startsWith("text/html")) {
      out.headers.set("cache-control", "no-cache");
      const cc = String((request.cf && request.cf.country) || "").replace(/[^A-Z]/g, "").slice(0, 2);
      out = new HTMLRewriter().on("html", { element(e) { e.setAttribute("data-cc", cc); } }).transform(out);
    } else if (url.pathname.startsWith("/assets/")) out.headers.set("cache-control", "public, max-age=604800");
    return out;
  },
};
