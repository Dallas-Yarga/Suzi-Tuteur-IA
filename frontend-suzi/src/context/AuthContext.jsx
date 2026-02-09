import { createContext, useContext, useState, useEffect } from 'react';
import api from '../api/axios';

const AuthContext = createContext();

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const checkAuth = async () => {
            try {
                const token = localStorage.getItem('token');
                if (token) {
                    try {
                        // Endpoint pour récupérer le profil
                        const response = await api.get('/students/me/');
                        setUser(response.data);
                    } catch (error) {
                        console.error("Auth check failed", error);
                        localStorage.removeItem('token');
                    }
                }
            } catch (storageError) {
                console.error("Storage access error", storageError);
            } finally {
                setLoading(false);
            }
        };
        checkAuth();
    }, []);

    const login = async (username, password) => {
        try {
            // Clear old token before new login request to avoid 401 loop
            localStorage.removeItem('token');

            const response = await api.post('/auth/login/', { username, password });
            const { access } = response.data;

            if (access) {
                localStorage.setItem('token', access);
                // Charger user data
                const userResponse = await api.get('/students/me/');
                setUser(userResponse.data);
                return true;
            }
        } catch (error) {
            console.error("Login failed", error);
            throw error;
        }
    };

    const register = async (userData) => {
        try {
            localStorage.removeItem('token'); // Clear token
            await api.post('/students/', userData);
            return true;
        } catch (error) {
            console.error("Register failed", error);
            throw error;
        }
    };

    const logout = () => {
        localStorage.removeItem('token');
        setUser(null);
        window.location.href = '/login';
    };

    const updateUser = (data) => {
        setUser(prev => ({ ...prev, ...data }));
    };

    return (
        <AuthContext.Provider value={{ user, login, register, logout, updateUser, loading }}>
            {loading ? (
                <div className="flex flex-col items-center justify-center h-screen bg-slate-950 text-white gap-4">
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
                    <div className="text-slate-400 font-medium text-sm animate-pulse">Chargement de Suzi...</div>
                </div>
            ) : (
                children
            )}
        </AuthContext.Provider>
    );
};

export const useAuth = () => useContext(AuthContext);
