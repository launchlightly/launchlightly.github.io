#!/usr/bin/env python3
"""Writes public/index.html and public/migrate.html with a shared header and footer."""
import pathlib

APP = 'https://github.com/launchlightly/launchlightly'
DEPLOY = f'https://deploy.workers.cloudflare.com/?url={APP}'

DEPLOY_BUTTON = f'<a class="cf" href="{DEPLOY}"><img src="https://deploy.workers.cloudflare.com/button" alt="Deploy to Cloudflare" width="184" height="39"></a>'

def page(title, description, body, script=''):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://launchlightly.github.io/images/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg">
<link rel="preload" href="fonts/geist-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="./"><img src="favicon.svg" alt="">LaunchLightly</a>
  <nav><a href="./#pricing">Pricing</a><a href="migrate.html">Migrate</a><a class="opt" href="{APP}/blob/main/docs/COMPATIBILITY.md">Compatibility</a><a href="{APP}">GitHub</a></nav>
</div></header>
{body}
<footer><div class="wrap"><p>MIT licensed. LaunchLightly is an independent project, not affiliated with or endorsed by LaunchDarkly or Cloudflare. Their names are used only to say what it works with and what it costs.</p><p><a href="https://ko-fi.com/codewrath">Buy me a coffee</a> <a href="https://github.com/sponsors/HarshalKudale">Sponsor</a></p></div></footer>
{script}</body>
</html>
"""

TICK = '<svg width="30" height="30" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#ff5a12"/><path d="M7 12.4l3.3 3.3L17 9" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WIRES = ['M0 170 C55 170 45 51 100 51', 'M0 170 L100 170', 'M0 170 C55 170 45 289 100 289']

ALSO = [
    ('Targeting', 'Individual targets, rules, segments, prerequisites and multi-context.'),
    ('Experiments', 'Compare variations on your own metrics, with holdouts.'),
    ('Release pipelines', 'Move a flag through environments, or schedule the change.'),
    ('Approvals and audit', 'Ask for a review before a change, and see who changed what.'),
    ('Teams and sign-in', 'Custom roles, teams and OIDC single sign-on.'),
    ('REST API', "Follows LaunchDarkly's for the features above, plus webhooks and triggers."),
]

index = f"""<main>
<section class="hero"><div class="wrap">
  <h1>Feature flags in your own Cloudflare<span class="o">.</span></h1>
  <p class="lede">LaunchLightly is open source and works with LaunchDarkly's open-source SDKs. Change the keys and URLs, keep your code.</p>
  <div class="actions">{DEPLOY_BUTTON}<a class="button" href="{APP}">View on GitHub</a></div>
  <div class="demo" id="demo">
    <div class="flag"><span class="mono" id="flagName">new-checkout</span>
      <div class="flag-row"><button class="switch" id="switch" role="switch" aria-checked="false" aria-labelledby="flagName"></button><output id="state">Off</output></div></div>
    <div class="wires" aria-hidden="true">{''.join(f'<svg{c} viewBox="0 0 100 340" preserveAspectRatio="none">' + ''.join(f'<path d="{d}"/>' for d in WIRES) + '</svg>' for c in ('', ' class="live"'))}</div>
    <div class="clients">{''.join(f'<div class="client"><small>{n}</small><b>Old checkout</b>{TICK}</div>' for n in ('Browser', 'Server', 'Mobile'))}</div>
  </div>
</div></section>

<section class="dark"><div class="wrap">
  <h2>Flip it and every connected app knows<span class="o">.</span></h2>
  <p class="lede">Changes in the dashboard are pushed to connected SDKs over their streams. Everything runs on Workers, D1, KV and Durable Objects in your account.</p>
  <img class="shot" src="images/dashboard-flags.png" alt="The flags list in the LaunchLightly dashboard" width="1920" height="1200">
</div></section>

