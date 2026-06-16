from src.services.career_copilot import CareerCopilot

copilot = CareerCopilot(
    resume_path="data/resumes/Keerthana_CloudDevops.pdf",
    jd_path="data/jobs/JD_DUMMY.pdf"
)

results = copilot.run_analysis()

for key, value in results.items():
    print("\n" + "=" * 60)
    print(key.upper())
    print("=" * 60)
    print(value)