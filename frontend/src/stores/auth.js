import { defineStore } from 'pinia';
import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:3000/api',
    headers: { 'Content-Type': 'application/json' }
});

export const useAuthStore = defineStore('auth', {
    state: () => ({
        user: JSON.parse(localStorage.getItem('user')) || null,
        token: localStorage.getItem('token') || null,
    }),
    getters: {
        isAuthenticated: (state) => !!state.token
    },
    actions: {
        async login(username, password) {
            try {
                const response = await api.post('/auth/login', { username, password });
                if (response.data.status === 'success') {
                    this.token = response.data.token;
                    this.user = response.data.user;
                    localStorage.setItem('token', this.token);
                    localStorage.setItem('user', JSON.stringify(this.user));
                    return true;
                }
            } catch (error) {
                throw error.response?.data?.message || 'Login failed';
            }
        },
        async register(userData) {
            try {
                const response = await api.post('/auth/register', userData);
                return response.data;
            } catch (error) {
                throw error.response?.data?.message || 'Registration failed';
            }
        },
        logout() {
            this.token = null;
            this.user = null;
            localStorage.removeItem('token');
            localStorage.removeItem('user');
        }
    }
});