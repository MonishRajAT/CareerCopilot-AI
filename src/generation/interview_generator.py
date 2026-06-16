from src.core.llm import get_llm_response

class InterviewQuestiongenerator:
    def generate_questions(
        self,
        resume_summary,
        jd_summary
    ):
        prompt = f"""
You are a senior technical interviewer.

Candidate Profile:
{resume_summary}

Job Description:
{jd_summary}

Generate interview questions using EXACTLY these headings:

TECHNICAL QUESTIONS

1.
2.
3.
4.
5.
6.
7.
8.
9.
10.

SCENARIO QUESTIONS

1.
2.
3.
4.
5.

HR QUESTIONS

1.
2.
3.
4.
5.
"""
        return get_llm_response(prompt)