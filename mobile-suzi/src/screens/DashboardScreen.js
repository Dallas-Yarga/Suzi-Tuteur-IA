// src/screens/DashboardScreen.js
import React, { useEffect, useState } from 'react';
import {
    View,
    Text,
    StyleSheet,
    ScrollView,
    TouchableOpacity,
    RefreshControl,
} from 'react-native';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';

const DashboardScreen = ({ navigation }) => {
    const { user, logout, updateUser } = useAuth();
    const [refreshing, setRefreshing] = useState(false);

    const onRefresh = async () => {
        setRefreshing(true);
        await updateUser();
        setRefreshing(false);
    };

    return (
        <ScrollView
            style={styles.container}
            refreshControl={
                <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor="#3b82f6" />
            }
        >
            {/* Welcome Header */}
            <View style={styles.welcomeCard}>
                <Text style={styles.welcomeEmoji}>👋</Text>
                <Text style={styles.welcomeTitle}>Bonjour, {user?.username} !</Text>
                <Text style={styles.welcomeSubtitle}>Prêt à apprendre aujourd'hui ?</Text>
                <View style={styles.levelBadge}>
                    <Text style={styles.levelText}>{user?.classe_actuelle || 'CE2'}</Text>
                </View>
            </View>

            {/* Stats Grid */}
            <View style={styles.statsGrid}>
                <View style={styles.statCard}>
                    <Text style={styles.statEmoji}>🔥</Text>
                    <Text style={styles.statValue}>{user?.streak_days || 0}</Text>
                    <Text style={styles.statLabel}>Jours de série</Text>
                </View>
                <View style={styles.statCard}>
                    <Text style={styles.statEmoji}>⭐</Text>
                    <Text style={styles.statValue}>{user?.points || 0}</Text>
                    <Text style={styles.statLabel}>Points</Text>
                </View>
            </View>

            {/* Quick Actions */}
            <Text style={styles.sectionTitle}>Actions Rapides</Text>

            <TouchableOpacity
                style={styles.actionCard}
                onPress={() => navigation.navigate('Exercises')}
            >
                <View style={styles.actionIcon}>
                    <Text style={styles.actionEmoji}>📝</Text>
                </View>
                <View style={styles.actionContent}>
                    <Text style={styles.actionTitle}>Exercices</Text>
                    <Text style={styles.actionSubtitle}>Maths & Français - Tous niveaux</Text>
                </View>
                <Text style={styles.actionArrow}>→</Text>
            </TouchableOpacity>

            <TouchableOpacity
                style={styles.actionCard}
                onPress={() => navigation.navigate('Lessons')}
            >
                <View style={styles.actionIcon}>
                    <Text style={styles.actionEmoji}>📚</Text>
                </View>
                <View style={styles.actionContent}>
                    <Text style={styles.actionTitle}>Mes Leçons</Text>
                    <Text style={styles.actionSubtitle}>Curriculum complet</Text>
                </View>
                <Text style={styles.actionArrow}>→</Text>
            </TouchableOpacity>

            <TouchableOpacity
                style={[styles.actionCard, styles.offlineCard]}
                onPress={() => navigation.navigate('Exercises', { offline: true })}
            >
                <View style={[styles.actionIcon, styles.offlineIcon]}>
                    <Text style={styles.actionEmoji}>📴</Text>
                </View>
                <View style={styles.actionContent}>
                    <Text style={styles.actionTitle}>Mode Hors Ligne</Text>
                    <Text style={styles.actionSubtitle}>Exercices sans connexion</Text>
                </View>
                <Text style={styles.actionArrow}>→</Text>
            </TouchableOpacity>

            {/* Logout */}
            <TouchableOpacity style={styles.logoutButton} onPress={logout}>
                <Text style={styles.logoutText}>Se déconnecter</Text>
            </TouchableOpacity>
        </ScrollView>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#0f172a',
        padding: 16,
    },
    welcomeCard: {
        backgroundColor: '#3b82f6',
        borderRadius: 20,
        padding: 24,
        alignItems: 'center',
        marginBottom: 24,
    },
    welcomeEmoji: {
        fontSize: 40,
        marginBottom: 12,
    },
    welcomeTitle: {
        fontSize: 24,
        fontWeight: 'bold',
        color: '#fff',
        marginBottom: 4,
    },
    welcomeSubtitle: {
        fontSize: 16,
        color: '#bfdbfe',
        marginBottom: 16,
    },
    levelBadge: {
        backgroundColor: 'rgba(255,255,255,0.2)',
        paddingHorizontal: 16,
        paddingVertical: 8,
        borderRadius: 20,
    },
    levelText: {
        color: '#fff',
        fontWeight: '600',
    },
    statsGrid: {
        flexDirection: 'row',
        gap: 12,
        marginBottom: 24,
    },
    statCard: {
        flex: 1,
        backgroundColor: '#1e293b',
        borderRadius: 16,
        padding: 20,
        alignItems: 'center',
        borderWidth: 1,
        borderColor: '#334155',
    },
    statEmoji: {
        fontSize: 28,
        marginBottom: 8,
    },
    statValue: {
        fontSize: 28,
        fontWeight: 'bold',
        color: '#fff',
    },
    statLabel: {
        fontSize: 12,
        color: '#94a3b8',
        marginTop: 4,
    },
    sectionTitle: {
        fontSize: 18,
        fontWeight: '600',
        color: '#fff',
        marginBottom: 16,
    },
    actionCard: {
        backgroundColor: '#1e293b',
        borderRadius: 16,
        padding: 16,
        flexDirection: 'row',
        alignItems: 'center',
        marginBottom: 12,
        borderWidth: 1,
        borderColor: '#334155',
    },
    offlineCard: {
        borderColor: '#22c55e',
        backgroundColor: 'rgba(34, 197, 94, 0.1)',
    },
    actionIcon: {
        width: 48,
        height: 48,
        backgroundColor: '#334155',
        borderRadius: 12,
        justifyContent: 'center',
        alignItems: 'center',
        marginRight: 16,
    },
    offlineIcon: {
        backgroundColor: 'rgba(34, 197, 94, 0.2)',
    },
    actionEmoji: {
        fontSize: 24,
    },
    actionContent: {
        flex: 1,
    },
    actionTitle: {
        fontSize: 16,
        fontWeight: '600',
        color: '#fff',
        marginBottom: 2,
    },
    actionSubtitle: {
        fontSize: 13,
        color: '#94a3b8',
    },
    actionArrow: {
        fontSize: 20,
        color: '#94a3b8',
    },
    logoutButton: {
        backgroundColor: '#ef4444',
        borderRadius: 12,
        padding: 16,
        alignItems: 'center',
        marginTop: 24,
        marginBottom: 40,
    },
    logoutText: {
        color: '#fff',
        fontWeight: '600',
        fontSize: 16,
    },
});

export default DashboardScreen;
