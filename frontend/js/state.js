/* =========================================================
   CareerCopilot AI — App State
   Plain JS state object. No external state libraries.
   ========================================================= */

const state = {
  resumeFile: null,
  jobDescriptionFile: null,
  analysis: null,       // parsed analysis object once available
  currentView: 'upload', // 'upload' | 'dashboard' | 'skill-gap' | 'interview' | 'roadmap'
  isAnalyzing: false,
  backendStatus: 'checking', // 'checking' | 'online' | 'offline'
};
