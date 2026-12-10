const { chromium } = require('playwright');
const path = require('path');
const [inp, out, footer = '', mode = 'brief'] = process.argv.slice(2);
const m = mode === 'document' ? '20mm' : '22mm';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp)); await p.waitForTimeout(500);
  await p.pdf({ path: out, format: 'A4', printBackground: true, displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: '<div style="width:100%;font-family:Carlito,Calibri,sans-serif;font-size:8pt;color:#888;padding:0 ' + m + ';display:flex;justify-content:space-between"><span>' + footer + '</span><span class="pageNumber"></span></div>',
    margin: { top: '22mm', bottom: '20mm', left: '22mm', right: '22mm' } });
  await b.close();
})();
