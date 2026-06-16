from src.core.ingestion import create_vector_store
from src.analysis.resume_analyzer import ResumeAnalyzer
from src.analysis.jd_analyzer import JDAnalyzer
from src.analysis.skill_gap import SkillGapAnalyzer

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

analyzer = SkillGapAnalyzer()

result = analyzer.analyze(
    resume_skills,
    jd_skills
)
print(result)