<section><div class="wrap">
  <div class="split">
    <div><h2>Roll out to a few people first<span class="o">.</span></h2>
      <p>Each user keeps the same bucket, so raising the percentage only adds people. Buckets survive an import from LaunchDarkly.</p></div>
    <div><div class="big"><span id="pctOut">25</span><span class="o">%</span></div>
      <div class="dots" id="dots" aria-hidden="true"></div>
      <input type="range" id="pct" min="0" max="100" value="25" aria-label="Rollout percentage"></div>
  </div>
  <div class="split">
    <div><h2>Metric gets worse? It rolls itself back<span class="o">.</span></h2>
      <p>A guarded rollout watches the metrics you choose and restores the previous variation when one regresses.</p></div>
    <svg class="graph" viewBox="0 0 560 250" role="img" aria-label="An error metric rises past its threshold, the rollout is rolled back, and the metric returns to normal">
      <path d="M0 232H560" stroke="var(--line)" stroke-width="2"/><path d="M0 118H560" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="3 7"/>
      <text x="0" y="104">Threshold</text><text x="318" y="34">Rolled back</text>
      <path d="M0 192C40 180 60 204 100 194S160 184 190 190 226 176 236 160M362 118C376 156 384 190 420 194S480 184 510 192 545 190 560 188" fill="none" stroke="var(--fg)" stroke-width="4" stroke-linecap="round"/>
      <path d="M236 160C256 124 266 50 300 48S346 66 362 118" fill="none" stroke="var(--orange)" stroke-width="5" stroke-linecap="round"/><circle cx="300" cy="48" r="8" fill="var(--orange)"/>
    </svg>
  </div>
  <div class="split">
    <div><h2>Keep your SDKs<span class="o">.</span></h2>
      <p>New keys and URLs, not a rewrite. The importer copies your flags, segments and targeting. <a href="migrate.html">Read the migration guide</a>.</p></div>
<pre>const client = init(process.env.SDK_KEY, {{
  <span class="k">baseUri</span>:   'https://flags.example.com',
  <span class="k">streamUri</span>: 'https://flags.example.com',
  <span class="k">eventsUri</span>: 'https://flags.example.com',
}});</pre>
  </div>
  <div class="also">{''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in ALSO)}</div>
</div></section>

<section class="dark" id="pricing"><div class="wrap">
  <h2>What would you pay<span class="o">?</span></h2>
  <p class="lede">LaunchLightly is free. You pay Cloudflare for what it uses.</p>
  <div class="calc" id="calc">
    <div>
      <div class="field"><label for="conn"><span>Service connections</span><output id="connOut" for="conn">20</output></label>
        <input type="range" id="conn" min="1" max="200" value="20">
        <p>Each server, replica, worker or staging instance running a server-side SDK.</p></div>
      <div class="field"><label for="mau"><span>Browser and mobile users a month</span><output id="mauOut" for="mau">10,000</output></label>
        <input type="range" id="mau" min="0" max="9" value="3">
        <p>LaunchDarkly calls these client-side MAU.</p></div>
      <div class="seg" role="radiogroup" aria-label="LaunchDarkly billing"><label><input type="radio" name="term" value="month" checked><span>Billed monthly</span></label><label><input type="radio" name="term" value="year"><span>Billed yearly</span></label></div>
    </div>
    <div class="bill" aria-live="polite">
      <div class="them"><div class="who"><span>LaunchDarkly Foundation</span><span>per month</span></div><div class="sum" id="themSum">$270</div><div class="how" id="themHow"></div></div>
      <div><div class="who"><span>LaunchLightly on your Cloudflare account</span><span>per month</span></div><div class="sum" id="usSum">$5</div><div class="how" id="usHow"></div></div>
    </div>
  </div>
  <details><summary>How this is worked out</summary><ul>
    <li><a href="https://launchdarkly.com/pricing/">LaunchDarkly list prices</a> for service connections and client-side MAU on Foundation, checked 28 December 2026. Session replay, observability and AI runs are left out, and LaunchLightly does not have them. Enterprise prices are negotiated.</li>
    <li><a href="https://developers.cloudflare.com/workers/platform/pricing/">Cloudflare prices</a> for Workers Paid, D1, Durable Objects and <a href="https://developers.cloudflare.com/observability/pricing/">Workers Logs</a>, checked the same day. The $5 minimum is per account, so if you already pay it, only extra usage is added.</li>
    <li>The Cloudflare range is an estimate, not a measurement. Users visit 10 times a month at 10 requests a visit, with 5 ms of CPU and 2 KB of logs per request. For the high figure, every server also posts events every 5 seconds all month and touches 5 flag results each time.</li>
    <li>LaunchLightly also runs on the free Workers plan for trying it out. It has not been load tested, so start small.</li>
  </ul></details>
</div></section>

<section><div class="wrap">
  <h2>3,639 of 3,639 results matched<span class="o">.</span></h2>
  <p class="lede">We recorded a Node.js app and a browser app on LaunchDarkly, imported the project, and ran the same apps against LaunchLightly.</p>
  <p class="lede">The test used 14 flags. It did not cover mobile SDKs, secure mode, big segments or experiments. <a href="{APP}/blob/main/docs/COMPATIBILITY.md">See what is supported</a>.</p>
</div></section>

