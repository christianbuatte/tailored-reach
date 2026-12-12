const { chromium } = require('playwright'); const { spawn } = require('child_process');
const [,, html, out, dur='41', fps='30', still=''] = process.argv;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + html); await p.evaluate(() => Promise.all(window.BGP || []));
  if (still) { for (const t of still.split(',')) { await p.evaluate(x => render(x), +t); await p.screenshot({ path: `${out}_${t}.png` }); } await b.close(); return; }
  const ff = spawn('ffmpeg', ['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',out]);
  const n = Math.round(+dur * +fps);
  for (let i = 0; i < n; i++) { await p.evaluate(x => render(x), i / +fps); ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 90 })); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
})();
