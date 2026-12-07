// Збирає test1..5.html як самодостатні файли (CSS, JS, дані й рисунки всередині).
// Джерела: quiz.css, quiz.js, tests.js, figs.js, img/*.jpg. Запуск: node tools/build.js
const fs = require('fs'), path = require('path'), vm = require('vm');
const D = path.join(__dirname, '..');
const rd = f => fs.readFileSync(path.join(D, f), 'utf8');
const ctx = { window: {} };
vm.runInNewContext((fs.existsSync(path.join(D, 'figs.js')) ? rd('figs.js') : '') + '\n' + rd('tests.js'), ctx);
const { FIGS = {}, TESTS } = ctx.window;
const SUBJ = 'English 8';
const css = rd('quiz.css'), quiz = rd('quiz.js');
const safe = o => JSON.stringify(o).replace(/<\//g, '<\\/');

for (const id of Object.keys(TESTS)) {
  const T = TESTS[id], figs = {};
  // Одиночний вибір: правильну відповідь ставимо по черзі на А, Б, В, Г (обмін місцями), щоб позиція не підказувала.
  let k = Object.keys(TESTS).indexOf(id);
  T.questions.filter(q => q.type === 'single').forEach(q => {
    const tgt = (k++) % q.options.length, o = q.options;
    [o[q.answer], o[tgt]] = [o[tgt], o[q.answer]]; q.answer = tgt;
  });
  T.questions.filter(q => q.fig).forEach(q => {
    const f = FIGS[q.fig];
    const b64 = fs.readFileSync(path.join(D, f.img)).toString('base64');
    figs[q.fig] = { ...f, img: 'data:image/jpeg;base64,' + b64 };
  });
  const html = `<!doctype html><html lang="uk"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>${SUBJ} · ${T.title}</title>
<style>${css}</style></head>
<body><div class="wrap"><div id="app"></div></div>
<script>window.FIGS=${safe(figs)};window.TEST=${safe(T)};</script>
<script>${quiz}</script>
</body></html>`;
  const out = id.replace('t', 'test') + '.html';
  fs.writeFileSync(path.join(D, out), html);
  console.log(out, (html.length / 1024).toFixed(0) + ' KB');
}

// index.html — теж без зовнішнього CSS
const idx = rd('tools/index.src.html').replace('<link rel="stylesheet" href="quiz.css">', `<style>${css}</style>`);
fs.writeFileSync(path.join(D, 'index.html'), idx);
console.log('index.html');
