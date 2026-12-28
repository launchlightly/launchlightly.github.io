#!/usr/bin/env python3
"""Writes public/index.html and public/migrate.html with a shared header and footer."""
import pathlib

APP = 'https://github.com/launchlightly/launchlightly'
DEPLOY = f'https://deploy.workers.cloudflare.com/?url={APP}'

def page(title, description, body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://launchlightly.github.io/images/dashboard-flags.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="wrap">
  <a class="brand" href="./"><img src="favicon.svg" alt="">LaunchLightly</a>
  <nav><a href="migrate.html">Migrate</a><a href="{APP}/blob/main/docs/COMPATIBILITY.md">Compatibility</a><a href="{APP}">GitHub</a></nav>
</header>
{body}
<footer class="wrap">
  MIT licensed. LaunchLightly is an independent project, not affiliated with or endorsed by LaunchDarkly.
  The name LaunchDarkly is used only to say which SDKs and APIs it works with.
</footer>
</body>
</html>
'''

CARDS = [
    ('Your account, your data', 'Runs on Workers, D1, KV and Durable Objects in your own Cloudflare account. There is no hosted service.'),
    ('Keep your SDKs', "Apps keep LaunchDarkly's open-source SDKs. You change their keys and service URLs."),
    ('Live updates', 'A change in the dashboard is pushed to connected SDKs over their streams.'),
    ('Targeting', 'Individual targets, rules, percentage rollouts, segments, prerequisites and multi-context.'),
    ('Release tools', 'Experiments, progressive and guarded rollouts, holdouts, release pipelines and scheduled changes.'),
    ('Team tools', 'Custom roles, teams, approvals, audit log, OIDC single sign-on, webhooks and triggers.'),
]

index = f'''<main>
<div class="wrap hero">
  <h1>Feature flags in your own<br>Cloudflare account</h1>
  <p>Open source, and works with LaunchDarkly's open-source SDKs. Change the keys and URLs, keep your code.</p>
  <div class="actions">
    <a class="button primary" href="{DEPLOY}">Deploy to Cloudflare</a>
    <a class="button" href="migrate.html">Migrate from LaunchDarkly</a>
    <a class="button" href="{APP}">View on GitHub</a>
  </div>
</div>
<div class="wrap"><img class="shot" src="images/dashboard-flags.png" alt="The flags list in the LaunchLightly dashboard" width="1920" height="1200"></div>
<section class="wrap"><div class="grid">
{''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in CARDS)}
</div></section>
<section class="wrap">
  <h2>New keys and URLs, not a rewrite</h2>
<pre>const client = init(process.env.SDK_KEY, {{
  baseUri:   'https://flags.example.com',
  streamUri: 'https://flags.example.com',
  eventsUri: 'https://flags.example.com',
}});</pre>
</section>
<section class="wrap">
  <h2>What we tested</h2>
  <p>We recorded a Node.js server app and a browser app on LaunchDarkly, imported the project, and ran the same apps against LaunchLightly on Cloudflare. All 3,639 results matched, including percentage rollouts and a live change.</p>
  <p>That test used 14 flags. It did not cover mobile SDKs, secure mode, big segments or experiments, and the project has not been load tested. Use Workers Paid for production. <a href="{APP}/blob/main/docs/COMPATIBILITY.md">See what is supported</a>.</p>
</section>
<section class="wrap"><img class="shot" src="images/dashboard-targeting.png" alt="Targeting rules for one flag" width="1920" height="1200" loading="lazy"></section>
</main>'''

migrate = f'''<main class="wrap doc">
<h1>Migrate from LaunchDarkly</h1>
<p>Your apps keep LaunchDarkly's SDKs. Their keys and service URLs change.</p>

<h2>1. Check that you can move</h2>
<p>Read <a href="{APP}/blob/main/docs/COMPATIBILITY.md">Compatibility</a>. Be careful if an app uses an untested SDK (iOS, Flutter, C++, Rust and others), reads flags from Redis or DynamoDB, or uses the Vercel, Fastly or Akamai edge SDKs. Each app must let you set the SDK's service URLs.</p>

<h2>2. Deploy</h2>
<p><a href="{DEPLOY}">Deploy to Cloudflare</a>, set the two secrets it asks for, and create your owner account.</p>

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
(out / 'index.html').write_text(page('LaunchLightly: open source feature flags on Cloudflare', "Self-hosted feature flags that work with LaunchDarkly's open-source SDKs.", index))
(out / 'migrate.html').write_text(page('Migrate from LaunchDarkly to LaunchLightly', 'Move your flags and apps in seven steps.', migrate))
