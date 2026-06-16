from src.analysis.resume_analyzer import ResumeAnalyzer
from src.analysis.jd_analyzer import JDAnalyzer
from src.analysis.skill_gap import SkillGapAnalyzer
from src.analysis.match_score import MatchScoreEngine
from src.generation.interview_generator import InterviewQuestiongenerator
from src.generation.roadmap_generator import RoadmapGenerator
from src.core.ingestion import create_vector_store

class CareerCopilot:
    def __init__(
            self,
            resume_path,
            jd_path
    ):
        self.resume_store = (
            create_vector_store(resume_path)
        )
        self.jd_store = (
            create_vector_store(jd_path)
        )
        self.resume_analyser = (
            ResumeAnalyzer(self.resume_store)
        )
        self.jd_analyser = (
            JDAnalyzer(self.jd_store)
        )
    
    def run_analysis(self):
        resume_skills = (
            self.resume_analyser.extract_skills()
        )
        jd_skills = (
            self.jd_analyser.extract_required_skills()
        )

        # Cache summaries
        resume_summary = (
            self.resume_analyser.summarize_candidate()
        )
        jd_summary = (
            self.jd_analyser.summarize_job()
        )

        gap_analysis = (
            SkillGapAnalyzer().analyze(
                resume_skills,
                jd_skills
            )
        )

        match_score = (
            MatchScoreEngine().claculate_score(
                resume_summary,
                jd_summary
            )
        )

        interview_questions = (
            InterviewQuestiongenerator().generate_questions(
                resume_summary,
                jd_summary
            )
        )

        roadmap = (
            RoadmapGenerator().generate_roadmap(
                gap_analysis
            )
        )

        return {
            "resume_skills": resume_skills,
            "jd_skills": jd_skills,
            "skill_gap": gap_analysis,
            "match_score": match_score,
            "interview_questions": interview_questions,
            "roadmap": roadmap
        }