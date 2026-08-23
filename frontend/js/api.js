/* =========================================================
   CareerCopilot AI — API Client
   All network calls to the FastAPI backend live here.
   ========================================================= */

const API = (() => {
  const BASE_URL = 'http://127.0.0.1:8000';

  /**
   * Friendly, user-safe error messages keyed by HTTP status.
   * Never surface raw tracebacks or backend internals.
   */
  const STATUS_MESSAGES = {
    400: 'Please upload valid PDF files.',
    413: 'File size is too large. Maximum allowed size is 10 MB.',
    429: 'The AI service is temporarily busy. Please try again shortly.',
    500: "We couldn't complete the analysis. Please try again.",
    503: 'The AI service is temporarily unavailable. Please try again shortly.',
  };

  class ApiError extends Error {
    constructor(status, message) {
      super(message);
      this.name = 'ApiError';
      this.status = status;
    }
  }

  function messageForStatus(status, fallback) {
    return STATUS_MESSAGES[status] || fallback || 'Something went wrong. Please try again.';
  }

  /**
   * GET /api/v1/health
   * Returns true/false — used to drive the sidebar status indicator.
   */
  async function checkHealth(timeoutMs = 6000) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeoutMs);
    try {
      const res = await fetch(`${BASE_URL}/api/v1/health`, {
        method: 'GET',
        signal: controller.signal,
      });
      clearTimeout(timer);
      return res.ok;
    } catch (err) {
      clearTimeout(timer);
      return false;
    }
  }

  /**
   * POST /api/v1/analyze
   * Sends resume + job description PDFs as multipart/form-data.
   * Returns the `data` object from a successful response.
   * Throws ApiError with a safe, user-facing message on failure.
   */
  async function analyzeCandidate(resumeFile, jdFile, { signal } = {}) {
    const formData = new FormData();
    formData.append('resume', resumeFile);
    formData.append('job_description', jdFile);

    let res;
    try {
      res = await fetch(`${BASE_URL}/api/v1/analyze`, {
        method: 'POST',
        body: formData,
        signal,
      });
    } catch (err) {
      if (err.name === 'AbortError') throw err;
      throw new ApiError(0, 'Could not reach the CareerCopilot backend. Make sure it is running.');
    }

    let payload = null;
    try {
      payload = await res.json();
    } catch (_) {
      /* non-JSON response body — fall through to status-based message */
    }

    if (!res.ok) {
      const detail = payload && payload.detail;
      const detailMessage = typeof detail === 'string' ? detail : detail && detail.message;
      throw new ApiError(res.status, messageForStatus(res.status, detailMessage));
    }

    if (!payload || payload.status !== 'success' || !payload.data) {
      throw new ApiError(res.status, "We couldn't complete the analysis. Please try again.");
    }

    return payload.data;
  }

  return { checkHealth, analyzeCandidate, ApiError };
})();
