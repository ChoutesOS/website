// choutes-guard (Cloudflare Worker, runs every minute): turns on "I'm Under Attack" mode for the
// zone choutes.com (choutes.com, help.choutes.com, packages.choutes.com) when the websites get far
// more requests than people can make, and turns it off again when the traffic has been normal for
// a while.
//
// Settings (Worker > Settings > Variables and Secrets):
//   CF_API_TOKEN   secret: API token with Zone > Zone Settings > Edit and Zone > Analytics > Read,
//                  for the zone choutes.com only
//   ZONE_ID        the Zone ID of choutes.com (Overview page of the zone, right column)
//   THRESHOLD      optional: requests per minute that count as an attack (default 3000)
//   CALM_MINUTES   optional: minutes of normal traffic before the mode is turned off (default 30)
//   NORMAL_LEVEL   optional: the security level outside an attack (default "medium")
//   DISCORD_WEBHOOK  optional secret: a Discord webhook; a message is posted only when the mode is
//                  turned on or off (no numbers, so the message tells an attacker nothing)
// Open the address of the Worker in a browser to see the state now: the security level, the
// requests of the last minutes, and what the next run would do (it changes nothing itself).

const API = "https://api.cloudflare.com/client/v4";

async function cf(env, path, init = {}) {
  const r = await fetch(API + path, {
    ...init,
    headers: { authorization: `Bearer ${env.CF_API_TOKEN}`, "content-type": "application/json", ...(init.headers || {}) },
  });
  const body = await r.json().catch(() => ({}));
  if (!r.ok || body.success === false) {
    throw new Error(`${path}: ${r.status} ${JSON.stringify(body.errors || body).slice(0, 300)}`);
  }
  return body;
}

// Requests per minute of the whole zone, newest minute first (the analytics lag 1-3 minutes).
async function perMinute(env, minutes) {
  const until = new Date(Date.now() - 60 * 1000);
  const since = new Date(until.getTime() - minutes * 60 * 1000);
  const query = `query ($zone: String!, $since: Time!, $until: Time!) {
    viewer { zones(filter: { zoneTag: $zone }) {
      httpRequestsAdaptiveGroups(limit: 100, filter: { datetime_geq: $since, datetime_lt: $until },
                                 orderBy: [datetimeMinute_DESC]) {
        count
        dimensions { datetimeMinute }
      } } } }`;
  const body = await cf(env, "/graphql", {
    method: "POST",
    body: JSON.stringify({ query, variables: { zone: env.ZONE_ID, since: since.toISOString(), until: until.toISOString() } }),
  });
  if (body.errors && body.errors.length) throw new Error("analytics: " + JSON.stringify(body.errors).slice(0, 300));
  const groups = body.data.viewer.zones[0]?.httpRequestsAdaptiveGroups || [];
  // Minutes without any request are missing from the answer: they count as 0.
  const byMinute = new Map(groups.map((g) => [g.dimensions.datetimeMinute, g.count]));
  const out = [];
  for (let i = 0; i < minutes; i++) {
    const m = new Date(until.getTime() - (i + 1) * 60 * 1000);
    m.setUTCSeconds(0, 0);
    out.push(byMinute.get(m.toISOString().replace(".000Z", "Z")) || 0);
  }
  return out;
}

async function decide(env, dryRun = false) {
  const threshold = parseInt(env.THRESHOLD || "3000", 10);
  const calm = parseInt(env.CALM_MINUTES || "30", 10);
  const normal = env.NORMAL_LEVEL || "medium";
  const level = (await cf(env, `/zones/${env.ZONE_ID}/settings/security_level`)).result.value;
  const rpm = await perMinute(env, Math.max(calm, 3));
  let action = "none";
  if (level !== "under_attack") {
    // Two minutes in a row above the threshold: an attack, not a single busy moment.
    if (rpm[0] >= threshold && rpm[1] >= threshold) {
      if (dryRun) return report("would turn on I'm Under Attack");
      await cf(env, `/zones/${env.ZONE_ID}/settings/security_level`, { method: "PATCH", body: JSON.stringify({ value: "under_attack" }) });
      action = "turned on I'm Under Attack";
    }
  } else if (rpm.slice(0, calm).every((n) => n < threshold / 2)) {
    // Challenged requests are still counted, so the numbers fall only when the attack stops; the
    // mode stays on until CALM_MINUTES in a row were below half the threshold.
    if (dryRun) return report(`would turn off I'm Under Attack (back to ${normal})`);
    await cf(env, `/zones/${env.ZONE_ID}/settings/security_level`, { method: "PATCH", body: JSON.stringify({ value: normal }) });
    action = `turned off I'm Under Attack (back to ${normal})`;
  }
  return report(action);
  function report(what) {
    return { time: new Date().toISOString(), level, action: what, threshold, calmMinutes: calm, requestsPerMinute: rpm.slice(0, 5) };
  }
}

// The public message on Discord when the mode changes (English and Malay).
async function announce(env, on) {
  if (!env.DISCORD_WEBHOOK) return;
  const sites = "choutes.com, help.choutes.com, packages.choutes.com";
  const embed = on ? {
    title: "Extra protection is on / Perlindungan tambahan dihidupkan",
    description:
      `The Choutes Project websites (${sites}) are receiving unusual traffic, so extra protection is on. ` +
      "Visitors may see a short browser check before a page opens.\n" +
      "**Updates in Software are not affected**: they come straight from GitHub.\n\n" +
      `Laman web Choutes Project (${sites}) sedang menerima trafik luar biasa, jadi perlindungan tambahan dihidupkan. ` +
      "Pelawat mungkin melihat semakan pelayar seketika sebelum halaman dibuka.\n" +
      "**Kemas kini dalam Software tidak terjejas**: ia datang terus dari GitHub.",
    color: 0xF59E0B,
  } : {
    title: "Back to normal / Kembali normal",
    description:
      "Traffic to the Choutes Project websites is back to normal, and the extra protection is off.\n\n" +
      "Trafik ke laman web Choutes Project kembali normal, dan perlindungan tambahan dimatikan.",
    color: 0x22C55E,
  };
  embed.timestamp = new Date().toISOString();
  embed.footer = { text: "Choutes Project" };
  try {
    const r = await fetch(env.DISCORD_WEBHOOK, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ username: "Choutes Project Status", embeds: [embed], allowed_mentions: { parse: [] } }),
    });
    if (!r.ok) console.log("choutes-guard: Discord answered " + r.status);
  } catch (e) {
    console.log("choutes-guard: Discord could not be reached");
  }
}

let shown = null, shownAt = 0;

export default {
  async scheduled(event, env, ctx) {
    try {
      const result = await decide(env);
      if (result.action !== "none") {
        console.log(JSON.stringify(result));
        await announce(env, result.action.startsWith("turned on"));
      }
    } catch (e) {
      console.log("choutes-guard: " + String(e.message || e));
      throw e;     // marks the run as failed in Observability
    }
  },
  // The state now, without changing anything (asked at most every 30 seconds).
  async fetch(request, env) {
    if (!shown || Date.now() - shownAt > 30000) {
      try {
        shown = await decide(env, true);
      } catch (e) {
        shown = { time: new Date().toISOString(), error: String(e.message || e) };
      }
      shownAt = Date.now();
    }
    return new Response(JSON.stringify(shown, null, 2) + "\n", {
      headers: {
        "content-type": "application/json; charset=utf-8", "cache-control": "no-store",
        "x-robots-tag": "noindex", "referrer-policy": "no-referrer",
      },
    });
  },
};
