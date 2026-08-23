/* =========================================================
   CareerCopilot AI — Interview Prep View
   ========================================================= */

const Interview = (() => {
  let parsed = null;
  let activeTab = 'technical';

  function escapeHtml(str) {
    return (str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function tabIcon(key) {
    return key === 'technical' ? ICONS.gap : key === 'scenario' ? ICONS.layers : key === 'hr' ? ICONS.interview : ICONS.spark;
  }

  function tabLabel(key) {
    return { technical: 'Technical', scenario: 'Scenario', hr: 'HR', other: 'General' }[key] || key;
  }

  function accordionList(questions) {
    if (!questions.length) {
      return `<div class="empty-state">${ICONS.alert}<p>No questions were generated for this category.</p></div>`;
    }
    return `<div class="accordion">${questions.map((q, i) => `
      <div class="accordion-item" data-index="${i}">
        <button class="accordion-header" aria-expanded="false">
          <span class="accordion-index mono">${String(i + 1).padStart(2, '0')}</span>
          <span class="accordion-q">${escapeHtml(q)}</span>
          <span class="accordion-chevron">${ICONS.chevronDown}</span>
        </button>
        <div class="accordion-body">
          <div class="accordion-body-inner">
            <span class="accordion-hint">Click to prep your answer, or copy it into your notes.</span>
            <button class="copy-btn" data-copy-text="${encodeURIComponent(q)}">${ICONS.copy}<span>Copy</span></button>
          </div>
        </div>
      </div>
    `).join('')}</div>`;
  }

  function render(analysis) {
    parsed = MDX.parseInterviewQuestions(analysis.interview_questions);

    const tabs = parsed.hasCategories
      ? ['technical', 'scenario', 'hr'].filter((k) => parsed[k].length || true)
      : ['other'];
    if (!parsed.hasCategories) activeTab = 'other';
    else if (!tabs.includes(activeTab)) activeTab = tabs[0];

    if (!parsed.technical.length && !parsed.scenario.length && !parsed.hr.length && !parsed.other.length) {
      return `<div class="card"><div class="md-content">${MDX.renderMarkdown(analysis.interview_questions)}</div></div>`;
    }

    return `
      <div class="tab-row" role="tablist">
        ${tabs.map((key) => `
          <button class="tab-btn" role="tab" data-tab="${key}" aria-selected="${key === activeTab}">
            ${tabIcon(key)}${tabLabel(key)}
            <span class="tab-count mono">${parsed[key].length}</span>
          </button>
        `).join('')}
      </div>
      <div id="interview-panel">${accordionList(parsed[activeTab])}</div>
    `;
  }

  function bindEvents(container) {
    container.querySelectorAll('.tab-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeTab = btn.getAttribute('data-tab');
        container.querySelectorAll('.tab-btn').forEach((b) => b.setAttribute('aria-selected', b === btn));
        container.querySelector('#interview-panel').innerHTML = accordionList(parsed[activeTab]);
        bindAccordion(container);
      });
    });
    bindAccordion(container);
  }

  function bindAccordion(container) {
    container.querySelectorAll('.accordion-header').forEach((header) => {
      header.addEventListener('click', () => {
        const item = header.closest('.accordion-item');
        const body = item.querySelector('.accordion-body');
        const open = item.classList.toggle('open');
        header.setAttribute('aria-expanded', String(open));
        body.style.maxHeight = open ? `${body.scrollHeight}px` : '';
      });
    });
    container.querySelectorAll('.copy-btn').forEach((btn) => {
      btn.addEventListener('click', async (e) => {
        e.stopPropagation();
        const text = decodeURIComponent(btn.getAttribute('data-copy-text'));
        try {
          await navigator.clipboard.writeText(text);
          btn.classList.add('copied');
          btn.querySelector('span').textContent = 'Copied';
          setTimeout(() => {
            btn.classList.remove('copied');
            btn.querySelector('span').textContent = 'Copy';
          }, 1600);
        } catch (_) {
          btn.querySelector('span').textContent = 'Press ⌘/Ctrl+C';
        }
      });
    });
  }

  return { render, bindEvents };
})();
