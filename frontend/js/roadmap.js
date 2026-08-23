/* =========================================================
   CareerCopilot AI — Roadmap View
   ========================================================= */

const Roadmap = (() => {
  function escapeHtml(str) {
    return (str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function renderWeekCard(w) {
    return `
      <div class="timeline-node">
        <div class="timeline-week">Week ${escapeHtml(w.week)}</div>
        <div class="timeline-card">
          <div class="timeline-focus">${w.focus ? escapeHtml(w.focus) : 'Focus area not specified'}</div>

          ${w.objectives.length ? `
            <div class="timeline-section">
              <div class="timeline-section-label">Objectives</div>
              <ul class="timeline-list">${w.objectives.map((o) => `<li>${escapeHtml(o)}</li>`).join('')}</ul>
            </div>` : ''}

          ${w.resources.length ? `
            <div class="timeline-section">
              <div class="timeline-section-label">Resources</div>
              <ul class="timeline-list">${w.resources.map((r) => `<li>${escapeHtml(r)}</li>`).join('')}</ul>
            </div>` : ''}

          ${w.deliverable ? `
            <div class="timeline-section">
              <div class="timeline-section-label">Deliverable</div>
              <p style="font-size:13.5px;color:var(--text-secondary);">${escapeHtml(w.deliverable)}</p>
            </div>` : ''}
        </div>
      </div>
    `;
  }

  function render(analysis) {
    const weeks = MDX.parseRoadmap(analysis.roadmap);

    if (!weeks.length) {
      return `
        <div class="card">
          <div class="card-title">${ICONS.roadmap}Personalized Roadmap</div>
          <div class="md-content">${MDX.renderMarkdown(analysis.roadmap)}</div>
        </div>
      `;
    }

    return `<div class="timeline">${weeks.map(renderWeekCard).join('')}</div>`;
  }

  return { render };
})();
