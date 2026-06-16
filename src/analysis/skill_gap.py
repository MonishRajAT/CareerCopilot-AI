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

Provide:

1. Matching Skills
2. Missing Skills
3. Learning Recommendations
4. Overall Suitability
"""

        return get_llm_response(prompt)