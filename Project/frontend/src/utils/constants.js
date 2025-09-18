const API = import.meta.env.VITE_BACKEND_URL || 'http://localhost:5000';
export const user = API + '/user'
export const post = API + '/post'