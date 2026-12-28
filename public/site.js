// The three working parts of the landing page: the flag, the rollout and the price calculator.
const $ = (id) => document.getElementById(id);
const fill = (r) => r.style.setProperty('--p', `${((r.value - r.min) / (r.max - r.min)) * 100}%`);

// Flag
const demo = $('demo'), sw = $('switch');
function setFlag(on) {
  sw.setAttribute('aria-checked', on);
  demo.classList.toggle('is-on', on);
  $('state').textContent = on ? 'On' : 'Off';
  setTimeout(() => demo.querySelectorAll('.client b').forEach((b) => { b.textContent = on ? 'New checkout' : 'Old checkout'; }), 280);
}
sw.addEventListener('click', () => setFlag(sw.getAttribute('aria-checked') !== 'true'));

// Rollout: every dot has a fixed bucket, as users do, so a higher percentage only adds people.
const dots = $('dots'), pct = $('pct'), N = 200;
const order = [...Array(N).keys()];
for (let i = N - 1, s = 11; i > 0; i--) { s = (s * 16807) % 2147483647; const j = s % (i + 1); [order[i], order[j]] = [order[j], order[i]]; }
dots.append(...order.map(() => document.createElement('i')));
function setPct() {
  $('pctOut').textContent = pct.value; fill(pct);
  order.forEach((b, i) => dots.children[i].classList.toggle('on', b < (pct.value / 100) * N));
}
pct.addEventListener('input', setPct); setPct();

// Prices, checked 28 December 2026. Sources are linked under the calculator.
const LD = { freeConn: 5, freeMau: 1000, month: { conn: 12, mau: 10 }, year: { conn: 10, mau: 8.33 } };
const CF = { base: 5, req: [10, 0.30], cpu: [30, 0.02], rows: [50, 1.00], dobj: [1, 0.15], logIn: [50, 0.25], logKept: [10, 0.10] }; // [included, $ per extra] in millions; logs in GB
// The busy case: each server posts events every 5 seconds all month and touches 5 flag results each time;
// each user opens the app 10 times a month at 10 requests a visit; 5 ms of CPU and 2 KB of logs (kept 7 days) per request.
const BUSY = { postsPerConn: (30 * 86400) / 5, rowsPerPost: 5, visits: 10, reqPerVisit: 10, cpuMs: 5, logGbPerMillion: 2, doPerVisit: 3, rowsPerVisit: 5 };

const MAU = [1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000];
const usd = (n) => '$' + Math.round(n).toLocaleString('en-US');
const over = (used, [free, price]) => Math.max(0, used - free) * price;

function launchdarkly(conn, mau, term) {
  return Math.max(0, conn - LD.freeConn) * LD[term].conn + (Math.max(0, mau - LD.freeMau) / 1000) * LD[term].mau;
}
/** `conn` is the number of servers posting events all month; 0 gives the quiet case. */
function cloudflare(conn, mau) {
  const posts = conn * BUSY.postsPerConn, visits = mau * BUSY.visits, req = (posts + visits * BUSY.reqPerVisit) / 1e6, logs = req * BUSY.logGbPerMillion;
  return CF.base + over(req, CF.req) + over(req * BUSY.cpuMs, CF.cpu) + over((posts * BUSY.rowsPerPost + visits * BUSY.rowsPerVisit) / 1e6, CF.rows)
    + over((visits * BUSY.doPerVisit) / 1e6, CF.dobj) + over(logs, CF.logIn) + over((logs * 7) / 30, CF.logKept);
}
function price() {
  const conn = +$('conn').value, mau = MAU[+$('mau').value], term = document.querySelector('[name=term]:checked').value;
  const them = launchdarkly(conn, mau, term), low = Math.round(cloudflare(0, mau)), high = Math.round(cloudflare(conn, mau));
  $('connOut').textContent = conn; $('mauOut').textContent = mau.toLocaleString('en-US');
  $('mau').setAttribute('aria-valuetext', mau.toLocaleString('en-US'));
  fill($('conn')); fill($('mau'));
  $('themSum').textContent = usd(them);
  const c = Math.max(0, conn - LD.freeConn), m = Math.max(0, mau - LD.freeMau) / 1000;
  $('themHow').textContent = them ? `${c} × $${LD[term].conn} + ${m} × $${LD[term].mau.toFixed(term === 'year' ? 2 : 0)}, after the free 5 connections and 1K users` : 'This fits LaunchDarkly’s free Developer plan.';
  $('usSum').textContent = high > low ? `${usd(low)}–${high.toLocaleString('en-US')}` : usd(low);
  $('usHow').textContent = high > low ? 'Low: servers mostly idle. High: every server busy all month. $0 for LaunchLightly.'
    : low > CF.base ? 'Estimated usage on Workers Paid. $0 for LaunchLightly.' : 'The $5 Workers Paid minimum covers this. $0 for LaunchLightly.';
}
document.querySelectorAll('#calc input').forEach((i) => i.addEventListener('input', price)); price();
