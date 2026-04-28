import axios from 'axios';

const API_URL = 'http://localhost:3001/api';

export const sendMessage = async (query) => {
    try {
        const response = await axios.post(`${API_URL}/chat`, { query });
        return response.data;
    } catch (error) {
        console.error('Error sending message:', error);
        throw error;
    }
};
