const axios = require('axios');

const LLM_SERVICE_URL = process.env.LLM_SERVICE_URL || 'http://localhost:8000';

const queryLLM = async (query) => {
    try {
        const response = await axios.post(`${LLM_SERVICE_URL}/chat`, { query });
        return response.data;
    } catch (error) {
        console.error('Error calling LLM service:', error.message);
        throw new Error('Failed to communicate with LLM service');
    }
};

module.exports = {
    queryLLM,
};
