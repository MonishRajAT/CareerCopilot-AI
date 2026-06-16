from src.core.llm import get_llm_response

class MatchScoreEngine:
    def claculate_score(
        self,
        resume_summary,
        jd_summary
    ):
        prompt = f"""
You are an ATS and hiring expert.

Candidate Profile:
{resume_summary}

Job Description:
{jd_summary}

Evaluate the cadidate.

Return ONLY in this format:

Match Score: X/100

Strengths:
- point 1
- point 2

Weaknesses:
- point 1
- point 2

Reason:
Short explanantion.
"""
        return get_llm_response(prompt)