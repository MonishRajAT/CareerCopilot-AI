import os
import shutil
import tempfile
from fastapi import APIRouter, File, HTTPException, UploadFile
from backend.schemas import AnalysisResponse

router = APIRouter(
    prefix="/api/v1",
    tags=["Analysis"],
)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

async def save_upload_file(
    upload_file: UploadFile,
    destination: str,
):
    with open(destination, "wb") as buffer:
        shutil.copyfileobj(
            upload_file.file,
            buffer,
        )

    file_size = os.path.getsize(destination)

    if file_size == 0:
        raise HTTPException(
            status_code=400,
            detail=f"{upload_file.filename} is empty.",
        )

    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail=f"{upload_file.filename} exceeds the 10 MB limit.",
        )


@router.post(
    "/analyze",
    response_model=AnalysisResponse,
)
async def analyze_candidate(
    resume: UploadFile = File(...),
    job_description: UploadFile = File(...),
):
    # Validate file types
    if not resume.filename or not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Resume must be a PDF file.",
        )

    if (
        not job_description.filename
        or not job_description.filename.lower().endswith(".pdf")
    ):
        raise HTTPException(
            status_code=400,
            detail="Job description must be a PDF file.",
        )

    temp_dir = tempfile.mkdtemp(
        prefix="careercopilot_"
    )

    resume_path = os.path.join(
        temp_dir,
        "resume.pdf",
    )

    jd_path = os.path.join(
        temp_dir,
        "job_description.pdf",
    )

    try:
        # Save uploaded files
        await save_upload_file(
            resume,
            resume_path,
        )

        await save_upload_file(
            job_description,
            jd_path,
        )

        # Existing AI engine — unchanged
        from src.services.career_copilot import CareerCopilot
        copilot = CareerCopilot(
            resume_path,
            jd_path,
        )

        results = copilot.run_analysis()

        return {
            "status": "success",
            "message": "Candidate analysis completed successfully.",
            "data": results,
        }

    except HTTPException:
        raise

    except Exception as exc:
        error_name = type(exc).__name__
        error_message = str(exc)

        # AI provider rate limit
        if (
            "rate limit" in error_message.lower()
            or "429" in error_message
            or error_name == "RateLimitError"
        ):
            raise HTTPException(
                status_code=429,
                detail={
                    "code": "AI_RATE_LIMITED",
                    "message": (
                        "The AI service is temporarily busy. "
                        "Please try again shortly."
                    ),
                },
            )

        # AI provider availability problems
        if any(
            keyword in error_message.lower()
            for keyword in [
                "temporarily unavailable",
                "unable to connect",
                "connection error",
                "timeout",
            ]
        ):
            raise HTTPException(
                status_code=503,
                detail={
                    "code": "AI_SERVICE_UNAVAILABLE",
                    "message": (
                        "The AI service is temporarily unavailable. "
                        "Please try again shortly."
                    ),
                },
            )

        # Unexpected server-side failure
        print(
            f"[ERROR] Analysis failed: "
            f"{error_name}: {error_message}"
        )

        raise HTTPException(
            status_code=500,
            detail={
                "code": "ANALYSIS_FAILED",
                "message": (
                    "We couldn't complete the analysis. "
                    "Please try again."
                ),
            },
        )

    finally:
        shutil.rmtree(
            temp_dir,
            ignore_errors=True,
        )

        await resume.close()
        await job_description.close()