<section class="dark" id="deploy"><div class="wrap">
  <h2>Deploy your own<span class="o">.</span></h2>
  <ol class="steps">
    <li><h3>Click the button</h3><p>Cloudflare copies the repository to your GitHub or GitLab and creates the database, KV namespace and Durable Objects.</p></li>
    <li><h3>Set two secrets</h3><p>A long random <code>SESSION_SECRET</code>, and an <code>ADMIN_BOOTSTRAP_TOKEN</code> you type once.</p></li>
    <li><h3>Create your account</h3><p>Open the Worker's URL, then start a project or import one from LaunchDarkly.</p></li>
  </ol>
  <div class="actions">{DEPLOY_BUTTON}<a class="button" href="migrate.html">Migrate from LaunchDarkly</a></div>
</div></section>
</main>"""

migrate = f'''<main class="wrap doc">
<h1>Migrate from LaunchDarkly</h1>
<p>Your apps keep LaunchDarkly's SDKs. Their keys and service URLs change.</p>

<h2>1. Check that you can move</h2>
<p>Read <a href="{APP}/blob/main/docs/COMPATIBILITY.md">Compatibility</a>. Be careful if an app uses an untested SDK (iOS, Flutter, C++, Rust and others), reads flags from Redis or DynamoDB, or uses the Vercel, Fastly or Akamai edge SDKs. Each app must let you set the SDK's service URLs.</p>

<h2>2. Deploy</h2>
{DEPLOY_BUTTON}
<p>Set the two secrets it asks for, and create your owner account.</p>

<h2>3. Get two things from LaunchDarkly</h2>
<ul>
<li>An API access token with the Reader role.</li>
<li>The SDK key of each environment whose segments have percentage rules. LaunchDarkly's REST API does not return segment salts, so without it different contexts would match those rules.</li>
</ul>

<h2>4. Import</h2>
<p>In the dashboard, open the project menu and choose <b>Import from LaunchDarkly</b>. Copy the new SDK keys when it finishes, and read any warnings.</p>
<table>
<tr><th>Imported</th><th>Not imported</th></tr>
<tr><td>Environments</td><td>Environment settings such as secure mode and approvals</td></tr>
<tr><td>Flags, targeting and rollout salts</td><td>Members, teams, roles, webhooks, triggers, scheduled changes</td></tr>
<tr><td>Segments and migration settings</td><td>Metrics, experiments, release pipelines, history, big segment members</td></tr>
</table>

<h2>5. Point your apps at it</h2>
<p>Use the new keys from the <b>Environments</b> page and your Worker's URL.</p>
<pre>// Node.js, React Native
init(sdkKey, {{ baseUri: URL, streamUri: URL, eventsUri: URL }});

// Browser: launchdarkly-js-client-sdk (and the React SDK)
LDClient.initialize(clientSideId, context, {{ baseUrl: URL, streamUrl: URL, eventsUrl: URL }});

// Browser: @launchdarkly/js-client-sdk
createClient(clientSideId, context, {{ baseUri: URL, streamUri: URL, eventsUri: URL }});

// Go
ld.Config{{ServiceEndpoints: ldcomponents.RelayProxyEndpoints(URL)}}

# Python
Config(sdk_key, base_uri=URL, stream_uri=URL, events_uri=URL)

// Java, Android
.serviceEndpoints(Components.serviceEndpoints().relayProxy(URI.create(URL)))

// .NET
.ServiceEndpoints(Components.ServiceEndpoints().RelayProxy(new Uri(URL)))

# Ruby
LaunchDarkly::Config.new(base_uri: URL, stream_uri: URL, events_uri: URL)

// PHP
new LDClient($sdkKey, ['base_uri' =&gt; $url, 'events_uri' =&gt; $url]);</pre>
<p>In secure mode, the server computing <code>secureModeHash()</code> must use the new SDK key.</p>

<h2>6. Verify, then switch</h2>
<ol>
<li>Switch a test or staging environment first.</li>
<li>Compare the same contexts in both systems, including a percentage rollout.</li>
<li>Change a flag in LaunchLightly and check that a running app sees it.</li>
</ol>

<h2>7. Roll back</h2>
<p>Put the old keys and URLs back. Changes made in LaunchLightly are not copied to LaunchDarkly.</p>
</main>'''

out = pathlib.Path(__file__).parent / 'public'
(out / 'index.html').write_text(page('LaunchLightly: open source feature flags on Cloudflare', "Self-hosted feature flags that work with LaunchDarkly's open-source SDKs.", index, '<script src="site.js" defer></script>\n'))
(out / 'migrate.html').write_text(page('Migrate from LaunchDarkly to LaunchLightly', 'Move your flags and apps in seven steps.', migrate))
