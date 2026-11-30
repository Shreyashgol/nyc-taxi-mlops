"""Frontend HTML for NYC Taxi MLOps Demo Platform."""

INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>NYC Taxi MLOps & RAG Operations Platform</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg: #0b0f19;
      --card-bg: rgba(18, 24, 38, 0.7);
      --card-border: rgba(255, 255, 255, 0.08);
      --card-hover: rgba(255, 255, 255, 0.12);
      --primary: #6366f1;
      --primary-hover: #4f46e5;
      --accent: #06b6d4;
      --success: #10b981;
      --warning: #f59e0b;
      --text: #f3f4f6;
      --text-muted: #9ca3af;
      --font: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      --mono: 'JetBrains Mono', monospace;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background-color: var(--bg);
      background-image: 
        radial-gradient(at 0% 0%, rgba(99, 102, 241, 0.15) 0px, transparent 50%),
        radial-gradient(at 100% 100%, rgba(6, 182, 212, 0.12) 0px, transparent 50%);
      color: var(--text);
      font-family: var(--font);
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }

    header {
      border-bottom: 1px solid var(--card-border);
      backdrop-filter: blur(12px);
      background: rgba(11, 15, 25, 0.8);
      position: sticky;
      top: 0;
      z-index: 50;
      padding: 1rem 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }
    .brand-icon {
      width: 2.2rem;
      height: 2.2rem;
      background: linear-gradient(135deg, var(--primary), var(--accent));
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 700;
      color: white;
      box-shadow: 0 4px 12px rgba(99, 102, 241, 0.4);
    }
    .brand h1 {
      font-size: 1.25rem;
      font-weight: 700;
      letter-spacing: -0.02em;
      background: linear-gradient(to right, #fff, #cbd5e1);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .brand-tag {
      font-size: 0.75rem;
      color: var(--accent);
      border: 1px solid rgba(6, 182, 212, 0.3);
      padding: 0.15rem 0.5rem;
      border-radius: 9999px;
      text-transform: uppercase;
      font-weight: 600;
      letter-spacing: 0.05em;
    }

    .telemetry-bar {
      display: flex;
      gap: 1.5rem;
      align-items: center;
      font-family: var(--mono);
      font-size: 0.82rem;
    }
    .telemetry-item {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      color: var(--text-muted);
    }
    .badge {
      display: inline-block;
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--success);
      box-shadow: 0 0 8px var(--success);
    }

    main {
      flex: 1;
      max-width: 1400px;
      width: 100%;
      margin: 0 auto;
      padding: 2rem;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 2rem;
    }

    @media (max-width: 1024px) {
      main { grid-template-columns: 1fr; }
    }

    .card {
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: 16px;
      padding: 1.75rem;
      backdrop-filter: blur(16px);
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
      display: flex;
      flex-direction: column;
      gap: 1.25rem;
    }

    .card-title {
      font-size: 1.15rem;
      font-weight: 600;
      display: flex;
      align-items: center;
      gap: 0.6rem;
      color: #fff;
    }
    .card-desc {
      font-size: 0.88rem;
      color: var(--text-muted);
      line-height: 1.4;
    }

    .form-group {
      display: flex;
      flex-direction: column;
      gap: 0.5rem;
    }
    label {
      font-size: 0.85rem;
      font-weight: 500;
      color: var(--text-muted);
    }
    select, input, textarea {
      width: 100%;
      padding: 0.75rem 1rem;
      background: rgba(11, 15, 25, 0.7);
      border: 1px solid var(--card-border);
      border-radius: 8px;
      color: var(--text);
      font-family: var(--font);
      font-size: 0.92rem;
      outline: none;
      transition: all 0.2s;
    }
    select:focus, input:focus, textarea:focus {
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
    }

    .btn {
      padding: 0.75rem 1.5rem;
      background: linear-gradient(135deg, var(--primary), var(--primary-hover));
      color: white;
      border: none;
      border-radius: 8px;
      font-weight: 600;
      font-size: 0.95rem;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
      transition: all 0.2s;
      box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
    }
    .btn:hover {
      transform: translateY(-1px);
      box-shadow: 0 6px 16px rgba(99, 102, 241, 0.4);
    }
    .btn:disabled {
      opacity: 0.5;
      cursor: not-allowed;
      transform: none;
    }

    .result-box {
      background: rgba(11, 15, 25, 0.5);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 1.25rem;
      display: none;
    }
    .result-box.active { display: block; }

    .quote-display {
      display: flex;
      align-items: baseline;
      gap: 0.5rem;
      margin-bottom: 0.75rem;
    }
    .quote-duration {
      font-size: 2.5rem;
      font-weight: 700;
      color: var(--accent);
      font-family: var(--mono);
    }
    .quote-unit {
      font-size: 1rem;
      color: var(--text-muted);
    }

    .pill-row {
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
      margin-top: 0.75rem;
    }
    .pill {
      font-family: var(--mono);
      font-size: 0.75rem;
      background: rgba(255, 255, 255, 0.05);
      padding: 0.25rem 0.6rem;
      border-radius: 6px;
      border: 1px solid var(--card-border);
      color: var(--text-muted);
    }
    .pill.highlight {
      background: rgba(6, 182, 212, 0.15);
      color: var(--accent);
      border-color: rgba(6, 182, 212, 0.3);
    }

    .chat-container {
      display: flex;
      flex-direction: column;
      height: 380px;
      background: rgba(11, 15, 25, 0.6);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      overflow-y: auto;
      padding: 1rem;
      gap: 1rem;
    }
    .msg {
      max-width: 85%;
      padding: 0.85rem 1.1rem;
      border-radius: 12px;
      font-size: 0.9rem;
      line-height: 1.5;
    }
    .msg-user {
      align-self: flex-end;
      background: var(--primary);
      color: white;
      border-bottom-right-radius: 2px;
    }
    .msg-assistant {
      align-self: flex-start;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--card-border);
      border-bottom-left-radius: 2px;
    }
    .msg-meta {
      margin-top: 0.5rem;
      font-size: 0.75rem;
      color: var(--text-muted);
      border-top: 1px solid rgba(255, 255, 255, 0.08);
      padding-top: 0.5rem;
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
      font-family: var(--mono);
    }

    .sample-prompts {
      display: flex;
      flex-wrap: wrap;
      gap: 0.5rem;
    }
    .sample-pill {
      font-size: 0.78rem;
      background: rgba(255, 255, 255, 0.05);
      border: 1px solid var(--card-border);
      padding: 0.35rem 0.75rem;
      border-radius: 9999px;
      cursor: pointer;
      color: var(--text-muted);
      transition: all 0.2s;
    }
    .sample-pill:hover {
      background: rgba(99, 102, 241, 0.2);
      border-color: var(--primary);
      color: #fff;
    }

    footer {
      border-top: 1px solid var(--card-border);
      padding: 1.5rem 2rem;
      text-align: center;
      font-size: 0.85rem;
      color: var(--text-muted);
      background: rgba(11, 15, 25, 0.8);
      margin-top: auto;
    }
    footer a { color: var(--accent); text-decoration: none; }
    footer a:hover { text-decoration: underline; }
  </style>
