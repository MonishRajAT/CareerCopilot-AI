from src.core.ingestion import create_vector_store
from src.analysis.resume_analyzer import ResumeAnalyzer
from src.analysis.jd_analyzer import JDAnalyzer
from src.generation.interview_generator import InterviewQuestiongenerator

resume_store = create_vector_store(
    "data/resumes/Keerthana_CloudDevops.pdf"
)
jd_store = create_vector_store(
    "data/jobs/JD_DUMMY.pdf"
)
resume_analyser = ResumeAnalyzer(
    resume_store
)
jd_analyser = JDAnalyzer(
    jd_store
)
resume_summary = (
    resume_analyser.summarize_candidate()
)
jd_summary = (
    jd_analyser.summarize_job()
)
generator = InterviewQuestiongenerator()

questions = (
    generator.generate_questions(
        resume_summary,
        jd_summary
    )
)
print(questions)