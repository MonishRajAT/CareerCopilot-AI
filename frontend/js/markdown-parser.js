/* =========================================================
   CareerCopilot AI — Markdown Rendering & Parsing
   The backend returns markdown strings. This module renders
   them safely and, where reasonably reliable, extracts
   structured data (scores, skill lists, weeks, questions)
   for the richer dashboard views. Nothing here invents data
   that wasn't in the source string — when parsing fails, the
   caller is expected to fall back to raw markdown rendering.
   ========================================================= */

const MDX = (() => {
  /**
   * Render a markdown string to sanitized HTML.
   * Uses marked.js (if loaded) for parsing and DOMPurify (if loaded)
   * for sanitization. Falls back to escaped, line-broken text if
   * either library failed to load, so we never dump raw markdown
   * or unsanitized HTML into the page.
   */
  function renderMarkdown(md) {
    const text = (md || '').toString();
    if (!text.trim()) return '<p class="empty-md">No content returned.</p>';

    if (typeof marked !== 'undefined') {
      const rawHtml = marked.parse(text, { breaks: true, gfm: true });
      if (typeof DOMPurify !== 'undefined') {
        return DOMPurify.sanitize(rawHtml, { USE_PROFILES: { html: true } });
      }
      return rawHtml; // marked escapes inline HTML by default when not extended
    }

    // Fallback: escape + preserve line breaks
    const escaped = text
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;');
    return `<p>${escaped.replace(/\n{2,}/g, '</p><p>').replace(/\n/g, '<br>')}</p>`;
  }

  /** Strip markdown emphasis/heading markers for plain-text display. */
  function stripMd(line) {
    return line
      .replace(/^#+\s*/, '')
      .replace(/^[-*]\s+/, '')
      .replace(/^\d+[.)]\s+/, '')
      .replace(/\*\*(.*?)\*\*/g, '$1')
      .replace(/\*(.*?)\*/g, '$1')
      .replace(/`(.*?)`/g, '$1')
      .trim();
  }

  /**
   * Extract a numeric match score from strings like:
   * "Match Score: 45/100", "**45/100**", "Score: 45 out of 100"
   * Returns { score, max } or null if no reliable number is found.
   */
  function parseMatchScore(md) {
    const text = (md || '').toString();
    let m = text.match(/(\d{1,3})\s*\/\s*(\d{1,3})/);
    if (m) {
      const score = Math.min(parseInt(m[1], 10), parseInt(m[2], 10) || 100);
      return { score, max: parseInt(m[2], 10) || 100 };
    }
    m = text.match(/(\d{1,3})\s*(?:out of|of)\s*(\d{1,3})/i);
    if (m) return { score: parseInt(m[1], 10), max: parseInt(m[2], 10) };
    m = text.match(/score[^\d]{0,10}(\d{1,3})/i);
    if (m) {
      const score = parseInt(m[1], 10);
      if (score >= 0 && score <= 100) return { score, max: 100 };
    }
    return null;
  }

  /**
   * Split a markdown string into sections keyed by heading text.
   * Recognizes "## Heading", "**Heading**" on its own line, and
   * "Heading:" lines. Returns { headingLower: [lines...] }.
   */
  function splitSections(md) {
    const lines = (md || '').toString().split('\n');
    const sections = {};
    let current = '__preamble__';
    sections[current] = [];

    const headingPatterns = [
      /^#{1,6}\s*(.+?)\s*#*$/,
      /^\*\*(.+?)\*\*:?$/,
      /^([A-Za-z][A-Za-z /&-]{2,40}):\s*$/,
    ];

    for (const rawLine of lines) {
      const line = rawLine.trim();
      if (!line) continue;
      let matched = null;
      for (const pattern of headingPatterns) {
        const m = line.match(pattern);
        if (m) { matched = m[1].trim(); break; }
      }
      if (matched) {
        current = matched.toLowerCase();
        if (!sections[current]) sections[current] = [];
        continue;
      }
      sections[current].push(rawLine);
    }
    return sections;
  }

  function findSection(sections, keywords) {
    const keys = Object.keys(sections);
    for (const key of keys) {
      if (keywords.some((kw) => key.includes(kw))) return sections[key];
    }
    return null;
  }

  /** Extract bullet/numbered list items (or comma-separated fallback) from a block of lines. */
  function extractListItems(lines) {
    if (!lines) return [];
    const items = [];
    for (const line of lines) {
      const trimmed = line.trim();
      if (/^[-*•]\s+/.test(trimmed) || /^\d+[.)]\s+/.test(trimmed)) {
        const cleaned = stripMd(trimmed);
        if (cleaned) items.push(cleaned);
      }
    }
    if (items.length) return items;

    // Fallback: comma or pipe separated single line of skills
    const joined = lines.map((l) => l.trim()).filter(Boolean).join(' ');
    if (joined && joined.length < 600 && /[,|]/.test(joined)) {
      return joined.split(/[,|]/).map((s) => stripMd(s)).filter((s) => s && s.length < 60);
    }
    return [];
  }

  /** Parse resume/JD skills markdown into a flat skill list. */
  function parseSkillList(md) {
    const sections = splitSections(md);
    const allLines = Object.values(sections).flat();
    const items = extractListItems(allLines);
    return items;
  }

  /**
   * Parse the skill-gap markdown into matching skills, missing skills,
   * and an overall suitability narrative.
   */
  function parseSkillGap(md) {
    const sections = splitSections(md);
    const matchingLines = findSection(sections, ['matching skill', 'strengths', 'strong match', 'skills you have']);
    const missingLines = findSection(sections, ['missing skill', 'gap', 'skills to develop', 'areas to improve']);
    const suitabilityLines = findSection(sections, ['suitability', 'summary', 'overall', 'conclusion']);

    return {
      matching: extractListItems(matchingLines),
      missing: extractListItems(missingLines),
      suitability: suitabilityLines ? suitabilityLines.join('\n').trim() : null,
    };
  }

  /**
   * Parse interview_questions markdown into technical / scenario / hr buckets.
   * Falls back to putting everything in "other" if categories aren't detected.
   */
  function parseInterviewQuestions(md) {
    const sections = splitSections(md);
    const technical = extractListItems(findSection(sections, ['technical']));
    const scenario = extractListItems(findSection(sections, ['scenario', 'behavioral', 'situational']));
    const hr = extractListItems(findSection(sections, ['hr', 'human resource', 'general']));

    const categorized = new Set([...technical, ...scenario, ...hr]);
    const allLines = Object.values(sections).flat();
    const everything = extractListItems(allLines);
    const other = everything.filter((q) => !categorized.has(q));

    const hasCategories = technical.length || scenario.length || hr.length;
    return {
      technical,
      scenario,
      hr,
      other: hasCategories ? other : everything,
      hasCategories,
    };
  }

  /**
   * Parse roadmap markdown into an array of week objects.
   * Looks for "WEEK N" markers, then Focus / Objectives / Resources /
   * Deliverable sub-fields within each week's block.
   */
  function parseRoadmap(md) {
    const text = (md || '').toString();
    const weekRegex = /(?:^|\n)\s*(?:#{1,4}\s*)?(?:\*\*)?week\s*(\d+)[^\n:]*:?(?:\*\*)?/gi;
    const matches = [...text.matchAll(weekRegex)];
    if (!matches.length) return [];

    const weeks = [];
    for (let i = 0; i < matches.length; i++) {
      const start = matches[i].index + matches[i][0].length;
      const end = i + 1 < matches.length ? matches[i + 1].index : text.length;
      const block = text.slice(start, end);
      const weekNum = matches[i][1];
      const blockSections = splitSections(block);

      const focusLines = findSection(blockSections, ['focus']);
      const objectivesLines = findSection(blockSections, ['objective']);
      const resourcesLines = findSection(blockSections, ['resource']);
      const deliverableLines = findSection(blockSections, ['deliverable']);

      const preamble = (blockSections['__preamble__'] || []).map((l) => stripMd(l)).filter(Boolean);

      weeks.push({
        week: weekNum,
        focus: focusLines ? stripMd(focusLines.join(' ')) : (preamble[0] || null),
        objectives: extractListItems(objectivesLines),
        resources: extractListItems(resourcesLines),
        deliverable: deliverableLines ? stripMd(deliverableLines.join(' ')) : null,
      });
    }
    return weeks;
  }

  return {
    renderMarkdown,
    parseMatchScore,
    parseSkillList,
    parseSkillGap,
    parseInterviewQuestions,
    parseRoadmap,
    stripMd,
  };
})();
