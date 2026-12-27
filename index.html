<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>GeoStock Pulse — Geopolitical Supply-Chain &amp; Market Impact Analyzer</title>
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'><rect width='16' height='16' rx='3' fill='%2310b981'/></svg>" />
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: { sans: ['Inter', 'sans-serif'], mono: ['JetBrains Mono', 'monospace'] },
        },
      },
    };
  </script>
  <style>
    body {
      background-color: #0b0f17;
      background-image:
        radial-gradient(at 0% 0%, rgba(16, 185, 129, 0.05) 0px, transparent 42%),
        radial-gradient(at 100% 0%, rgba(244, 63, 94, 0.05) 0px, transparent 40%);
      color: #e2e8f0;
      min-height: 100vh;
    }
    .panel { background: #111827; border: 1px solid rgba(148, 163, 184, 0.14); }
    .panel-glass { background: rgba(17, 24, 39, 0.88); backdrop-filter: blur(12px); border-bottom: 1px solid rgba(148, 163, 184, 0.14); }
    @keyframes pulseDot { 0%, 100% { opacity: 1; } 50% { opacity: 0.4; } }
    .live-dot { animation: pulseDot 2s ease-in-out infinite; }
  </style>
</head>
<body class="font-sans antialiased">
  <header class="sticky top-0 z-40 panel-glass">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3 flex flex-col lg:flex-row lg:items-center lg:justify-between gap-3">
      <div class="flex items-center gap-3">
        <div class="w-9 h-9 rounded-xl bg-emerald-500/15 border border-emerald-500/40 flex items-center justify-center text-emerald-400 font-bold">G</div>
        <div>
          <h1 class="text-base sm:text-lg font-bold text-white">GeoStock <span class="text-emerald-400">Pulse</span></h1>
          <div class="flex items-center gap-2 text-[11px] font-mono text-slate-400">
            <span id="sync-dot" class="w-1.5 h-1.5 rounded-full bg-amber-400 live-dot"></span>
            <span>Last Refreshed: <span id="last-refreshed">Syncing...</span></span>
            <span class="hidden sm:inline text-slate-600">|</span>
            <span class="hidden sm:inline">Auto-Sync: 10m Cron</span>
          </div>
        </div>
      </div>
      <div class="flex items-center gap-2 flex-wrap">
        <button onclick="copyWatchlistTickers()" class="px-3 py-1.5 rounded-lg text-xs font-medium bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-300 transition cursor-pointer">Copy Watchlist Tickers</button>
        <button onclick="exportToCSV()" class="px-3 py-1.5 rounded-lg text-xs font-medium bg-slate-900 hover:bg-slate-800 border border-slate-700 text-slate-300 transition cursor-pointer">Export CSV</button>
        <button onclick="syncFromDataJson()" class="px-3.5 py-1.5 rounded-lg text-xs font-semibold bg-emerald-500 hover:bg-emerald-400 text-slate-950 transition cursor-pointer">Refresh Now</button>
      </div>
    </div>
  </header>

  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 space-y-4">
    <section id="lead-banner" class="hidden panel rounded-2xl p-4 border-l-4 border-l-rose-500 bg-slate-900">
      <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
        <div>
          <div class="flex items-center gap-2 mb-1">
            <span id="lead-status" class="text-[10px] font-mono uppercase px-2 py-0.5 rounded bg-rose-500/20 text-rose-200 border border-rose-400/40">LIVE ALERT</span>
            <span id="lead-source" class="text-[11px] font-mono text-slate-300"></span>
          </div>
          <a id="lead-headline-title" href="#" target="_blank" rel="noopener" style="color:#f8fafc" class="text-sm sm:text-base font-semibold hover:text-emerald-300 transition"></a>
          <p id="lead-impact" class="text-xs text-slate-200 mt-1"></p>
        </div>
        <div id="lead-tickers" class="flex flex-wrap gap-1.5 shrink-0"></div>
      </div>
    </section>

    <section id="kpi-strip" class="grid grid-cols-2 lg:grid-cols-4 gap-3.5"></section>

    <section class="panel rounded-2xl p-4 sm:p-5">
      <div class="flex flex-wrap items-center justify-between gap-3 mb-3.5">
        <div>
          <h2 class="text-base sm:text-lg font-semibold text-white flex items-center gap-2">
            <span>Geopolitical Risk Monitor</span>
            <span id="matrix-count" class="text-xs font-mono px-2 py-0.5 rounded-full bg-slate-800 text-slate-300 border border-slate-700">0</span>
          </h2>
          <p class="text-xs text-slate-400 mt-0.5">Synced from data.json every 10 minutes.</p>
        </div>
        <div class="flex items-center gap-2">
          <div class="inline-flex items-center bg-slate-900 p-1 rounded-xl border border-slate-800">
            <button onclick="setTimeframe('5d')" data-tf="5d" class="tf-btn px-2.5 py-1 rounded-lg text-xs font-mono cursor-pointer">5D</button>
            <button onclick="setTimeframe('15d')" data-tf="15d" class="tf-btn px-2.5 py-1 rounded-lg text-xs font-mono cursor-pointer">15D</button>
            <button onclick="setTimeframe('1m')" data-tf="1m" class="tf-btn px-2.5 py-1 rounded-lg text-xs font-mono cursor-pointer">1M</button>
          </div>
          <input id="stock-search" type="text" placeholder="Search ticker..." oninput="state.search=this.value.trim().toLowerCase(); renderMatrix();" class="px-3 py-1.5 rounded-xl bg-slate-900 border border-slate-800 text-xs text-slate-200 w-40" />
        </div>
      </div>
      <div id="stock-matrix-body" class="divide-y divide-slate-800/70"></div>
    </section>

    <section class="panel rounded-2xl p-4 sm:p-5">
      <div class="flex items-center justify-between mb-3">
        <h2 class="text-sm sm:text-base font-semibold text-white">Live Geopolitical Wire</h2>
        <button id="wire-toggle-btn" onclick="state.wireOpen=!state.wireOpen; renderWire();" class="px-3 py-1 rounded-lg text-xs bg-slate-900 border border-slate-700 text-slate-200 cursor-pointer">Hide Wire</button>
      </div>
      <div id="wire-tabs" class="flex flex-wrap gap-1.5 mb-3"></div>
      <div id="live-news-wire" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3"></div>
    </section>
  </main>

  <script>
    const state = { timeframe: '5d', search: '', tickers: [], newsEvents: {}, activeTab: '', wireOpen: true };
    function fmtPct(v) {
      if (typeof v !== 'number' || isNaN(v)) return '<span class="text-slate-500">—</span>';
      const cls = v > 0 ? 'text-emerald-400' : v < 0 ? 'text-rose-400' : 'text-slate-400';
      return `<span class="font-mono ${cls}">${v > 0 ? '+' : ''}${v.toFixed(1)}%</span>`;
    }
    function renderSparkline(values, positive) {
      if (!Array.isArray(values) || values.length < 2) return '<span class="text-slate-600 text-[10px]">—</span>';
      const w = 88, h = 24, pad = 2;
      const min = Math.min(...values), max = Math.max(...values);
      const span = max - min || 1;
      const pts = values.map((v, i) => `${(pad + (i / (values.length - 1)) * (w - pad * 2)).toFixed(1)},${(h - pad - ((v - min) / span) * (h - pad * 2)).toFixed(1)}`).join(' ');
      return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" class="mx-auto"><polyline fill="none" stroke="${positive ? '#34d399' : '#fb7185'}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" points="${pts}" /></svg>`;
    }
    function setTimeframe(tf) { state.timeframe = tf; renderMatrix(); }
    function renderKPIs() {
      const rows = state.tickers;
      const top = [...rows].sort((a, b) => (b.change_5d_pct ?? -999) - (a.change_5d_pct ?? -999))[0];
      const worst = [...rows].sort((a, b) => (a.change_1m_pct ?? 999) - (b.change_1m_pct ?? 999))[0];
      document.getElementById('kpi-strip').innerHTML = `
        <div class="panel rounded-2xl p-4"><div class="text-[10px] font-mono text-slate-400">RISK POSTURE</div><div class="text-lg font-bold text-white mt-1">ELEVATED</div></div>
        <div class="panel rounded-2xl p-4"><div class="text-[10px] font-mono text-slate-400">NEXT CLIFF</div><div class="text-lg font-bold font-mono text-amber-300 mt-1">Jan 10, 2027</div></div>
        <div class="panel rounded-2xl p-4"><div class="text-[10px] font-mono text-slate-400">TOP MOVER (5D)</div><div class="text-lg font-bold font-mono text-emerald-400 mt-1">${top ? `${top.ticker} ${top.change_5d_pct >= 0 ? '+' : ''}${top.change_5d_pct}%` : '—'}</div></div>
        <div class="panel rounded-2xl p-4"><div class="text-[10px] font-mono text-slate-400">WEAKEST (1M)</div><div class="text-lg font-bold font-mono text-rose-400 mt-1">${worst ? `${worst.ticker} ${worst.change_1m_pct}%` : '—'}</div></div>
      `;
    }
    function renderMatrix() {
      document.querySelectorAll('.tf-btn').forEach(b => {
        b.className = `tf-btn px-2.5 py-1 rounded-lg text-xs font-mono cursor-pointer ${b.dataset.tf === state.timeframe ? 'bg-slate-700 text-white' : 'text-slate-400 hover:text-white'}`;
      });
      const rows = state.tickers.filter(t => !state.search || t.ticker.toLowerCase().includes(state.search) || (t.divergence || '').toLowerCase().includes(state.search));
      document.getElementById('matrix-count').textContent = String(rows.length);
      document.getElementById('stock-matrix-body').innerHTML = rows.map(r => {
        const val = state.timeframe === '15d' ? r.change_15d_pct : state.timeframe === '1m' ? r.change_1m_pct : r.change_5d_pct;
        return `
          <div class="grid grid-cols-2 md:grid-cols-12 gap-2 px-4 py-3 items-center hover:bg-slate-900/50">
            <div class="col-span-2 md:col-span-3"><div class="font-mono font-semibold text-white">${r.ticker}</div><div class="text-[11px] text-slate-400">${r.divergence || ''}</div></div>
            <div class="text-right md:col-span-2 font-mono text-xs text-slate-200">${typeof r.price === 'number' ? '$' + r.price.toFixed(2) : '—'}</div>
            <div class="md:col-span-1 text-right text-xs">${fmtPct(r.change_5d_pct)}</div>
            <div class="md:col-span-1 text-right text-xs">${fmtPct(r.change_15d_pct)}</div>
            <div class="md:col-span-1 text-right text-xs">${fmtPct(r.change_1m_pct)}</div>
            <div class="hidden md:block md:col-span-2">${renderSparkline(r.sparkline_5d, (val ?? 0) >= 0)}</div>
            <div class="hidden md:block md:col-span-2 text-xs text-slate-400 truncate">${r.verified_anchor || ''}</div>
          </div>
        `;
      }).join('');
    }
    function renderWire() {
      const keys = Object.keys(state.newsEvents || {});
      if (!keys.includes(state.activeTab)) state.activeTab = keys[0] || '';
      document.getElementById('wire-tabs').innerHTML = keys.map(k => `
        <button onclick="state.activeTab='${k}'; renderWire();" class="px-3 py-1 rounded-full text-xs font-mono border cursor-pointer ${k === state.activeTab ? 'bg-sky-500/20 border-sky-400 text-sky-200' : 'bg-slate-900 border-slate-800 text-slate-400'}">${k.replace(/_/g, ' ').toUpperCase()}</button>
      `).join('');
      const grid = document.getElementById('live-news-wire');
      grid.classList.toggle('hidden', !state.wireOpen);
      document.getElementById('wire-toggle-btn').textContent = state.wireOpen ? 'Hide Wire' : 'Show Wire';
      const items = state.newsEvents[state.activeTab] || [];
      grid.innerHTML = items.map(item => `
        <div class="rounded-xl p-3.5 bg-slate-900/70 border border-slate-800">
          <div class="text-[10px] font-mono text-slate-400 mb-1">${item.source || 'News'}</div>
          <div class="text-xs font-semibold text-white mb-2">${item.title}</div>
          <div class="text-[11px] text-slate-300">${item.stock_impact || ''}</div>
        </div>
      `).join('');
    }
    function copyWatchlistTickers() { navigator.clipboard?.writeText(state.tickers.map(t => t.ticker).join(', ')); }
    function exportToCSV() {
      const csv = ['Ticker,Price,5D%,15D%,1M%', ...state.tickers.map(t => `${t.ticker},${t.price ?? ''},${t.change_5d_pct ?? ''},${t.change_15d_pct ?? ''},${t.change_1m_pct ?? ''}`)].join('\n');
      const blob = new Blob([csv], { type: 'text/csv' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url; a.download = 'geostock-pulse.csv'; a.click();
      URL.revokeObjectURL(url);
    }
    async function syncFromDataJson() {
      try {
        const res = await fetch(`./data.json?t=${Date.now()}`, { cache: 'no-store' });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        document.getElementById('last-refreshed').textContent = data.updated_at_pst || data.updated_at || 'Synced';
        document.getElementById('sync-dot').className = 'w-1.5 h-1.5 rounded-full bg-emerald-400 live-dot';
        state.tickers = Array.isArray(data.tickers) ? data.tickers : [];
        state.newsEvents = data.news_events || {};
        if (data.lead_headline?.title) {
          const b = document.getElementById('lead-banner');
          b.classList.remove('hidden');
          document.getElementById('lead-status').textContent = data.lead_headline.status || 'LIVE ALERT';
          document.getElementById('lead-source').textContent = data.lead_headline.source || '';
          const a = document.getElementById('lead-headline-title');
          a.textContent = data.lead_headline.title;
          a.href = data.lead_headline.url || '#';
          a.style.color = '#f8fafc';
          document.getElementById('lead-impact').textContent = data.lead_headline.stock_impact || '';
          document.getElementById('lead-tickers').innerHTML = (data.lead_headline.affected_tickers || []).map(t => `<span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-950 text-emerald-300 border border-slate-700">${t}</span>`).join('');
        }
        renderKPIs(); renderMatrix(); renderWire();
      } catch (e) {
        document.getElementById('last-refreshed').textContent = `Offline (${e.message})`;
      }
    }
    syncFromDataJson();
    setInterval(syncFromDataJson, 600000);
  </script>
</body>
</html>
```[cite: 4]
