// help.choutes.com (Cloudflare Pages): the pages of the Help Center.
const OLD = {"/choutesos-store.html": "/software.html", "/driver-manager.html": "/drivers.html", "/system-health.html": "/task-manager.html", "/game-center.html": "/gaming.html", "/kernel-manager.html": "/troubleshooting.html", "/before-installing.html": "/installation.html", "/dual-boot.html": "/installation.html", "/terminal.html": "/troubleshooting.html", "/snapshots.html": "/recovery.html", "/cleaner.html": "/storage.html", "/applications.html": "/software.html", "/welcome.html": "/first-start.html", "/restore-points.html": "/recovery.html", "/choutes-command.html": "/troubleshooting.html", "/hardware.html": "/devices.html", "/performance.html": "/gaming.html", "/kernels-and-boot.html": "/troubleshooting.html", "/reset-system.html": "/recovery.html", "/keyboard-shortcuts.html": "/desktop.html", "/everyday-tasks.html": "/desktop.html", "/older-versions.html": "/updates.html", "/laptops.html": "/devices.html", "/accessibility.html": "/desktop.html", "/logs-and-reports.html": "/get-help.html", "/repo-mirror.html": "/packages.html", "/glossary.html": "/faq.html", "/choutesos-store": "/software", "/driver-manager": "/drivers", "/system-health": "/task-manager", "/game-center": "/gaming", "/kernel-manager": "/troubleshooting", "/before-installing": "/installation", "/dual-boot": "/installation", "/terminal": "/troubleshooting", "/snapshots": "/recovery", "/cleaner": "/storage", "/applications": "/software", "/welcome": "/first-start", "/restore-points": "/recovery", "/choutes-command": "/troubleshooting", "/hardware": "/devices", "/performance": "/gaming", "/kernels-and-boot": "/troubleshooting", "/reset-system": "/recovery", "/keyboard-shortcuts": "/desktop", "/everyday-tasks": "/desktop", "/older-versions": "/updates", "/laptops": "/devices", "/accessibility": "/desktop", "/logs-and-reports": "/get-help", "/repo-mirror": "/packages", "/glossary": "/faq"};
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