</head>
<body>

  <header>
    <div class="brand">
      <div class="brand-icon">NYC</div>
      <div>
        <h1>Taxi MLOps & RAG Platform</h1>
      </div>
      <div class="brand-tag">Production Live</div>
    </div>
    <div class="telemetry-bar">
      <div class="telemetry-item">
        <span class="badge"></span>
        <span id="service-status">Traefik Active</span>
      </div>
      <div class="telemetry-item">
        <span>App SHA:</span>
        <strong id="git-sha">...</strong>
      </div>
    </div>
  </header>

  <main>
    <!-- Section 1: Real-time Model Serving -->
    <div class="card">
      <div>
        <div class="card-title">
          <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
          Real-Time Duration Prediction
        </div>
        <p class="card-desc">
          Quotes travel time across TLC taxi zones powered by <strong>LightGBM</strong> running on Graviton arm64 behind zero-downtime blue-green deployment.
        </p>
      </div>

      <form id="predict-form" onsubmit="handlePredict(event)" style="display:flex; flex-direction:column; gap:1rem;">
        <div class="form-group">
          <label>Pickup Zone</label>
          <select id="pickup-zone" required></select>
        </div>
        <div class="form-group">
          <label>Dropoff Zone</label>
          <select id="dropoff-zone" required></select>
        </div>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
          <div class="form-group">
            <label>Pickup Date & Time</label>
            <input type="datetime-local" id="pickup-time" required>
          </div>
          <div class="form-group">
            <label>Trip Distance (miles, optional)</label>
            <input type="number" step="0.1" id="trip-distance" placeholder="Auto-estimated">
          </div>
        </div>

        <button type="submit" id="predict-btn" class="btn">
          Get Instant Quote
        </button>
      </form>

      <div id="quote-result" class="result-box">
        <div class="quote-display">
          <span class="quote-duration" id="duration-val">--</span>
          <span class="quote-unit">minutes</span>
        </div>
        <div class="pill-row">
          <span class="pill highlight" id="model-alias">champion</span>
          <span class="pill" id="model-version">v1</span>
          <span class="pill" id="model-name">lgbm-regressor</span>
        </div>
      </div>
    </div>

    <!-- Section 2: AI Ops & RAG Assistant -->
    <div class="card">
      <div>
        <div class="card-title">
          <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z"></path></svg>
          Ops AI Assistant (RAG + MCP Agent)
        </div>
        <p class="card-desc">
          Grounded by <strong>pgvector</strong> semantic search over Ops Wiki & TLC policies with live <strong>MCP tool calling</strong> into Redshift Data Warehouse.
        </p>
      </div>

      <div class="sample-prompts">
        <span class="sample-pill" onclick="fillPrompt('How long from JFK Airport to Times Sq/Theatre District at 5pm on a Friday?')">JFK to Times Sq (Buffer policy)</span>
        <span class="sample-pill" onclick="fillPrompt('What are the rules and fees for airport flat fares?')">Airport fees policy</span>
        <span class="sample-pill" onclick="fillPrompt('What are the historical stats for JFK Airport on Friday 5pm?')">Redshift warehouse stats</span>
      </div>

      <div class="chat-container" id="chat-box">
        <div class="msg msg-assistant">
          Hello! I am your NYC Taxi Operations Assistant. Ask me about TLC dispatch policies, live travel estimates, or historical warehouse statistics.
        </div>
      </div>

      <form id="assist-form" onsubmit="handleAssist(event)" style="display:flex; gap:0.5rem;">
        <input type="text" id="assist-query" placeholder="Ask about policies, duration quotes, or zone stats..." required autocomplete="off">
        <button type="submit" id="assist-btn" class="btn" style="min-width: 100px;">Send</button>
      </form>
    </div>
  </main>

  <footer>
    NYC Taxi MLOps Architecture &bull; AWS Learner Lab (Graviton EC2, Redshift, RDS pgvector) &bull; Dagster Orchestration &bull; MLflow Registry &bull; Langfuse Traced
  </footer>

  <script>
    let zonesData = [];

    // Initialize datetime picker with current local time
    const now = new Date();
    now.setMinutes(now.getMinutes() - now.getTimezoneOffset());
    document.getElementById('pickup-time').value = now.toISOString().slice(0, 16);

    async function loadMetadata() {
      try {
        const vRes = await fetch('/version');
        if (vRes.ok) {
          const v = await vRes.json();
          document.getElementById('git-sha').textContent = v.git_sha ? v.git_sha.substring(0, 7) : 'prod';
        }

        const zRes = await fetch('/zones');
        if (zRes.ok) {
          zonesData = await zRes.json();
          populateZones();
        }
      } catch (e) {
        console.error('Metadata load error:', e);
      }
    }

    function populateZones() {
      const pSelect = document.getElementById('pickup-zone');
      const dSelect = document.getElementById('dropoff-zone');
      pSelect.innerHTML = '';
      dSelect.innerHTML = '';

      zonesData.forEach(z => {
        const optP = document.createElement('option');
        optP.value = z.id;
        optP.textContent = `${z.zone} (${z.borough})`;
        if (z.id === 132) optP.selected = true; // JFK Airport default
        pSelect.appendChild(optP);

        const optD = document.createElement('option');
        optD.value = z.id;
        optD.textContent = `${z.zone} (${z.borough})`;
        if (z.id === 230) optD.selected = true; // Times Sq default
        dSelect.appendChild(optD);
      });
    }

    async function handlePredict(e) {
      e.preventDefault();
      const btn = document.getElementById('predict-btn');
      btn.disabled = true;
      btn.textContent = 'Calculating...';

      const pickup_zone_id = parseInt(document.getElementById('pickup-zone').value);
      const dropoff_zone_id = parseInt(document.getElementById('dropoff-zone').value);
      const pickup_datetime = new Date(document.getElementById('pickup-time').value).toISOString();
      const distVal = document.getElementById('trip-distance').value;
      const trip_distance_miles = distVal ? parseFloat(distVal) : undefined;

      const payload = { pickup_zone_id, dropoff_zone_id, pickup_datetime };
      if (trip_distance_miles) payload.trip_distance_miles = trip_distance_miles;

      try {
        const res = await fetch('/predict', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const data = await res.json();
        if (res.ok) {
          document.getElementById('duration-val').textContent = data.duration_minutes.toFixed(1);
          document.getElementById('model-alias').textContent = data.model.alias || 'baseline';
          document.getElementById('model-version').textContent = data.model.version;
          document.getElementById('model-name').textContent = data.model.name;
          document.getElementById('quote-result').classList.add('active');
        } else {
          alert('Prediction error: ' + JSON.stringify(data));
        }
      } catch (err) {
        alert('Network error connecting to prediction API: ' + err.message);
      } finally {
        btn.disabled = false;
        btn.textContent = 'Get Instant Quote';
      }
    }

    function fillPrompt(text) {
      document.getElementById('assist-query').value = text;
      document.getElementById('assist-query').focus();
    }

    async function handleAssist(e) {
      e.preventDefault();
      const input = document.getElementById('assist-query');
      const question = input.value.trim();
      if (!question) return;

      appendMsg(question, 'user');
      input.value = '';

      const btn = document.getElementById('assist-btn');
      btn.disabled = true;
      btn.textContent = 'Thinking...';

      const thinkingMsgId = appendThinking();

      try {
        const res = await fetch('/assist', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ question })
        });
        const data = await res.json();
        removeThinking(thinkingMsgId);

        if (res.ok) {
          appendMsg(data.answer, 'assistant', data);
        } else {
          appendMsg('Error: ' + (data.detail || JSON.stringify(data)), 'assistant');
        }
      } catch (err) {
        removeThinking(thinkingMsgId);
        appendMsg('Connection error: ' + err.message, 'assistant');
      } finally {
        btn.disabled = false;
        btn.textContent = 'Send';
      }
    }

    function appendMsg(text, sender, meta) {
      const box = document.getElementById('chat-box');
      const div = document.createElement('div');
      div.className = `msg msg-${sender}`;
      div.innerText = text;

      if (meta && (meta.sources?.length || meta.tool_calls?.length)) {
        const metaDiv = document.createElement('div');
        metaDiv.className = 'msg-meta';

        if (meta.sources?.length) {
          const sTitles = meta.sources.map(s => `${s.title} (score: ${s.score.toFixed(2)})`).join(', ');
          const sSpan = document.createElement('span');
          sSpan.innerHTML = `<strong>Sources:</strong> ${sTitles}`;
          metaDiv.appendChild(sSpan);
        }

        if (meta.tool_calls?.length) {
          const tNames = meta.tool_calls.map(t => `${t.name}()`).join(', ');
          const tSpan = document.createElement('span');
          tSpan.innerHTML = `<strong>MCP Tools Invoked:</strong> ${tNames}`;
          metaDiv.appendChild(tSpan);
        }

        if (meta.trace_id) {
          const trSpan = document.createElement('span');
          trSpan.innerHTML = `<strong>Langfuse Trace:</strong> ${meta.trace_id.substring(0, 8)}...`;
          metaDiv.appendChild(trSpan);
        }

        div.appendChild(metaDiv);
      }

      box.appendChild(div);
      box.scrollTop = box.scrollHeight;
    }

    function appendThinking() {
      const id = 'thinking-' + Date.now();
      const box = document.getElementById('chat-box');
      const div = document.createElement('div');
      div.id = id;
      div.className = 'msg msg-assistant';
      div.style.fontStyle = 'italic';
      div.style.opacity = '0.7';
      div.textContent = 'Retrieving context & running tools...';
      box.appendChild(div);
      box.scrollTop = box.scrollHeight;
      return id;
    }

    function removeThinking(id) {
      const el = document.getElementById(id);
      if (el) el.remove();
    }

    loadMetadata();
  </script>
</body>
</html>
"""
