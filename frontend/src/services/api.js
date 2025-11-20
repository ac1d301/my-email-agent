import axios from 'axios';

// Get API URL from environment variable
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

// Create axios instance
const api = axios.create({
    baseURL: API_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

// Request interceptor
api.interceptors.request.use(
    (config) => {
        return config;
    },
    (error) => {
        return Promise.reject(error);
    }
);

// Response interceptor
api.interceptors.response.use(
    (response) => {
        return response;
    },
    (error) => {
        console.error('API Error:', error);
        return Promise.reject(error);
    }
);

// ==================== EMAIL / INBOX ENDPOINTS ====================

export const getEmails = async (category = null) => {
    const params = category ? { category } : {};
    const response = await api.get('/api/inbox/', { params });
    return response.data;
};

export const getEmailById = async (emailId) => {
    const response = await api.get(`/api/inbox/${emailId}`);
    return response.data;
};

export const processEmail = async (emailId) => {
    const response = await api.post(`/api/inbox/process/${emailId}`);
    return response.data;
};

export const processAllEmails = async () => {
    const response = await api.post('/api/inbox/process-all');
    return response.data;
};

// ==================== PROMPT ENDPOINTS ====================

export const getAllPrompts = async () => {
    const response = await api.get('/api/prompts/');
    return response.data;
};

export const getPrompt = async (promptType) => {
    const response = await api.get(`/api/prompts/${promptType}`);
    return response.data;
};

export const updatePrompt = async (promptType, promptText) => {
    const response = await api.put(`/api/prompts/${promptType}`, {
        prompt_text: promptText,
    });
    return response.data;
};

// ==================== AGENT ENDPOINTS ====================

export const chatWithAgent = async (query, emailId = null) => {
    const response = await api.post('/api/agent/chat', {
        query,
        email_id: emailId,
    });
    return response.data;
};

export const processEmailWithAgent = async (emailId) => {
    const response = await api.post(`/api/agent/process-email/${emailId}`);
    return response.data;
};

// ==================== DRAFT ENDPOINTS ====================

export const getAllDrafts = async () => {
    const response = await api.get('/api/drafts/');
    return response.data;
};

export const getDraft = async (draftId) => {
    const response = await api.get(`/api/drafts/${draftId}`);
    return response.data;
};

export const createDraft = async (draftData) => {
    const response = await api.post('/api/drafts/', draftData);
    return response.data;
};

export const updateDraft = async (draftId, draftData) => {
    const response = await api.put(`/api/drafts/${draftId}`, draftData);
    return response.data;
};

export const deleteDraft = async (draftId) => {
    const response = await api.delete(`/api/drafts/${draftId}`);
    return response.data;
};

// ==================== HEALTH CHECK ====================

export const checkHealth = async () => {
    try {
        const response = await api.get('/health');
        return response.data;
    } catch (error) {
        return { status: 'error' };
    }
};

export default api;
