from src.core.ingestion import create_vector_store
from src.analysis.resume_analyzer import ResumeAnalyzer
from src.analysis.jd_analyzer import JDAnalyzer
from src.analysis.skill_gap import SkillGapAnalyzer
from src.generation.roadmap_generator import RoadmapGenerator

resume_store = create_vector_store(
    "data/resumes/Keerthana_CloudDevops.pdf"
)
jd_store = create_vector_store(
    "data/jobs/JD_DUMMY.pdf"
)
resume_analyzer = ResumeAnalyzer(
    resume_store
)
jd_analyzer = JDAnalyzer(
    jd_store
)
resume_skills = (
    resume_analyzer.extract_skills()
)
jd_skills = (
    jd_analyzer.extract_required_skills()
)

gap_analyzer = SkillGapAnalyzer()
gap_analysis = gap_analyzer.analyze(
    resume_skills,
    jd_skills
)

roadmap_generator = RoadmapGenerator()
roadmap = roadmap_generator.generate_roadmap(
    gap_analysis
)

print(roadmap)