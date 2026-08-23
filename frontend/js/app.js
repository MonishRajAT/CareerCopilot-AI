/* =========================================================
   CareerCopilot AI — App Orchestrator
   UI state, navigation, rendering, and event handlers.
   ========================================================= */

(() => {
  const ANALYSIS_STEPS = [
    'Preparing documents',
    'Extracting information',
    'Analyzing skills',
    'Comparing resume with job description',
    'Generating interview questions',
    'Building personalized roadmap',
  ];

  const VIEWS = ['upload', 'analyzing', 'dashboard', 'skill-gap', 'interview', 'roadmap'];
  const NAV_VIEWS = ['dashboard', 'skill-gap', 'interview', 'roadmap'];

  let stepTimer = null;
  let healthPollTimer = null;

  /* ---------------- Icon injection ---------------- */
  function injectIcons(root = document) {
    root.querySelectorAll('[data-icon]').forEach((el) => {
      const name = el.getAttribute('data-icon');
      if (ICONS[name]) el.innerHTML = ICONS[name];
    });
  }

  /* ---------------- Toasts ---------------- */
  function showToast({ title, message, type = 'error' }) {
    const stack = document.getElementById('toast-stack');
    const el = document.createElement('div');
    el.className = `toast toast-${type}`;
    const iconName = type === 'warning' ? 'alert' : type === 'info' ? 'spark' : 'alert';
    el.innerHTML = `
      <span class="toast-icon">${ICONS[iconName]}</span>
      <div class="toast-body">
        <div class="toast-title">${title}</div>
        <div class="toast-msg">${message}</div>
      </div>
      <button class="toast-close" aria-label="Dismiss">${ICONS.x}</button>
    `;
    stack.appendChild(el);
    const remove = () => el.remove();
    el.querySelector('.toast-close').addEventListener('click', remove);
    setTimeout(remove, 7000);
  }

  /* ---------------- View switching ---------------- */
  function showView(name) {
    state.currentView = name;
    VIEWS.forEach((v) => {
      const section = document.getElementById(`view-${v}`);
      if (!section) return;
      section.hidden = v !== name;
    });

    document.querySelectorAll('.nav-item[data-view], .bottom-nav-item[data-view]').forEach((btn) => {
      btn.setAttribute('aria-current', String(btn.getAttribute('data-view') === name));
    });

    if (name !== 'upload' && name !== 'analyzing') {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
  }

  function setNavEnabled(enabled) {
    document.querySelectorAll('.nav-item[data-view], .bottom-nav-item[data-view]').forEach((btn) => {
      btn.disabled = !enabled;
    });
    const dot = document.getElementById('dot-dashboard');
    if (dot) dot.classList.toggle('is-visible', enabled);
  }

  /* ---------------- Backend health ---------------- */
  async function pollHealth() {
    if (state.isAnalyzing) return; // don't let a long-running analysis look like an outage
    const online = await API.checkHealth();
    state.backendStatus = online ? 'online' : 'offline';
    updateHealthUI();
  }

  function updateHealthUI() {
    const dot = document.getElementById('status-dot');
    const dotMobile = document.getElementById('status-dot-mobile');
    const text = document.getElementById('status-text');
    const cls = state.backendStatus === 'online' ? 'online'
      : state.backendStatus === 'offline' ? 'offline'
      : state.backendStatus === 'busy' ? 'busy'
      : 'checking';
    const label = state.backendStatus === 'online' ? 'Backend online'
      : state.backendStatus === 'offline' ? 'Backend offline'
      : state.backendStatus === 'busy' ? 'Analyzing…'
      : 'Checking backend…';
    [dot, dotMobile].forEach((d) => { if (d) d.className = `status-dot ${cls}`; });
    if (text) text.textContent = label;
    refreshSettingsStatus();
  }

  /* ---------------- Upload view ---------------- */
  function renderUploadView() {
    const root = document.getElementById('upload-root');
    root.innerHTML = Upload.heroMarkup();
    injectIcons(root);
    Upload.bindEvents(root, updateAnalyzeButton);
    document.getElementById('analyze-btn').addEventListener('click', startAnalysis);
  }

  function updateAnalyzeButton() {
    const btn = document.getElementById('analyze-btn');
    if (!btn) return;
    btn.disabled = !(state.resumeFile && state.jobDescriptionFile);
  }

  /* ---------------- Analysis loading ---------------- */
  function renderStepList() {
    const list = document.getElementById('step-list');
    list.innerHTML = ANALYSIS_STEPS.map((label, i) => `
      <div class="step-item" data-step="${i}">
        <span class="step-marker">${i === 0 ? '<span class="spinner"></span>' : ''}</span>
        <span class="step-text">${label}</span>
      </div>
    `).join('');
    markStepActive(0);
  }

  function markStepActive(index) {
    document.querySelectorAll('.step-item').forEach((el, i) => {
      const marker = el.querySelector('.step-marker');
      el.classList.remove('active', 'done');
      if (i < index) {
        el.classList.add('done');
        marker.innerHTML = ICONS.check;
      } else if (i === index) {
        el.classList.add('active');
        marker.innerHTML = '<span class="spinner"></span>';
      } else {
        marker.innerHTML = '';
      }
    });
  }

  function startStepAnimation() {
    let i = 0;
    markStepActive(0);
    // Advance through steps on a plausible cadence; the real completion
    // event (API response) is what actually transitions the view.
    stepTimer = setInterval(() => {
      i += 1;
      if (i >= ANALYSIS_STEPS.length - 1) {
        markStepActive(ANALYSIS_STEPS.length - 1);
        clearInterval(stepTimer);
        return;
      }
      markStepActive(i);
    }, 3200);
  }

  function stopStepAnimation() {
    if (stepTimer) clearInterval(stepTimer);
  }

  async function startAnalysis() {
    if (!state.resumeFile || !state.jobDescriptionFile) return;
    state.isAnalyzing = true;
    state.backendStatus = 'busy';
    updateHealthUI();
    showView('analyzing');
    renderStepList();
    startStepAnimation();

    try {
      const data = await API.analyzeCandidate(state.resumeFile, state.jobDescriptionFile);
      state.analysis = data;
      state.isAnalyzing = false;
      pollHealth();
      document.querySelectorAll('.step-item').forEach((el) => el.classList.add('done'));
      document.querySelectorAll('.step-marker').forEach((m) => (m.innerHTML = ICONS.check));
      setTimeout(() => {
        stopStepAnimation();
        setNavEnabled(true);
        renderAllResultViews();
        showView('dashboard');
        showToast({ type: 'info', title: 'Analysis complete', message: 'Your dashboard is ready.' });
      }, 450);
    } catch (err) {
      stopStepAnimation();
      state.isAnalyzing = false;
      pollHealth();
      showView('upload');
      const message = err instanceof API.ApiError ? err.message : "We couldn't complete the analysis. Please try again.";
      showToast({ title: 'Analysis failed', message });
    }
  }

  /* ---------------- Result views ---------------- */
  function renderAllResultViews() {
    const analysis = state.analysis;
    if (!analysis) return;

    const dashboardRoot = document.getElementById('dashboard-root');
    dashboardRoot.innerHTML = Dashboard.render(analysis);
    injectIcons(dashboardRoot);
    Dashboard.animateDial(dashboardRoot);

    const gapRoot = document.getElementById('skill-gap-root');
    gapRoot.innerHTML = SkillGap.render(analysis);
    injectIcons(gapRoot);

    const interviewRoot = document.getElementById('interview-root');
    interviewRoot.innerHTML = Interview.render(analysis);
    injectIcons(interviewRoot);
    Interview.bindEvents(interviewRoot);

    const roadmapRoot = document.getElementById('roadmap-root');
    roadmapRoot.innerHTML = Roadmap.render(analysis);
    injectIcons(roadmapRoot);
  }

  function resetToUpload() {
    state.analysis = null;
    state.resumeFile = null;
    state.jobDescriptionFile = null;
    setNavEnabled(false);
    renderUploadView();
    showView('upload');
  }

  /* ---------------- Settings / About panel ---------------- */
  const FEATURE_LIST = [
    { icon: 'dashboard', label: 'Resume Analysis' },
    { icon: 'gap', label: 'Skill Gap Analysis' },
    { icon: 'target', label: 'Resume-JD Match Score' },
    { icon: 'interview', label: 'Interview Questions' },
    { icon: 'roadmap', label: 'Personalized Roadmap' },
  ];

  function settingsStatusMeta() {
    if (state.backendStatus === 'online') return { cls: 'online', label: 'Connected' };
    if (state.backendStatus === 'offline') return { cls: 'offline', label: 'Offline' };
    if (state.backendStatus === 'busy') return { cls: 'busy', label: 'Analyzing…' };
    return { cls: 'checking', label: 'Checking…' };
  }

  function renderSettingsStatusRow() {
    const status = settingsStatusMeta();
    return `
      <span class="status-dot ${status.cls}" id="settings-status-dot"></span>
      <span id="settings-status-text">${status.label}</span>
    `;
  }

  function openSettings() {
    if (document.getElementById('settings-overlay')) return;

    const overlay = document.createElement('div');
    overlay.className = 'modal-overlay';
    overlay.id = 'settings-overlay';
    overlay.innerHTML = `
      <div class="modal-panel card" role="dialog" aria-modal="true" aria-labelledby="settings-title">
        <div class="modal-header">
          <div class="brand" style="padding:0;">
            <div class="brand-mark"><span data-icon="logo"></span></div>
            <div>
              <span class="brand-name" id="settings-title">CareerCopilot AI</span>
              <span class="brand-tag">Settings &amp; About</span>
            </div>
          </div>
          <button class="btn-icon" id="settings-close" aria-label="Close settings">${ICONS.x}</button>
        </div>

        <p class="modal-desc">AI-powered resume and job description intelligence for smarter career preparation.</p>

        <div class="divider"></div>

        <div class="modal-section">
          <div class="stat-label">Backend Status</div>
          <div class="status-pill" style="width:fit-content;">
            ${renderSettingsStatusRow()}
          </div>
        </div>

        <div class="modal-section">
          <div class="stat-label">API</div>
          <p class="modal-fine-print">Connects to the CareerCopilot FastAPI backend for all analysis. No credentials are stored or exposed in this application.</p>
        </div>

        <div class="modal-section">
          <div class="stat-label">Features</div>
          <ul class="feature-list">
            ${FEATURE_LIST.map((f) => `
              <li><span class="feature-icon" data-icon="${f.icon}"></span><span>${f.label}</span></li>
            `).join('')}
          </ul>
        </div>

        <div class="divider"></div>

        <div class="modal-footer">
          <span class="cta-hint mono">Version 1.0</span>
          <button class="btn btn-secondary" id="settings-close-btn">Close</button>
        </div>
      </div>
    `;

    document.body.appendChild(overlay);
    injectIcons(overlay);

    const close = () => closeSettings();
    overlay.addEventListener('click', (e) => { if (e.target === overlay) close(); });
    overlay.querySelector('#settings-close').addEventListener('click', close);
    overlay.querySelector('#settings-close-btn').addEventListener('click', close);
    document.addEventListener('keydown', onSettingsKeydown);
  }

  function onSettingsKeydown(e) {
    if (e.key === 'Escape') closeSettings();
  }

  function closeSettings() {
    const overlay = document.getElementById('settings-overlay');
    if (overlay) overlay.remove();
    document.removeEventListener('keydown', onSettingsKeydown);
  }

  function refreshSettingsStatus() {
    const dot = document.getElementById('settings-status-dot');
    const text = document.getElementById('settings-status-text');
    if (!dot || !text) return;
    const status = settingsStatusMeta();
    dot.className = `status-dot ${status.cls}`;
    text.textContent = status.label;
  }

  /* ---------------- Navigation binding ---------------- */
  function bindNav() {
    document.querySelectorAll('.nav-item[data-view], .bottom-nav-item[data-view]').forEach((btn) => {
      btn.addEventListener('click', () => {
        if (btn.disabled) return;
        showView(btn.getAttribute('data-view'));
      });
    });

    document.getElementById('reanalyze-btn').addEventListener('click', resetToUpload);
    document.getElementById('settings-btn').addEventListener('click', openSettings);
  }

  /* ---------------- Init ---------------- */
  function init() {
    injectIcons();
    renderUploadView();
    bindNav();
    showView('upload');
    updateHealthUI();
    pollHealth();
    healthPollTimer = setInterval(pollHealth, 15000);
  }

  document.addEventListener('DOMContentLoaded', init);
})();