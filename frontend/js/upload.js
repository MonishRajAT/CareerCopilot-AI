/* =========================================================
   CareerCopilot AI — Upload Experience
   ========================================================= */

const Upload = (() => {
  const MAX_SIZE = 10 * 1024 * 1024; // 10 MB, mirrors backend limit

  function formatSize(bytes) {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
  }

  function validate(file) {
    if (!file) return 'No file selected.';
    const isPdf = file.type === 'application/pdf' || file.name.toLowerCase().endsWith('.pdf');
    if (!isPdf) return 'Only PDF files are supported.';
    if (file.size === 0) return 'This file is empty.';
    if (file.size > MAX_SIZE) return 'File size is too large. Maximum allowed size is 10 MB.';
    return null;
  }

  function heroMarkup() {
    return `
      <div class="hero">
        <span class="hero-eyebrow">${ICONS.spark}AI-Powered Career Intelligence</span>
        <h1 class="hero-title">Turn your resume into your <span class="accent-text">career roadmap.</span></h1>
        <p class="hero-sub">CareerCopilot compares your resume against a job description, surfaces the skills you're missing, and builds a personalized preparation plan — powered by AI.</p>
      </div>

      <div class="upload-grid">
        ${zoneMarkup('resume', 'Resume', 'Drop your resume PDF here, or click to browse')}
        ${zoneMarkup('jd', 'Job Description', 'Drop the job description PDF here, or click to browse')}
      </div>

      <div class="cta-row">
        <button class="btn btn-primary btn-lg" id="analyze-btn" disabled>
          Analyze My Fit ${ICONS.arrowRight}
        </button>
      </div>
      <p class="cta-hint mono" style="text-align:center;">PDF files only · up to 10 MB each</p>
    `;
  }

  function emptyZoneInner(key, label, hint) {
    return `
      <div class="upload-label">${label}</div>
      <div class="upload-icon-wrap">${ICONS.upload}</div>
      <div class="upload-title">Upload ${label} PDF</div>
      <div class="upload-hint">${hint}</div>
      <input type="file" accept=".pdf,application/pdf" id="input-${key}" aria-label="Upload ${label} PDF" />
    `;
  }

  function zoneMarkup(key, label, hint) {
    return `
      <div class="upload-zone" id="zone-${key}" data-key="${key}">
        ${emptyZoneInner(key, label, hint)}
      </div>
    `;
  }

  function filledZoneInner(key, label, file) {
    return `
      <div class="upload-label">${label}</div>
      <div class="file-row">
        <div class="file-icon">${ICONS.file}</div>
        <div class="file-meta">
          <div class="file-name">${file.name}</div>
          <div class="file-size mono">${formatSize(file.size)}</div>
        </div>
        <button class="file-remove" id="remove-${key}" aria-label="Remove ${label} file">${ICONS.x}</button>
      </div>
    `;
  }

  function bindEvents(container, onStateChange) {
    ['resume', 'jd'].forEach((key) => {
      const zone = container.querySelector(`#zone-${key}`);
      const input = container.querySelector(`#input-${key}`);

      const applyFile = (file) => {
        const error = validate(file);
        if (error) {
          zone.classList.add('zone-error');
          zone.classList.remove('has-file');
          const existingErr = zone.querySelector('.upload-error-text');
          if (existingErr) existingErr.remove();
          const errEl = document.createElement('div');
          errEl.className = 'upload-error-text';
          errEl.innerHTML = `${ICONS.alert}<span>${error}</span>`;
          zone.appendChild(errEl);
          if (key === 'resume') state.resumeFile = null; else state.jobDescriptionFile = null;
          onStateChange();
          return;
        }
        zone.classList.remove('zone-error', 'drag-over');
        zone.classList.add('has-file');
        zone.innerHTML = filledZoneInner(key, key === 'resume' ? 'Resume' : 'Job Description', file);
        zone.querySelector(`#remove-${key}`).addEventListener('click', (e) => {
          e.stopPropagation();
          resetZone(key);
        });
        if (key === 'resume') state.resumeFile = file; else state.jobDescriptionFile = file;
        onStateChange();
      };

      const resetZone = (k) => {
        const z = container.querySelector(`#zone-${k}`);
        const zoneLabel = k === 'resume' ? 'Resume' : 'Job Description';
        const zoneHint = k === 'resume' ? 'Drop your resume PDF here, or click to browse' : 'Drop the job description PDF here, or click to browse';
        z.className = 'upload-zone';
        z.innerHTML = emptyZoneInner(k, zoneLabel, zoneHint);
        if (k === 'resume') state.resumeFile = null; else state.jobDescriptionFile = null;
        bindZone(k);
        onStateChange();
      };

      function bindZone(k) {
        const z = container.querySelector(`#zone-${k}`);
        const inp = container.querySelector(`#input-${k}`);
        inp.addEventListener('change', () => {
          if (inp.files && inp.files[0]) applyFile(inp.files[0]);
        });
        z.addEventListener('dragover', (e) => { e.preventDefault(); z.classList.add('drag-over'); });
        z.addEventListener('dragleave', () => z.classList.remove('drag-over'));
        z.addEventListener('drop', (e) => {
          e.preventDefault();
          z.classList.remove('drag-over');
          if (e.dataTransfer.files && e.dataTransfer.files[0]) applyFile(e.dataTransfer.files[0]);
        });
      }

      bindZone(key);
    });
  }

  return { heroMarkup, bindEvents, validate };
})();
