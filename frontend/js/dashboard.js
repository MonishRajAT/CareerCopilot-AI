/* =========================================================
   CareerCopilot AI — Dashboard View
   ========================================================= */

const Dashboard = (() => {
  function statusForScore(pct) {
    if (pct >= 70) return { cls: 'strong', label: 'Strong match' };
    if (pct >= 40) return { cls: 'moderate', label: 'Moderate match' };
    return { cls: 'weak', label: 'Needs work' };
  }

  function renderDial(scoreInfo) {
    const size = 200;
    const r = 84;
    const circumference = 2 * Math.PI * r;

    if (!scoreInfo) {
      return `
        <div class="dial-wrap">
          <svg viewBox="0 0 ${size} ${size}">
            <circle class="dial-track" cx="${size/2}" cy="${size/2}" r="${r}" />
          </svg>
          <div class="dial-readout">
            <div class="dial-score mono">—</div>
            <div class="dial-max">score unavailable</div>
          </div>
        </div>
        <p class="dial-desc">The analysis didn't return a numeric score. See the full match summary below.</p>
      `;
    }

    const pct = Math.max(0, Math.min(100, (scoreInfo.score / scoreInfo.max) * 100));
    const offset = circumference * (1 - pct / 100);
    const status = statusForScore(pct);

    return `
      <div class="dial-wrap">
        <svg viewBox="0 0 ${size} ${size}">
          <defs>
            <linearGradient id="dialGradient" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stop-color="var(--primary)"/>
              <stop offset="100%" stop-color="var(--accent)"/>
            </linearGradient>
          </defs>
          <circle class="dial-track" cx="${size/2}" cy="${size/2}" r="${r}" />
          <circle class="dial-fill" cx="${size/2}" cy="${size/2}" r="${r}"
            stroke-dasharray="${circumference}" stroke-dashoffset="${circumference}"
            transform="rotate(-90 ${size/2} ${size/2})" data-target-offset="${offset}" />
        </svg>
        <div class="dial-readout">
          <div class="dial-score mono">${scoreInfo.score}</div>
          <div class="dial-max">/ ${scoreInfo.max}</div>
        </div>
      </div>
      <div class="dial-status ${status.cls}">${status.label}</div>
      <p class="dial-desc">Based on how closely your resume's skills and experience align with this job description.</p>
    `;
  }

  function animateDial(container) {
    requestAnimationFrame(() => {
      const fill = container.querySelector('.dial-fill');
      if (!fill) return;
      const target = fill.getAttribute('data-target-offset');
      requestAnimationFrame(() => { fill.style.strokeDashoffset = target; });
    });
  }

  function render(analysis) {
    const scoreInfo = MDX.parseMatchScore(analysis.match_score);
    const gap = MDX.parseSkillGap(analysis.skill_gap);
    const resumeSkills = MDX.parseSkillList(analysis.resume_skills);
    const jdSkills = MDX.parseSkillList(analysis.jd_skills);

    const matchingCount = gap.matching.length;
    const missingCount = gap.missing.length;

    const html = `
      <div class="stat-row">
        <div class="stat-card">
          <div class="stat-label">Skills matched</div>
          <div class="stat-value">${matchingCount || '—'}</div>
          <div class="stat-sub">Present in both your resume and the role</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Skill gaps</div>
          <div class="stat-value">${missingCount || '—'}</div>
          <div class="stat-sub">Called for by the role, not yet on your resume</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">Resume skills found</div>
          <div class="stat-value">${resumeSkills.length || jdSkills.length ? resumeSkills.length : '—'}</div>
          <div class="stat-sub">Extracted from your uploaded resume</div>
        </div>
      </div>

      <div class="dashboard-grid">
        <div class="dial-card">
          <div class="card-title" style="justify-content:center;">${ICONS.target}Resume–JD Match</div>
          ${renderDial(scoreInfo)}
        </div>

        <div class="section-gap">
          <div class="card section-gap">
            <div class="card-title">${ICONS.layers}Overall Suitability</div>
            <div class="md-content">
              ${gap.suitability ? MDX.renderMarkdown(gap.suitability) : MDX.renderMarkdown(analysis.skill_gap)}
            </div>
          </div>

          <div class="card">
            <div class="card-title">${ICONS.gap}Quick Skill Snapshot</div>
            <div class="compare-grid">
              <div>
                <div class="compare-head candidate"><span class="dot"></span><span class="compare-head-label">Matching</span></div>
                ${gap.matching.length
                  ? `<div class="chip-group">${gap.matching.slice(0, 10).map((s, i) => `<span class="chip chip-match" style="animation-delay:${i * 0.03}s">${ICONS.check}${escapeHtml(s)}</span>`).join('')}</div>`
                  : `<p class="stat-sub">No matching skills were listed.</p>`}
              </div>
              <div>
                <div class="compare-head role"><span class="dot"></span><span class="compare-head-label">Missing</span></div>
                ${gap.missing.length
                  ? `<div class="chip-group">${gap.missing.slice(0, 10).map((s, i) => `<span class="chip chip-missing" style="animation-delay:${i * 0.03}s">${ICONS.x}${escapeHtml(s)}</span>`).join('')}</div>`
                  : `<p class="stat-sub">No missing skills were listed.</p>`}
              </div>
            </div>
          </div>
        </div>
      </div>
    `;

    return html;
  }

  function escapeHtml(str) {
    return (str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  return { render, animateDial };
})();
