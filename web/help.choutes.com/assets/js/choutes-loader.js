/* ChoutesOS loader: satu titisan hujan -> logo -> warna mengalir sampai website siap.
 *
 * Guna:  tag script dengan src="choutes-loader.js", sejurus selepas <body>
 * Pilihan pada tag script:
 *   data-theme="light"   latar putih (default: gelap)
 *   data-manual          jangan tutup sendiri; panggil ChoutesLoader.done() bila data siap
 */
(function () {
  "use strict";
  var me = document.currentScript;
  var light = !!me && me.getAttribute("data-theme") === "light";
  var manual = !!me && me.hasAttribute("data-manual");
  var reduced = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  var FALL0 = 0.12, IMPACT = 1.0, END = 2.68;   // masa intro (saat), sama seperti tema Plymouth
  var FLOW = 3.0, FADE = 0.9;                   // kitaran warna dan tempoh pudar (macam shutdown)
  var MAX_WAIT = 15;                            // jaring keselamatan: jangan biarkan website terkunci

  var BODY = "M990 60 H550 C280 60 60 270 60 540 C60 790 260 990 510 990 C780 990 990 780 990 500 Z";
  var ARC = "M742 319 A300 300 0 1 0 742 705";
  var DOTS = "<circle cx='742.15' cy='704.84' r='6.5'/><circle cx='705.18' cy='741.81' r='6.5'/><circle cx='662.34' cy='771.81' r='6.5'/><circle cx='614.95' cy='793.91' r='6.5'/><circle cx='564.43' cy='807.44' r='6.5'/><circle cx='512.34' cy='812.00' r='6.5'/><circle cx='460.25' cy='807.44' r='6.5'/><circle cx='409.73' cy='793.91' r='6.5'/><circle cx='362.34' cy='771.81' r='6.5'/><circle cx='319.50' cy='741.81' r='6.5'/><circle cx='282.53' cy='704.84' r='6.5'/><circle cx='252.53' cy='662.00' r='6.5'/><circle cx='230.43' cy='614.61' r='6.5'/><circle cx='216.90' cy='564.09' r='6.5'/><circle cx='212.34' cy='512.00' r='6.5'/><circle cx='216.90' cy='459.91' r='6.5'/><circle cx='230.43' cy='409.39' r='6.5'/><circle cx='252.53' cy='362.00' r='6.5'/><circle cx='282.53' cy='319.16' r='6.5'/><circle cx='319.50' cy='282.19' r='6.5'/><circle cx='362.34' cy='252.19' r='6.5'/><circle cx='409.73' cy='230.09' r='6.5'/><circle cx='460.25' cy='216.56' r='6.5'/><circle cx='512.34' cy='212.00' r='6.5'/><circle cx='564.43' cy='216.56' r='6.5'/><circle cx='614.95' cy='230.09' r='6.5'/><circle cx='662.34' cy='252.19' r='6.5'/><circle cx='705.18' cy='282.19' r='6.5'/><circle cx='742.15' cy='319.16' r='6.5'/>";

  var root = document.createElement("div");
  root.id = "choutes-loader";
  root.setAttribute("role", "status");
  root.setAttribute("aria-label", "Memuatkan");
  root.style.cssText = "position:fixed;inset:0;z-index:2147483647;overflow:hidden;background:" + (light ? "#fff" : "#000");
  root.innerHTML =
    '<canvas style="position:absolute;inset:0;width:100%;height:100%"></canvas>' +
    '<svg viewBox="60 60 930 930" aria-hidden="true" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);overflow:visible">' +
    '<defs>' +
    '<linearGradient id="cl-ct" gradientUnits="userSpaceOnUse" spreadMethod="reflect" x1="943.5" y1="106.5" x2="153" y2="943.5">' +
    '<stop offset="0" stop-color="#4A2AD8"/><stop offset=".5" stop-color="#6A2DEB"/><stop offset="1" stop-color="#B05AEA"/></linearGradient>' +
    '<radialGradient id="cl-cs" cx=".2" cy=".85" r=".75"><stop offset="0" stop-color="#E070FF" stop-opacity=".35"/><stop offset="1" stop-color="#E070FF" stop-opacity="0"/></radialGradient>' +
    '<linearGradient id="cl-gl" gradientUnits="userSpaceOnUse" x1="260" y1="800" x2="760" y2="230"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/></linearGradient>' +
    '<linearGradient id="cl-sh"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' +
    '<clipPath id="cl-clip"><path d="' + BODY + '"/></clipPath></defs>' +
    '<g data-k="body"><path d="' + BODY + '" fill="url(#cl-ct)"/><path d="' + BODY + '" fill="url(#cl-cs)"/>' +
    '<path d="' + BODY + '" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="5"/></g>' +
    '<path data-k="ringW" d="' + ARC + '" pathLength="1000" fill="none" stroke="#fff" stroke-width="150" stroke-linecap="round"/>' +
    '<path data-k="ringG" d="' + ARC + '" pathLength="1000" fill="none" stroke="url(#cl-gl)" stroke-width="150" stroke-linecap="round"/>' +
    '<g data-k="dots" fill="#4A18C8">' + DOTS + '</g>' +
    '<g data-k="d1"><circle r="30" fill="#CDB0FF"/><circle r="11" fill="#5B18E5" fill-opacity=".9"/></g>' +
    '<g data-k="d2"><circle r="30" fill="#CDB0FF"/><circle r="11" fill="#5B18E5" fill-opacity=".9"/></g>' +
    '<path data-k="chev" d="M388 426 L482 512 L388 598" fill="none" stroke="#fff" stroke-width="54" stroke-linecap="round" stroke-linejoin="round"/>' +
    '<path data-k="under" d="M538 598 H648" fill="none" stroke="#CDB0FF" stroke-width="54" stroke-linecap="round"/>' +
    '<g clip-path="url(#cl-clip)"><rect data-k="shine" x="-110" y="-500" width="220" height="2000" fill="url(#cl-sh)" opacity="0"/></g>' +
    '</svg>';

  var oldOverflow = document.documentElement.style.overflow;
  document.documentElement.style.overflow = "hidden";
  (document.body || document.documentElement).appendChild(root);

  var canvas = root.querySelector("canvas"), svg = root.querySelector("svg");
  var grad = root.querySelector("#cl-ct");
  var el = {};
  root.querySelectorAll("[data-k]").forEach(function (n) { el[n.getAttribute("data-k")] = n; });

  /* ---------------- air (WebGL) ---------------- */
  var VS = "attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}";
  var FS = [
    "precision highp float;",
    "uniform vec2 res;uniform float S,t,light;uniform vec2 pos;uniform float tail;",
    "const vec2 F=vec2(-0.50,0.866);",
    "const float LY=14.,HR=13.,IM=1.0;",
    "float seg(float x,float a,float b){return clamp((x-a)/(b-a),0.,1.);}",
    "float sm(float u){return u*u*(3.-2.*u);}",
    // titisan: kepala bulat di c, ekor sepanjang L ke arah datang
    "float drop(vec2 p,vec2 c,float L){",
    "  vec2 q=p-c; if(L<0.5) return length(q)-HR;",
    "  vec2 d=-F; q=vec2(abs(q.x*d.y-q.y*d.x),dot(q,d));",
    "  float b=(HR-0.3)/max(L,HR); float a=sqrt(1.-b*b); float k=dot(q,vec2(-b,a));",
    "  if(k<0.) return length(q)-HR;",
    "  if(k>a*L) return length(q-vec2(0.,L))-0.3;",
    "  return dot(q,vec2(a,b))-HR;}",
    // badan logo (petak berbucu: kanan atas tajam)
    "float body(vec2 p){",
    "  float r=p.x>0.?(p.y>0.?62.:0.):(p.y>0.?60.:62.);",
    "  vec2 q=abs(p)-62.+r; return min(max(q.x,q.y),0.)+length(max(q,0.))-r;}",
    "float field(vec2 p){",
    "  if(t<IM) return drop(p,pos,tail);",
    "  float a=t-IM, hit=sm(seg(t,IM,IM+0.20));",
    "  float head=drop(p,vec2(0.,LY),46.*(1.-hit));",
    "  float damp=exp(-3.6*a), sq=0.62*damp*sin(12.5*a);",
    "  float r=HR+31.*sm(seg(t,IM+0.08,1.85)), bot=LY+HR+33.*sm(seg(t,IM+0.2,1.8));",
    "  float cy=bot-r*(1.-0.55*sq)-(bot-LY-r)*(1.-hit);",
    "  float an=atan(p.y-cy,p.x+0.0001);",
    "  float wob=1.1*damp*seg(a,0.05,0.3)*sin(3.*an-9.*a);",
    "  float bl=length(vec2(p.x/(1.+sq),(p.y-cy)/(1.-0.55*sq)))-r-wob;",
    "  float d=mix(head,bl,hit), m=sm(seg(t,1.52,2.20));",
    "  if(m>0.) d=mix(d,body(p),m)+0.5*(1.-m)*sin(3.14159*m)*sin(0.11*(p.x-p.y)-11.*t);",
    "  return d;}",
    "vec4 over(vec3 c,float a,vec4 under){return vec4(c*a,a)+under*(1.-a);}",
    "void main(){",
    "  vec2 p=vec2(gl_FragCoord.x-res.x*.5,res.y*.5-gl_FragCoord.y)/S;",
    "  vec4 o=vec4(0.);",
    // dua riak halus
    "  if(t>IM){",
    "    vec3 rc=light>0.5?vec3(96,52,214)/255.:vec3(184,150,255)/255.;",
    "    for(int i=0;i<2;i++){",
    "      float b=t-IM-(i==0?0.02:0.24); if(b<=0.) continue;",
    "      float k=seg(b,0.,1.35), rx=14.+160.*(1.-pow(1.-k,3.)), ry=rx*0.17;",
    "      vec2 e=vec2(p.x/rx,(p.y-68.)/ry); float le=max(length(e),0.0001);",
    "      float dist=abs(le-1.)/(length(vec2(e.x/rx,e.y/ry))/le*S);",
    "      float line=clamp(0.75*max(1.,S*0.9)+0.5-dist,0.,1.);",
    "      float al=line*(i==0?0.9:0.5)*pow(1.-k,1.5)*(0.6+0.4*clamp(e.y,-1.,1.));",
    "      o=over(rc,al,o);}",
    "  }",
    "  vec2 c=t<IM?pos:vec2(0.);",
    "  if(length(p-c)<130.){",
    "    float d=field(p);",
    "    if(d<30.){",
    "      vec2 g=vec2(field(p+vec2(.6,0.))-d,field(p+vec2(0.,.6))-d); g/=length(g)+1e-5;",
    "      vec2 lp=t<IM?p-pos+vec2(0.,LY):p;",
    "      float u=clamp((-(lp.x-62.)*105.4+(lp.y+55.8)*111.6)/(105.4*105.4+111.6*111.6),0.,1.);",
    "      vec3 col=u<.5?mix(vec3(74,42,216),vec3(106,45,235),u*2.):mix(vec3(106,45,235),vec3(176,90,234),u*2.-1.);",
    "      col/=255.;",
    "      float wet=1.-sm(seg(t,2.05,2.55));",
    "      float big=t<IM?13.:mix(13.,17.,sm(seg(t,IM,1.8)));",
    "      float dp=clamp(-d/big,0.,1.);",
    "      float face=clamp(dot(g,vec2(-.55,-.83)),0.,1.), back=clamp(dot(g,vec2(.55,.83)),0.,1.);",
    "      col=mix(col,vec3(205,176,255)/255.,.6*pow(1.-dp,2.4)*wet);",
    "      col=mix(col,vec3(1.),clamp(pow(face,5.)*exp(-pow((dp-.24)/.12,2.)),0.,1.)*wet);",
    "      col=mix(col,vec3(238,170,255)/255.,clamp(pow(back,3.)*exp(-pow((dp-.3)/.2,2.))*.85,0.,1.)*wet);",
    "      float cov=clamp(.5-d*S,0.,1.);",
    "      float glow=exp(-max(d,0.)/8.)*(1.-cov)*(light>.5?.18:.32)*wet*clamp((30.-d)/12.,0.,1.);",
    "      o=over(vec3(130,80,240)/255.,glow,o);",
    "      o=over(col,cov*(1.-wet*.12*dp),o);",
    "    }",
    "  }",
    "  gl_FragColor=o;}"
  ].join("\n");

  var gl = null, U = {};
  if (!reduced) {
    try {
      gl = canvas.getContext("webgl", { premultipliedAlpha: true, antialias: false });
      if (gl) {
        var prog = gl.createProgram();
        [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]].forEach(function (s) {
          var sh = gl.createShader(s[0]); gl.shaderSource(sh, s[1]); gl.compileShader(sh);
          if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh));
          gl.attachShader(prog, sh);
        });
        gl.linkProgram(prog);
        if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error("link");
        gl.useProgram(prog);
        gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
        gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
        var loc = gl.getAttribLocation(prog, "p");
        gl.enableVertexAttribArray(loc);
        gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
        ["res", "S", "t", "light", "pos", "tail"].forEach(function (n) { U[n] = gl.getUniformLocation(prog, n); });
      }
    } catch (e) { console.warn("choutes-loader:", e); gl = null; }
  }

  /* ---------------- ukuran ---------------- */
  var S = 1, dpr = 1, W = 0, H = 0;
  function resize() {
    W = root.clientWidth; H = root.clientHeight;
    var logo = Math.max(96, Math.min(180, Math.min(W, H) * 0.19));
    S = logo / 124;
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    svg.setAttribute("width", logo); svg.setAttribute("height", logo);
    if (gl) gl.viewport(0, 0, canvas.width, canvas.height);
  }
  window.addEventListener("resize", resize);
  resize();

  /* ---------------- animasi ---------------- */
  function seg(t, a, b) { return Math.max(0, Math.min(1, (t - a) / (b - a))); }
  function sm(u) { return u * u * (3 - 2 * u); }
  function inout(u) { return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; }
  function back(u, c) { return u <= 0 ? 0 : 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); }
  function op(n, v) { el[n].style.opacity = v; }
  function pop(n, x, y, s, atOrigin) {
    el[n].style.opacity = s > 0.01 ? 1 : 0;
    el[n].setAttribute("transform", "translate(" + x + " " + y + ") scale(" + s + ")" +
      (atOrigin ? "" : " translate(" + -x + " " + -y + ")"));
  }

  var skip = !gl;                        // tiada WebGL / gerak dikurangkan: terus tunjuk logo
  var t0 = null, wanted = false, fadeAt = null, finished = false;

  function frame(now) {
    if (finished) return;
    if (t0 === null) t0 = now - (skip ? END * 1000 : 0);
    var t = (now - t0) / 1000;

    if (gl) {
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      if (t >= FALL0 && t < END) {
        var u = seg(t, FALL0, IMPACT);
        var far = H / 2 / S + 80, left = far * (1 - (0.3 * u + 0.7 * u * u));
        gl.uniform2f(U.res, canvas.width, canvas.height);
        gl.uniform1f(U.S, S * dpr);
        gl.uniform1f(U.t, t);
        gl.uniform1f(U.light, light ? 1 : 0);
        gl.uniform2f(U.pos, left * 0.5774, 14 - left);
        gl.uniform1f(U.tail, 46 * (0.3 + 0.7 * u));
        gl.drawArrays(gl.TRIANGLES, 0, 3);
      }
    }

    op("body", sm(seg(t, 2.08, 2.52)));
    var ring = inout(seg(t, 1.82, 2.45)), grey = seg(t, 2.28, 2.62);
    ["ringW", "ringG"].forEach(function (n) {
      el[n].style.strokeDasharray = 1000 * ring + " 3000";
    });
    op("ringW", ring > 0.001 ? 1 - grey : 0);
    op("ringG", ring > 0.001 ? grey : 0);
    op("dots", 0.42 * seg(t, 2.40, 2.64));
    pop("chev", 435, 512, back(seg(t, 2.12, 2.44), 2));
    pop("under", 593, 598, back(seg(t, 2.24, 2.56), 2));
    pop("d1", 742, 319, back(seg(t, 2.34, 2.60), 2.4), true);
    pop("d2", 742, 705, back(seg(t, 2.42, END), 2.4), true);

    var p = seg(t, 2.16, 2.64);
    op("shine", p > 0 && p < 1 ? Math.sin(Math.PI * p) : 0);
    el.shine.setAttribute("transform", "rotate(45 525 525) translate(" + (525 - 790 + 1580 * inout(p)) + " 0)");

    // warna mengalir di dalam badan logo; fasa 0 = logo rasmi
    var ph = reduced ? 0 : (Math.max(0, t - END) / FLOW) % 1, shift = 2 * ph;
    var vx = 153 - 943.5, vy = 943.5 - 106.5;
    var x1 = 943.5 - vx * shift, y1 = 106.5 - vy * shift;
    grad.setAttribute("x1", x1); grad.setAttribute("y1", y1);
    grad.setAttribute("x2", x1 + vx); grad.setAttribute("y2", y1 + vy);

    // tutup: hanya selepas intro habis, supaya animasi tidak dipotong
    if (wanted && fadeAt === null && t >= END + 0.4) fadeAt = t;
    if (fadeAt !== null) {
      var f = seg(t, fadeAt, fadeAt + FADE);
      svg.style.opacity = 1 - sm(seg(f, 0, 0.75));
      root.style.opacity = 1 - sm(seg(f, 0.45, 1));
      if (f >= 1) { remove(); return; }
    }
    requestAnimationFrame(frame);
  }

  function remove() {
    finished = true;
    window.removeEventListener("resize", resize);
    root.remove();
    document.documentElement.style.overflow = oldOverflow;
    document.dispatchEvent(new CustomEvent("choutes-loader:done"));
  }

  function done() { wanted = true; }

  window.ChoutesLoader = { done: done };
  if (!manual) {
    if (document.readyState === "complete") done();
    else window.addEventListener("load", done);
  }
  setTimeout(done, MAX_WAIT * 1000);
  requestAnimationFrame(frame);
})();
