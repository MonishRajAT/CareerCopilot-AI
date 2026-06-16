from src.core.llm import get_llm_response

class RoadmapGenerator:
    def generate_roadmap(
        self,
        skill_gap_analysis
    ):
        prompt = f"""
You are a career mentor.

Based on the following skill gap analysis:
{skill_gap_analysis}

Create a structured 30-day learning roadmap.

Return:

Week 1:
Objectives
Resources

Week 2:
Objectives
Resources

Week 3:
Objectives
Resources

Week 4:
Objectives
Resources

Keep recommendations practical and job-focused.
"""

        return get_llm_response(prompt)