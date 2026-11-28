// packages.choutes.com moved to repo.choutes.com, the Choutes Project mirror: every address is sent
// there (the files of the repository at /choutes/x86_64/ to /x86_64/).
export default {
  async fetch(request) {
    const url = new URL(request.url);
    let path = url.pathname;
    const m = path.match(/^\/(choutes|choutesos)\/x86_64\/(.+)$/);
    if (m) return Response.redirect(`https://repo.choutes.com/x86_64/${m[2]}`, 301);
    if (/^\/(choutes|choutesos)(\/|$)/.test(path)) path = "/x86_64/";
    if (path === "/index.html") path = "/";
    return Response.redirect("https://repo.choutes.com" + path + url.search, 301);
  },
};
