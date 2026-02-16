import axios from 'axios';

const API_URL = 'http://localhost:8000/analyze';

export const fetchAnalysis = async () => {
  try {
    const response = await axios.get(API_URL);
    return response.data;
  } catch (error) {
    console.warn('API call failed, falling back to mock data:', error);
    return null; // Signals the app to use mock data
  }
};
