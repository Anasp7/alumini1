// API utility to handle base URL
// For local development, always use relative /api path
const API_BASE = '/api';

export const apiUrl = (path) => {
  // If path already includes /api, remove it
  let cleanPath = path.replace(/^\/api\//, '');
  // Remove leading slash
  cleanPath = cleanPath.replace(/^\//, '');
  return `${API_BASE}/${cleanPath}`;
};

export default apiUrl;
