/* =========================================================
   CareerCopilot AI — Skill Gap View
   ========================================================= */

const SkillGap = (() => {
  function escapeHtml(str) {
    return (str || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function chipGroup(items, kind) {
    if (!items.length) {
      return `<div class="empty-state">${ICONS.alert}<p>No ${kind === 'chip-match' ? 'matching' : 'missing'} skills were detected in the analysis.</p></div>`;
    }
    const icon = kind === 'chip-match' ? ICONS.check : ICONS.x;
    return `<div class="chip-group">${items.map((s, i) =>
      `<span class="chip ${kind}" style="animation-delay:${i * 0.02}s">${icon}${escapeHtml(s)}</span>`
    ).join('')}</div>`;
  }

  function render(analysis) {
    const gap = MDX.parseSkillGap(analysis.skill_gap);
    const resumeSkills = MDX.parseSkillList(analysis.resume_skills);
    const jdSkills = MDX.parseSkillList(analysis.jd_skills);

    return `
      <div class="card section-gap">
        <div class="card-title">${ICONS.check}Matching Skills</div>
        ${chipGroup(gap.matching, 'chip-match')}
      </div>

      <div class="card section-gap">
        <div class="card-title">${ICONS.x}Missing Skills</div>
        ${chipGroup(gap.missing, 'chip-missing')}
      </div>

      <div class="card section-gap">
        <div class="card-title">${ICONS.layers}Overall Suitability</div>
        <div class="md-content">${MDX.renderMarkdown(gap.suitability || analysis.skill_gap)}</div>
      </div>

      <div class="divider"></div>

      <div class="compare-grid">
        <div class="card">
          <div class="compare-head candidate"><span class="dot"></span><span class="compare-head-label">Candidate profile</span></div>
          <div class="card-title" style="margin-top:2px;">Resume Skills</div>
          ${resumeSkills.length
            ? `<div class="chip-group">${resumeSkills.map((s) => `<span class="chip">${escapeHtml(s)}</span>`).join('')}</div>`
            : `<div class="md-content">${MDX.renderMarkdown(analysis.resume_skills)}</div>`}
        </div>
        <div class="card">
          <div class="compare-head role"><span class="dot"></span><span class="compare-head-label">Target role</span></div>
          <div class="card-title" style="margin-top:2px;">Job Description Skills</div>
          ${jdSkills.length
            ? `<div class="chip-group">${jdSkills.map((s) => `<span class="chip">${escapeHtml(s)}</span>`).join('')}</div>`
            : `<div class="md-content">${MDX.renderMarkdown(analysis.jd_skills)}</div>`}
        </div>
      </div>
    `;
  }

  return { render };
})();
