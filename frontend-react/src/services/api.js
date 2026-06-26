import axios from 'axios';

const API_BASE_URL = 'http://localhost:3000';

export const loginAPI = async (username, password) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/auth/login`, { username, password });
    if (response.data.access_token) {
      localStorage.setItem('smarthire_token', response.data.access_token);
    }
    return response.data;
  } catch (error) {
    console.error('Login Error:', error);
    throw new Error('Invalid credentials');
  }
};

export const askQuestion = async (question) => {
  try {
    const token = localStorage.getItem('smarthire_token');
    const response = await axios.post(`${API_BASE_URL}/chat/ask`, 
      { question },
      { headers: { Authorization: `Bearer ${token}` } }
    );
    return response.data;
  } catch (error) {
    console.error('API Error:', error);
    throw new Error('Failed to fetch response. Make sure the backend is running.');
  }
};

export const logoutAPI = () => {
  localStorage.removeItem('smarthire_token');
};
