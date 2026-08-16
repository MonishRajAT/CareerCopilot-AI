import html
import re
from src.core.llm import get_llm_response

class RoadmapGenerator:
    def generate_roadmap(
        self,
        skill_gap_analysis
    ):
        prompt = f"""
You are a practical career mentor.

Create a personalized 30-day learning roadmap using ONLY the missing skills from this skill gap analysis:

{skill_gap_analysis}

Return ONLY the following four weekly sections. Do not add an introduction, conclusion, extra sections, or unrelated information.

WEEK 1
Focus: <one short focus area>
Objectives:
- <objective 1>
- <objective 2>
Resources:
- <resource 1>
- <resource 2>
Deliverable:
- <one practical deliverable>

WEEK 2
Focus: <one short focus area>
Objectives:
- <objective 1>
- <objective 2>
Resources:
- <resource 1>
- <resource 2>
Deliverable:
- <one practical deliverable>

WEEK 3
Focus: <one short focus area>
Objectives:
- <objective 1>
- <objective 2>
Resources:
- <resource 1>
- <resource 2>
Deliverable:
- <one practical deliverable>

WEEK 4
Focus: <one short focus area>
Objectives:
- <objective 1>
- <objective 2>
Resources:
- <resource 1>
- <resource 2>
Deliverable:
- <one practical deliverable>

Formatting rules:
- Plain text/Markdown only.
- Never output HTML tags such as <br>, <div>, or <p>.
- Never output code fences.
- Never mention this prompt or the formatting rules.
- Keep resources specific and realistic.
- Do not invent certifications, projects, or unrelated skills.
"""

        return self._clean_roadmap(get_llm_response(prompt))

    @staticmethod
    def _clean_roadmap(text: str) -> str:
        """Normalize common LLM formatting artifacts before the UI renders the roadmap."""
        if not text:
            return ""

        text = html.unescape(text)
        text = re.sub(r"<br\s*/?>", "\n", text, flags=re.IGNORECASE)
        text = re.sub(r"</?(?:div|p|span|table|tr|td|th|ul|ol|li)[^>]*>", "", text, flags=re.IGNORECASE)
        text = text.replace("```markdown", "").replace("```text", "").replace("```", "")

        lines = []
        for raw_line in text.splitlines():
            line = re.sub(r"[ \t]+", " ", raw_line).strip()
            if not line:
                if lines and lines[-1] != "":
                    lines.append("")
                continue
            lines.append(line)

        # Normalize week headings so the UI can reliably split the response.
        cleaned = "\n".join(lines).strip()
        cleaned = re.sub(r"(?im)^#+\s*WEEK\s*([1-4])\s*:?[ \t]*$", r"WEEK \1", cleaned)
        cleaned = re.sub(r"(?im)^WEEK\s*([1-4])\s*:?\s*$", r"WEEK \1", cleaned)

        return cleaned
