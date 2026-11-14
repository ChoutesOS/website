const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const FPS = 30;
const SCENES = [[0,4],[4,8],[8,12],[12,18],[18,20],[20,24],[24,26],[26,32]];
(async () => {
  const b = await chromium.launch();
  await Promise.all(SCENES.map(async ([a, z], i) => {
    const out = `parts/s${i}.mp4`;
    if (fs.existsSync(out)) return;
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto('file://' + process.cwd() + '/promo.html'); await p.evaluate(() => window.ready);
    const tmp = `parts/s${i}.tmp.mp4`;
    const ff = spawn('ffmpeg', ['-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-',
      '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',String(FPS), tmp], { stdio: ['pipe','inherit','inherit'] });
    const n = Math.round((z - a) * FPS);
    for (let f = 0; f < n; f++) {
      await p.evaluate(t => render(t), a + f / FPS);
      const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    const code = await new Promise(r => ff.on('close', r));
    if (code === 0) fs.renameSync(tmp, out); else throw new Error('ffmpeg failed ' + i);
    console.log('scene', i, 'done', n, 'frames');
    await p.close();
  }));
  await b.close();
})();
