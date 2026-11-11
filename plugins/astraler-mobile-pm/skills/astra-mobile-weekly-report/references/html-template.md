# HTML Report Template

Use this template to generate the weekly report. Replace all `{{PLACEHOLDER}}` values with real data before writing the file.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{APP_NAME}} — Weekly Report {{WEEK_END}}</title>
<style>
  /* Palette as tokens. A published page renders inside the reader's own light or
     dark theme, so a hardcoded dark page looks foreign in a light viewer — which
     is why the first published run abandoned this template and authored its own.
     Light is the bare :root default; dark is applied for an explicit choice and
     for a system preference that has not been overridden. */
  :root {
    --bg: #F8F9FB;
    --panel: #FFFFFF;
    --panel-2: #F1F4F8;
    --rule-2: #E6EAF0;
    --rule: #D6DCE5;
    --ink: #151A21;
    --ink-strong: #0B0F14;
    --ink-2: #2E3742;
    --ink-3: #55606D;
    --ink-4: #6E7A88;
    --head-a: #1E3A5F;
    --head-b: #2D1B69;
    --accent: #2563EB;
    --accent-2: #1E40AF;
    --link: #1D4ED8;
    --seg-prem: #7C3AED;
    --seg-prem-2: #6D28D9;
    --seg-trial: #C2410C;
    --highlight: #B45309;
    --warn: #B45309;
    --warn-2: #92400E;
    --good: #047857;
    --bad: #B91C1C;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
    --bg: #0f1117;
    --panel: #1a1d27;
    --panel-2: #1e293b;
    --rule-2: #1e2433;
    --rule: #2d3748;
    --ink: #e2e8f0;
    --ink-strong: #f1f5f9;
    --ink-2: #cbd5e1;
    --ink-3: #94a3b8;
    --ink-4: #64748b;
    --head-a: #1e3a5f;
    --head-b: #2d1b69;
    --accent: #3b82f6;
    --accent-2: #1e40af;
    --link: #60a5fa;
    --seg-prem: #a78bfa;
    --seg-prem-2: #7c3aed;
    --seg-trial: #fb923c;
    --highlight: #fbbf24;
    --warn: #f59e0b;
    --warn-2: #d97706;
    --good: #10b981;
    --bad: #ef4444;
    }
  }
  :root[data-theme="dark"] {
    --bg: #0f1117;
    --panel: #1a1d27;
    --panel-2: #1e293b;
    --rule-2: #1e2433;
    --rule: #2d3748;
    --ink: #e2e8f0;
    --ink-strong: #f1f5f9;
    --ink-2: #cbd5e1;
    --ink-3: #94a3b8;
    --ink-4: #64748b;
    --head-a: #1e3a5f;
    --head-b: #2d1b69;
    --accent: #3b82f6;
    --accent-2: #1e40af;
    --link: #60a5fa;
    --seg-prem: #a78bfa;
    --seg-prem-2: #7c3aed;
    --seg-trial: #fb923c;
    --highlight: #fbbf24;
    --warn: #f59e0b;
    --warn-2: #d97706;
    --good: #10b981;
    --bad: #ef4444;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; background: var(--bg); color: var(--ink); }
  .header { background: linear-gradient(135deg, var(--head-a) 0%, var(--head-b) 100%); padding: 24px 32px; }
  .header h1 { font-size: 20px; font-weight: 700; color: #fff; }
  .header p { color: var(--ink-3); font-size: 13px; margin-top: 4px; }
  .body { padding: 24px 32px; max-width: 1400px; }
  .section-title { font-size: 16px; font-weight: 700; color: var(--ink-strong); margin: 24px 0 14px; padding-bottom: 8px; border-bottom: 1px solid var(--rule); }
  /* Bars are markup, not a charting library. An artifact blocks every external
     host, so a CDN script tag renders the page with empty chart boxes and no error;
     the same happens to the local file offline or behind a proxy that blocks the
     CDN. Widths are percentages of the largest value in that chart. */
  .bars { display: flex; flex-direction: column; gap: 10px; margin-top: 6px; }
  .bar-row { display: grid; grid-template-columns: 88px 1fr 78px; gap: 10px; align-items: center; }
  .bar-label { font-size: 12px; color: var(--ink-3); }
  .bar-track { background: var(--rule-2); border-radius: 3px; height: 16px; overflow: hidden; }
  .bar-fill { display: block; height: 100%; border-radius: 3px; }
  .bar-fill.tw { background: var(--accent); }
  .bar-fill.lw { background: var(--accent)55; }
  .bar-val { font-size: 12px; color: var(--ink-2); text-align: right; font-variant-numeric: tabular-nums; }
  .bar-legend { display: flex; gap: 16px; font-size: 11px; color: var(--ink-4); margin-bottom: 10px; }
  .bar-key { display: inline-block; width: 9px; height: 9px; border-radius: 2px; margin-right: 5px; }
  /* Provenance link. Navigation is NOT blocked in an artifact — only resource
     loading is — so these work everywhere the report does. */
  .src { font-size: 11px; font-weight: 400; color: var(--link); text-decoration: none; margin-left: 6px; white-space: nowrap; }
  .src:hover { text-decoration: underline; }
  .section-title:first-child { margin-top: 0; }
  .grid-3 { display: grid; grid-template-columns: repeat(3,1fr); gap: 16px; margin-bottom: 20px; }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px; }
  .card { background: var(--panel); border: 1px solid var(--rule); border-radius: 12px; padding: 20px; }
  .card h3 { font-size: 12px; color: var(--ink-4); font-weight: 500; margin-bottom: 10px; text-transform: uppercase; letter-spacing: .5px; }
  .kpi { font-size: 28px; font-weight: 700; color: var(--ink-strong); }
  .kpi-sub { font-size: 12px; color: var(--ink-4); margin-top: 4px; }
  .wow { font-size: 13px; font-weight: 600; margin-top: 6px; }
  .wow-up   { color: var(--good); }
  .wow-down { color: var(--bad); }
  .wow-flat { color: var(--ink-4); }
  .chart-wrap { position: relative; height: 260px; }
  .table { width: 100%; border-collapse: collapse; font-size: 13px; }
  .table th { padding: 9px 12px; background: var(--rule-2); color: var(--ink-4); font-size: 11px; font-weight: 500; text-transform: uppercase; border: 1px solid var(--rule); text-align: center; }
  .table th:first-child { text-align: left; }
  .table td { padding: 9px 12px; border: 1px solid var(--rule-2); text-align: center; }
  .table td:first-child { text-align: left; font-weight: 500; color: var(--ink); }
  .table tr:hover td { background: var(--rule-2); }
  .free-col   { color: var(--link); }
  .trial-col  { color: var(--seg-trial); }
  .prem-col   { color: var(--seg-prem); font-weight: 700; }
  .alert-box { padding: 10px 14px; border-radius: 8px; margin-bottom: 8px; font-size: 13px; display: flex; gap: 10px; align-items: flex-start; }
  .alert-critical { background: var(--bad)15; border-left: 3px solid var(--bad); }
  .alert-warn     { background: var(--warn)15; border-left: 3px solid var(--warn); }
  .alert-info     { background: var(--accent)15; border-left: 3px solid var(--accent); }
  .alert-ok       { background: var(--good)15; border-left: 3px solid var(--good); }
  .badge { display: inline-block; padding: 2px 8px; border-radius: 10px; font-size: 11px; font-weight: 700; }
  .badge-free  { background: var(--accent-2)22; color: var(--link); }
  .badge-trial { background: var(--warn-2)22; color: var(--seg-trial); }
  .badge-prem  { background: var(--seg-prem-2)22; color: var(--seg-prem); }
  .pct-good { color: var(--good); }
  .pct-warn { color: var(--warn); }
  .pct-bad  { color: var(--bad); }
</style>
</head>
<body>

<div class="header">
  <h1>📱 {{APP_NAME}} — Weekly Report</h1>
  <p>Period: {{WEEK_START}} → {{WEEK_END}} &nbsp;•&nbsp; Amplitude project: {{PROPERTY_ID}} &nbsp;•&nbsp; Manifest: <code>{{MANIFEST_SLUG}}</code> &nbsp;•&nbsp; Generated: {{GENERATED_AT}}</p>
</div>

<div class="body">

  <!-- GRANULARITY CALLOUT -->
  <div style="background:var(--panel-2); border-left:3px solid var(--seg-prem); padding:14px 18px; border-radius:8px; margin-bottom:24px; font-size:13px; color:var(--ink-2);">
    <strong style="color:var(--seg-prem);">More granular data</strong> — this report includes paywall placement attribution, feature→trial co-occurrence, trial feature engagement, post-purchase retention cohorts (D7/D14/D30), and premium drop rates per feature. Instrumentation gaps (if any) are listed at the bottom.
  </div>

  <!-- KEY EVENT HEALTH -->
  <div class="section-title">⭐ Key Event Health — <code style="font-size:14px; color:var(--highlight);">{{KEY_EVENT_NAME}}</code> ({{KEY_EVENT_FLOW}})</div>
  <div class="grid-3">
    <div class="card" style="border-color:var(--highlight)44;">
      <h3>Key Event Count</h3>
      <div class="kpi" style="color:var(--highlight);">{{KEY_EVENT_COUNT}}</div>
      <div class="kpi-sub">{{KEY_EVENT_USERS}} unique users</div>
      <div class="wow {{KEY_EVENT_WOW_CLASS}}">{{KEY_EVENT_WOW_ARROW}} {{KEY_EVENT_WOW_PCT}}% vs last week</div>
    </div>
    <div class="card">
      <h3>Activation Rate</h3>
      <div class="kpi">{{KEY_EVENT_ACTIVATION_PCT}}%</div>
      <div class="kpi-sub">{{KEY_EVENT_ACTIVATION_BASIS}}</div>
      <div class="wow {{KEY_EVENT_ACT_WOW_CLASS}}">{{KEY_EVENT_ACT_WOW_ARROW}} {{KEY_EVENT_ACT_WOW_DELTA}}pp vs last week</div>
    </div>
    <div class="card">
      <h3>Figma Reference</h3>
      <div style="font-size:13px; color:var(--ink-3); margin-bottom:8px;">Flow: <strong style="color:var(--ink-strong);">{{KEY_EVENT_FLOW}}</strong> ({{KEY_EVENT_CATEGORY}})</div>
      <a href="{{KEY_EVENT_FIGMA_URL}}" target="_blank" style="display:inline-block; padding:6px 12px; background:var(--seg-prem)22; color:var(--seg-prem); border-radius:6px; font-size:12px; text-decoration:none;">🎨 Inspect screen in Figma →</a>
    </div>
  </div>

  <!-- SEGMENT OVERVIEW -->
  <div class="section-title">👥 User Segments</div>
  <div class="grid-3">
    <div class="card" style="border-color:var(--accent-2)44;">
      <h3>🔵 Free</h3>
      <div class="kpi">{{FREE_USERS}}</div>
      <div class="kpi-sub">{{FREE_SESSIONS}} sessions</div>
      <div class="wow {{FREE_WOW_CLASS}}">{{FREE_WOW_ARROW}} {{FREE_WOW_PCT}}% vs last week</div>
    </div>
    <div class="card" style="border-color:var(--warn-2)44;">
      <h3>🟠 Trial</h3>
      <div class="kpi" style="color:var(--seg-trial);">{{TRIAL_USERS}}</div>
      <div class="kpi-sub">{{TRIAL_SESSIONS}} sessions</div>
      <div class="wow {{TRIAL_WOW_CLASS}}">{{TRIAL_WOW_ARROW}} {{TRIAL_WOW_PCT}}% vs last week</div>
    </div>
    <div class="card" style="border-color:var(--seg-prem-2)44;">
      <h3>🟣 Premium</h3>
      <div class="kpi" style="color:var(--seg-prem);">{{PREMIUM_USERS}}</div>
      <div class="kpi-sub">{{PREMIUM_SESSIONS}} sessions</div>
      <div class="wow {{PREMIUM_WOW_CLASS}}">{{PREMIUM_WOW_ARROW}} {{PREMIUM_WOW_PCT}}% vs last week</div>
    </div>
  </div>

  <!-- SEGMENT CHART -->
  <div class="grid-2">
    <div class="card">
      <h3 style="font-size:12px;color:var(--ink-4);font-weight:500;margin-bottom:12px;text-transform:uppercase;">Users by Segment (This Week vs Last Week)<a class="src" href="{{SEGMENT_CHART_URL}}" target="_blank" rel="noopener">chart&nbsp;↗</a></h3>
      <div class="bar-legend">
        <span><span class="bar-key" style="background:var(--accent)"></span>This week</span>
        <span><span class="bar-key" style="background:var(--accent)55"></span>Last week</span>
      </div>
      <div class="bars">
        <div class="bar-row"><span class="bar-label">Free</span><span class="bar-track"><span class="bar-fill tw" style="width:{{FREE_PCT}}%"></span></span><span class="bar-val">{{FREE_USERS}}</span></div>
        <div class="bar-row"><span class="bar-label"></span><span class="bar-track"><span class="bar-fill lw" style="width:{{FREE_LW_PCT}}%"></span></span><span class="bar-val">{{FREE_LW}}</span></div>
        <div class="bar-row"><span class="bar-label">Trial</span><span class="bar-track"><span class="bar-fill tw" style="width:{{TRIAL_PCT}}%"></span></span><span class="bar-val">{{TRIAL_USERS}}</span></div>
        <div class="bar-row"><span class="bar-label"></span><span class="bar-track"><span class="bar-fill lw" style="width:{{TRIAL_LW_PCT}}%"></span></span><span class="bar-val">{{TRIAL_LW}}</span></div>
        <div class="bar-row"><span class="bar-label">Premium</span><span class="bar-track"><span class="bar-fill tw" style="width:{{PREMIUM_PCT}}%"></span></span><span class="bar-val">{{PREMIUM_USERS}}</span></div>
        <div class="bar-row"><span class="bar-label"></span><span class="bar-track"><span class="bar-fill lw" style="width:{{PREMIUM_LW_PCT}}%"></span></span><span class="bar-val">{{PREMIUM_LW}}</span></div>
      </div>
    </div>
    <div class="card">
      <h3 style="font-size:12px;color:var(--ink-4);font-weight:500;margin-bottom:12px;text-transform:uppercase;">Events per User by Segment<a class="src" href="{{ENGAGEMENT_CHART_URL}}" target="_blank" rel="noopener">chart&nbsp;↗</a></h3>
      <div class="bars">
        <div class="bar-row"><span class="bar-label">Free</span><span class="bar-track"><span class="bar-fill tw" style="width:{{FREE_EPU_PCT}}%"></span></span><span class="bar-val">{{FREE_EPU}}</span></div>
        <div class="bar-row"><span class="bar-label">Trial</span><span class="bar-track"><span class="bar-fill tw" style="width:{{TRIAL_EPU_PCT}}%"></span></span><span class="bar-val">{{TRIAL_EPU}}</span></div>
        <div class="bar-row"><span class="bar-label">Premium</span><span class="bar-track"><span class="bar-fill tw" style="width:{{PREMIUM_EPU_PCT}}%"></span></span><span class="bar-val">{{PREMIUM_EPU}}</span></div>
      </div>
    </div>
  </div>

  <!-- FEATURE FUNNELS -->
  <div class="section-title">🎯 Feature Completion by Segment</div>
  <div class="card" style="overflow-x:auto; margin-bottom:20px;">
    <table class="table">
      <thead>
        <tr>
          <th>Feature</th>
          <th>Started</th>
          <th class="free-col">Free %</th>
          <th class="trial-col">Trial %</th>
          <th class="prem-col">Premium %</th>
          <th>WoW</th>
        </tr>
      </thead>
      <tbody>
        {{FUNNEL_ROWS}}
      </tbody>
    </table>
  </div>

  <!-- OUTCOME BREAKDOWN — worst entities. Omit the whole block when the manifest
       has no analytics.amplitude.outcomes; do not invent one. -->
  <div class="section-title">🖨️ {{OUTCOME_NAME}} — worst performers<a class="src" href="{{OUTCOME_CHART_URL}}" target="_blank" rel="noopener">chart&nbsp;↗</a></div>
  <div class="card" style="overflow-x:auto; margin-bottom:20px;">
    <p style="font-size:12px;color:var(--ink-4);margin-bottom:12px;">
      Ranked by <b>failed attempts</b>, not by rate — the worst rate is usually a device
      nobody owns. App average {{OUTCOME_AVG_PCT}}% over {{OUTCOME_TOTAL}} attempts ·
      coverage {{OUTCOME_COVERAGE_PCT}}% of attempts · floor {{OUTCOME_FLOOR}}.
      Full run: <code>/astra-mobile-outcome-breakdown</code>
    </p>
    {{OUTCOME_BROKEN_BLOCK}}
    <table>
      <thead><tr><th>{{OUTCOME_ENTITY_LABEL}}</th><th>Attempts</th><th>Success</th><th>Failed</th><th>vs avg</th><th>WoW</th></tr></thead>
      <tbody>{{OUTCOME_ROWS}}</tbody>
    </table>
  </div>

  <!-- WOW COMPARISON -->
  <div class="section-title">📈 Week-over-Week: Top Events</div>
  <div class="card" style="overflow-x:auto; margin-bottom:20px;">
    <table class="table">
      <thead>
        <tr>
          <th>Event</th>
          <th>This Week</th>
          <th>Last Week</th>
          <th>Change</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        {{WOW_ROWS}}
      </tbody>
    </table>
  </div>

  <!-- GRANULAR: PAYWALL PLACEMENT → TRIAL -->
  <div class="section-title">💳 More granular: Paywall Placement → Trial Started</div>
  <div class="card" style="overflow-x:auto; margin-bottom:20px;">
    {{PLACEMENT_TABLE}}
  </div>

  <!-- GRANULAR: FEATURE → TRIAL -->
  <div class="section-title">🚀 More granular: Feature → Trial Started (co-occurrence)</div>
  <div class="card" style="overflow-x:auto; margin-bottom:20px;">
    {{FEATURE_TO_TRIAL_TABLE}}
    <div style="margin-top:10px; font-size:11px; color:var(--ink-4); font-style:italic;">Note: Feature events co-occurring in the same session as <code>trial_started</code>. Not causal attribution.</div>
  </div>

  <!-- GRANULAR: TOP 3 DURING TRIAL -->
  <div class="section-title">🔥 More granular: Top 3 Features — Trial Users</div>
  <div class="grid-3">
    {{TRIAL_TOP3_CARDS}}
  </div>

  <!-- GRANULAR: POST-PURCHASE RETENTION -->
  <div class="section-title">💎 More granular: Post-Purchase Retention — Top 3 Features (Premium only)</div>
  <div class="grid-3">
    <div class="card">
      <h3>D7 after trial_converted</h3>
      {{D7_TOP3_LIST}}
    </div>
    <div class="card">
      <h3>D14 after trial_converted</h3>
      {{D14_TOP3_LIST}}
    </div>
    <div class="card">
      <h3>D30 after trial_converted</h3>
      {{D30_TOP3_LIST}}
    </div>
  </div>

  <!-- GRANULAR: FEATURE DROP RATE -->
  <div class="section-title">📉 More granular: Feature Drop Rate — Trial → Premium</div>
  <div class="card" style="overflow-x:auto; margin-bottom:20px;">
    <table class="table">
      <thead>
        <tr>
          <th>Feature (Flow)</th>
          <th class="trial-col">Trial Users</th>
          <th class="prem-col">Premium Users</th>
          <th>Drop Rate</th>
          <th>Flag</th>
        </tr>
      </thead>
      <tbody>
        {{DROP_RATE_ROWS}}
      </tbody>
    </table>
  </div>

  <!-- TRACKING ALERTS -->
  <div class="section-title">🚨 Tracking Alerts (grouped by flow)</div>
  <div id="alerts">
    {{ALERT_ITEMS}}
  </div>

  <!-- INSTRUMENTATION GAPS -->
  {{INSTRUMENTATION_GAPS_BLOCK}}

</div>

</body>
</html>
```

## Placeholder Reference

| Placeholder | Description | Example |
|---|---|---|
| `{{APP_NAME}}` | `app.name` from the manifest | `Smart Printer` |
| `{{WEEK_START}}` | First day of report period | `2026-04-07` |
| `{{WEEK_END}}` | Last day of report period | `2026-04-13` |
| `{{PROPERTY_ID}}` | Amplitude project id from the manifest | `831771` |
| `{{GENERATED_AT}}` | Timestamp of generation | `2026-04-14 09:00` |
| `{{FREE_USERS}}` | Free segment active users | `92,024` |
| `{{TRIAL_USERS}}` | Trial segment active users | `4,902` |
| `{{PREMIUM_USERS}}` | Premium segment active users | `2,935` |
| `{{FREE_SESSIONS}}` | Free sessions count | `100,372` |
| `{{FREE_WOW_CLASS}}` | CSS class for WoW direction | `wow-up` or `wow-down` or `wow-flat` |
| `{{FREE_WOW_ARROW}}` | Arrow indicator | `▲` or `▼` or `→` |
| `{{FREE_WOW_PCT}}` | WoW % change (absolute) | `12.3` |
| `{{FREE_EPU}}` | Events per user for free | `2.6` |

Rows above that name only the **Free** segment have a `TRIAL_` and a `PREMIUM_` twin with the
same meaning — `{{TRIAL_SESSIONS}}`, `{{PREMIUM_WOW_PCT}}`, `{{TRIAL_EPU}}` and so on. Every
placeholder in the HTML must be replaced; a `{{...}}` left in the output is a visible defect
in a report someone else reads.

### `{{OUTCOME_*}}` placeholders (worst-performing entities)

Filled from `/astra-mobile-outcome-breakdown` Steps 0–3 — see SKILL.md Step 6b. **Omit the whole block when
the manifest has no `analytics.amplitude.outcomes`.**

| Placeholder | What it is | Example |
|---|---|---|
| `{{OUTCOME_NAME}}` | Outcome name from the manifest | `Printer setup` |
| `{{OUTCOME_ENTITY_LABEL}}` | The dimension ranked, in the app's own words | `Printer model` |
| `{{OUTCOME_AVG_PCT}}` `{{OUTCOME_TOTAL}}` | App average and its denominator | `18.3` / `9,697` |
| `{{OUTCOME_COVERAGE_PCT}}` | Share of attempts the stacked queries reached — never assume 100 | `92.5` |
| `{{OUTCOME_FLOOR}}` | `min_volume` from the outcome config | `50` |
| `{{OUTCOME_BROKEN_BLOCK}}` | Callout for entities with **no successes at all**, or empty string. These are invisible in a success query and must be reconstructed by diffing; they are a different finding from "underperforming" and lead the section | `<p class="alert">2 models, 4,064 attempts, zero completions…</p>` |
| `{{OUTCOME_ROWS}}` | Five `<tr>` rows, ranked by **failed attempts** — not by rate | see below |
| `{{OUTCOME_CHART_URL}}` | Amplitude chart behind the breakdown | `https://app.amplitude.com/analytics/<org>/chart/new/<editId>` |

A row carries attempts, success rate, failed attempts, gap against the app average, and the
week-over-week move. Rank by failed attempts: the worst *rate* is usually a device nobody owns.

### Bar widths and chart links

The two segment charts are markup, not a library — see the note in the stylesheet. Each bar
takes a **percentage of the largest value in its own chart**, so the widest bar is always
100% and the rest are proportional to it. Compute them; do not eyeball them.

```
FREE_PCT = round(FREE_USERS / max(FREE_USERS, FREE_LW, TRIAL_USERS, TRIAL_LW,
                                  PREMIUM_USERS, PREMIUM_LW) * 100)
```

| Placeholder | What it is | Example |
|---|---|---|
| `{{FREE_PCT}}` `{{FREE_LW_PCT}}` | Free bar widths, this week and last | `100` / `94` |
| `{{TRIAL_PCT}}` `{{TRIAL_LW_PCT}}` | Trial bar widths | `5` / `6` |
| `{{PREMIUM_PCT}}` `{{PREMIUM_LW_PCT}}` | Premium bar widths | `3` / `3` |
| `{{FREE_EPU_PCT}}` `{{TRIAL_EPU_PCT}}` `{{PREMIUM_EPU_PCT}}` | Events-per-user bar widths, scaled to the largest of the three | `21` / `100` / `74` |
| `{{SEGMENT_CHART_URL}}` | Amplitude chart behind the segment split | `https://app.amplitude.com/analytics/<org>/chart/new/<editId>` |
| `{{ENGAGEMENT_CHART_URL}}` | Amplitude chart behind events-per-user | same shape |

**Every number in this report should carry its chart link**, not just these two headings —
see [EVIDENCE.md](../../../EVIDENCE.md). Use the `src` class:

```html
<div class="kpi">{{KEY_EVENT_USERS}}<a class="src" href="{{KEY_EVENT_CHART_URL}}"
   target="_blank" rel="noopener">chart&nbsp;↗</a></div>
```

Links are safe in every delivery path. An artifact blocks external **resource loading** —
scripts, stylesheets, images, `fetch` — but not **navigation**, so an Amplitude link opens
normally. Verified by probe, not assumed. A reader without an Amplitude seat still sees the
number; a reader with one can check the definition and the denominator behind it, which prose
cannot show.
| `{{FREE_LW}}` | Free users last week | `88,500` |
| `{{FUNNEL_ROWS}}` | HTML `<tr>` rows for funnel table | see below |
| `{{WOW_ROWS}}` | HTML `<tr>` rows for WoW table | see below |
| `{{ALERT_ITEMS}}` | HTML alert-box divs | see below |

## Row Templates

### Funnel row:
```html
<tr>
  <td>{{FEATURE_EMOJI}} {{FEATURE_NAME}}</td>
  <td>{{TOTAL_STARTED}}</td>
  <td class="free-col {{PCT_CLASS}}">{{FREE_COMPLETION}}%</td>
  <td class="trial-col {{PCT_CLASS}}">{{TRIAL_COMPLETION}}%</td>
  <td class="prem-col {{PCT_CLASS}}">{{PREMIUM_COMPLETION}}%</td>
  <td class="{{WOW_CLASS}}">{{WOW_ARROW}} {{WOW_VALUE}}%</td>
</tr>
```

### WoW event row:
```html
<tr>
  <td><code style="font-size:11px;color:#60a5fa;">{{EVENT_NAME}}</code></td>
  <td>{{THIS_WEEK_COUNT}}</td>
  <td>{{LAST_WEEK_COUNT}}</td>
  <td class="{{CHANGE_CLASS}}">{{CHANGE_ARROW}} {{CHANGE_PCT}}%</td>
  <td><span style="font-size:11px;">{{STATUS_EMOJI}} {{STATUS_TEXT}}</span></td>
</tr>
```

### Alert item:
```html
<div class="alert-box {{ALERT_CLASS}}">
  <span>{{ALERT_EMOJI}}</span>
  <div><strong>{{ALERT_TITLE}}</strong><br><span style="color:#94a3b8;font-size:12px;">{{ALERT_DESC}}</span></div>
</div>
```

Alert classes: `alert-critical` (🔴), `alert-warn` (🟡), `alert-info` (🔵), `alert-ok` (🟢)

---

## Granular Section Row Templates

### `{{PLACEMENT_TABLE}}` — Paywall placement → Trial

```html
<table class="table">
  <thead>
    <tr><th>Placement</th><th>Trials Started</th><th>Users</th><th>Share %</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><code style="font-size:11px;color:#fb923c;">{{PLACEMENT_ID}}</code></td>
      <td>{{PLACEMENT_TRIALS}}</td>
      <td>{{PLACEMENT_USERS}}</td>
      <td><strong>{{PLACEMENT_SHARE_PCT}}%</strong></td>
    </tr>
    <!-- repeat per placement -->
  </tbody>
</table>
```

If placement dimension is missing, replace `{{PLACEMENT_TABLE}}` with:
```html
<div style="padding:20px; text-align:center; color:#94a3b8; font-size:13px;">
  ⚠️ App has not tagged the <code style="color:#fb923c;">placement</code> param on the <code>trial_started</code> event.
  See instrumentation gaps at the bottom of the report.
</div>
```

### `{{FEATURE_TO_TRIAL_TABLE}}` — Feature → Trial Started

```html
<table class="table">
  <thead>
    <tr><th>Feature (Flow)</th><th>Trial-Triggering Sessions</th><th>Share %</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><code style="font-size:11px;color:#60a5fa;">{{FEATURE_EVENT}}</code> <span style="color:#64748b;">({{FLOW_NAME}})</span></td>
      <td>{{FEAT_TRIAL_SESSIONS}}</td>
      <td><strong>{{FEAT_TRIAL_SHARE_PCT}}%</strong></td>
    </tr>
    <!-- repeat per feature, top 10 -->
  </tbody>
</table>
```

### `{{TRIAL_TOP3_CARDS}}` — Top 3 features during trial

Render 3 cards (each a `<div class="card">`):
```html
<div class="card">
  <h3>#{{RANK}} — {{FLOW_NAME}}</h3>
  <div class="kpi" style="font-size:20px;">{{FEATURE_EVENT}}</div>
  <div class="kpi-sub">{{USERS}} users &nbsp;•&nbsp; {{EVENT_COUNT}} events</div>
</div>
```

### `{{D7_TOP3_LIST}}`, `{{D14_TOP3_LIST}}`, `{{D30_TOP3_LIST}}` — Post-purchase cohort retention

```html
<ol style="list-style:none; padding:0; margin:0;">
  <li style="padding:10px 0; border-bottom:1px solid #2d3748;">
    <div style="font-size:13px; color:#a78bfa;">
      <code style="font-size:11px;">{{FEATURE_EVENT}}</code>
    </div>
    <div style="font-size:11px; color:#64748b; margin-top:2px;">{{USERS}} premium users &nbsp;•&nbsp; {{FLOW_NAME}}</div>
  </li>
  <!-- top 3 -->
</ol>
```

If cohort data is unavailable (missing `days_since_trial_converted` dimension), replace the list with:
```html
<div style="padding:20px 0; text-align:center; color:#94a3b8; font-size:12px;">
  ⚠️ Missing cohort dimension.<br>See instrumentation gaps.
</div>
```

### `{{DROP_RATE_ROWS}}` — Feature drop rate (Trial → Premium)

```html
<tr>
  <td><code style="font-size:11px;color:#60a5fa;">{{FEATURE_EVENT}}</code> <span style="color:#64748b;">({{FLOW_NAME}})</span></td>
  <td class="trial-col">{{TRIAL_USERS}}</td>
  <td class="prem-col">{{PREMIUM_USERS}}</td>
  <td class="{{DROP_CLASS}}">{{DROP_RATE_PCT}}%</td>
  <td>{{DROP_FLAG_EMOJI}} {{DROP_FLAG_TEXT}}</td>
</tr>
```

Drop class: `pct-bad` if drop > 50%, `pct-good` if drop < -20% (premium engagement up), `pct-warn` otherwise.
Drop flag text: "Heavy drop after trial" / "Premium leans in" / "Neutral".

### `{{INSTRUMENTATION_GAPS_BLOCK}}` — Collapsed details at the bottom

```html
<details style="margin-top:24px; padding:14px 18px; background:#1e293b; border-radius:8px; border-left:3px solid #f59e0b;">
  <summary style="cursor:pointer; color:#f59e0b; font-weight:600; font-size:13px;">📋 Instrumentation gaps — improve next report</summary>
  <ul style="margin-top:10px; padding-left:20px; color:#cbd5e1; font-size:12px; line-height:1.7;">
    <li>{{GAP_ITEM}}</li>
    <!-- one li per gap detected -->
  </ul>
</details>
```

If there are no gaps, omit this block entirely.

### `{{KEY_EVENT_*}}` placeholders (Key Event Health card)

| Placeholder | Value | Example |
|---|---|---|
| `{{KEY_EVENT_NAME}}` | Ingested name of Key Event | `tanning_session_started` |
| `{{KEY_EVENT_FLOW}}` | Flow page name from manifest | `Tanning Session` |
| `{{KEY_EVENT_CATEGORY}}` | Flow category | `IN APP EXPERIENCE` |
| `{{KEY_EVENT_COUNT}}` | This week event count | `12,345` |
| `{{KEY_EVENT_USERS}}` | Unique users this week | `3,210` |
| `{{KEY_EVENT_WOW_PCT}}` | WoW % change | `15.3` |
| `{{KEY_EVENT_ACTIVATION_PCT}}` | Activation rate. **Never Key Event users / active users** — the portfolio defines active users AS Key Event performers, so that ratio is 1 by construction. Use install → first Key Event, or Key Event users over app openers. See SKILL.md Step 4d | `42.1` |
| `{{KEY_EVENT_ACTIVATION_BASIS}}` | The denominator you actually used, rendered under the number so the reader can see it | `first Key Event / installs, 7-day window` |
| `{{KEY_EVENT_ACT_WOW_DELTA}}` | pp change in activation rate | `3.2` |
| `{{KEY_EVENT_FIGMA_URL}}` | `https://figma.com/design/<key>/?node-id=<id>` | — |
| `{{MANIFEST_SLUG}}` | app_slug from manifest | `tanning-app` |

If no Key Event is set in manifest, replace the entire `<!-- KEY EVENT HEALTH -->` block with a single line:

```html
<div style="padding:14px 18px; background:#fbbf2415; border-left:3px solid #fbbf24; border-radius:8px; margin-bottom:24px; font-size:13px; color:#fbbf24;">
  🟡 No Key Event configured — run <code>/astra-mobile-project-init {{MANIFEST_SLUG}} refresh</code> to mark the Aha moment flow. Report will be more useful with activation tracking.
</div>
```
