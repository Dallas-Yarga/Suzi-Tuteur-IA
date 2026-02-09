// src/context/AuthContext.js
import React, { createContext, useState, useContext, useEffect } from 'react';
import AsyncStorage from '@react-native-async-storage/async-storage';
import api from '../api/axios';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null);
    const [isLoading, setIsLoading] = useState(true);
    const [isAuthenticated, setIsAuthenticated] = useState(false);

    // Vérifier si l'utilisateur est connecté au démarrage
    useEffect(() => {
        checkAuth();
    }, []);

    const checkAuth = async () => {
        try {
            const token = await AsyncStorage.getItem('token');
            if (token) {
                const response = await api.get('/students/me/');
                setUser(response.data);
                setIsAuthenticated(true);
            }
        } catch (error) {
            console.log('Auth check failed:', error);
            await AsyncStorage.removeItem('token');
        } finally {
            setIsLoading(false);
        }
    };

    const login = async (username, password) => {
        try {
            const response = await api.post('/auth/login/', { username, password });
            const { access } = response.data;

            await AsyncStorage.setItem('token', access);

            // Récupérer les données utilisateur
            const userResponse = await api.get('/students/me/');
            setUser(userResponse.data);
            setIsAuthenticated(true);

            return { success: true };
        } catch (error) {
            const message = error.response?.data?.detail || 'Erreur de connexion';
            return { success: false, error: message };
        }
    };

    const register = async (userData) => {
        try {
            await api.post('/students/', userData);
            // Connexion automatique après inscription
            return await login(userData.username, userData.password);
        } catch (error) {
            const message = error.response?.data?.username?.[0] ||
                error.response?.data?.error ||
                'Erreur lors de l\'inscription';
            return { success: false, error: message };
        }
    };

    const logout = async () => {
        await AsyncStorage.removeItem('token');
        setUser(null);
        setIsAuthenticated(false);
    };

    const updateUser = async () => {
        try {
            const response = await api.get('/students/me/');
            setUser(response.data);
        } catch (error) {
            console.error('Error updating user:', error);
        }
    };

    return (
        <AuthContext.Provider value={{
            user,
            isLoading,
            isAuthenticated,
            login,
            register,
            logout,
            updateUser,
        }}>
            {children}
        </AuthContext.Provider>
    );
};

export const useAuth = () => {
    const context = useContext(AuthContext);
    if (!context) {
        throw new Error('useAuth doit être utilisé dans un AuthProvider');
    }
    return context;
};
