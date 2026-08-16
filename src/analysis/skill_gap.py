from src.core.llm import get_llm_response

class SkillGapAnalyzer:
    def analyze(
        self,
        resume_skills,
        jd_skills
    ):

        prompt = f"""
Compare the resume skills and job description skills.

Resume Skills:
{resume_skills}

Job Description Skills:
{jd_skills}

Return ONLY these three sections:

1. Matching Skills
2. Missing Skills
3. Overall Suitability

Important:
- Do NOT provide learning recommendations, courses, resources, study plans, or roadmap suggestions here.
- Keep the analysis concise and focused on the actual skill gap.
"""

        return get_llm_response(prompt)
