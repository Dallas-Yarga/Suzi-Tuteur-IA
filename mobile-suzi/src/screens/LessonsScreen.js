// src/screens/LessonsScreen.js
import React, { useState, useEffect } from 'react';
import {
    View,
    Text,
    StyleSheet,
    ScrollView,
    TouchableOpacity,
    ActivityIndicator,
} from 'react-native';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';

const LessonsScreen = () => {
    const { user } = useAuth();
    const [curriculum, setCurriculum] = useState([]);
    const [isLoading, setIsLoading] = useState(true);
    const [expandedSubject, setExpandedSubject] = useState(null);

    useEffect(() => {
        loadCurriculum();
    }, []);

    const loadCurriculum = async () => {
        try {
            const response = await api.get('/lessons/curriculum/');
            setCurriculum(response.data);
        } catch (error) {
            console.error('Error loading curriculum:', error);
        } finally {
            setIsLoading(false);
        }
    };

    const toggleSubject = (subjectId) => {
        setExpandedSubject(expandedSubject === subjectId ? null : subjectId);
    };

    if (isLoading) {
        return (
            <View style={styles.loadingContainer}>
                <ActivityIndicator size="large" color="#3b82f6" />
                <Text style={styles.loadingText}>Chargement du curriculum...</Text>
            </View>
        );
    }

    return (
        <ScrollView style={styles.container}>
            {/* Header */}
            <View style={styles.header}>
                <Text style={styles.headerTitle}>📚 Mes Leçons</Text>
                <Text style={styles.headerSubtitle}>Niveau: {user?.classe_actuelle || 'CE2'}</Text>
            </View>

            {/* Curriculum Tree */}
            {curriculum.length === 0 ? (
                <View style={styles.emptyState}>
                    <Text style={styles.emptyEmoji}>📭</Text>
                    <Text style={styles.emptyText}>Aucune leçon disponible</Text>
                </View>
            ) : (
                curriculum.map((level) => (
                    <View key={level.id} style={styles.levelSection}>
                        <Text style={styles.levelTitle}>{level.name}</Text>

                        {level.subjects?.map((subject) => (
                            <View key={subject.id} style={styles.subjectCard}>
                                <TouchableOpacity
                                    style={styles.subjectHeader}
                                    onPress={() => toggleSubject(subject.id)}
                                >
                                    <View style={styles.subjectInfo}>
                                        <Text style={styles.subjectIcon}>
                                            {subject.name.includes('Math') ? '📐' : '📖'}
                                        </Text>
                                        <Text style={styles.subjectName}>{subject.name}</Text>
                                    </View>
                                    <Text style={styles.expandIcon}>
                                        {expandedSubject === subject.id ? '▼' : '▶'}
                                    </Text>
                                </TouchableOpacity>

                                {expandedSubject === subject.id && (
                                    <View style={styles.lessonsList}>
                                        {subject.lessons?.map((lesson) => (
                                            <TouchableOpacity
                                                key={lesson.id}
                                                style={[
                                                    styles.lessonItem,
                                                    lesson.is_unlocked && styles.lessonUnlocked,
                                                    lesson.is_completed && styles.lessonCompleted,
                                                ]}
                                            >
                                                <View style={styles.lessonStatus}>
                                                    <Text style={styles.lessonStatusIcon}>
                                                        {lesson.is_completed ? '✅' : lesson.is_unlocked ? '🔓' : '🔒'}
                                                    </Text>
                                                </View>
                                                <View style={styles.lessonContent}>
                                                    <Text style={styles.lessonTitle}>{lesson.title}</Text>
                                                    <Text style={styles.lessonLevel}>{lesson.niveau}</Text>
                                                </View>
                                            </TouchableOpacity>
                                        ))}
                                    </View>
                                )}
                            </View>
                        ))}
                    </View>
                ))
            )}
        </ScrollView>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#0f172a',
        padding: 16,
    },
    loadingContainer: {
        flex: 1,
        backgroundColor: '#0f172a',
        justifyContent: 'center',
        alignItems: 'center',
    },
    loadingText: {
        color: '#94a3b8',
        marginTop: 12,
    },
    header: {
        marginBottom: 24,
    },
    headerTitle: {
        fontSize: 28,
        fontWeight: 'bold',
        color: '#fff',
        marginBottom: 4,
    },
    headerSubtitle: {
        fontSize: 16,
        color: '#94a3b8',
    },
    emptyState: {
        alignItems: 'center',
        paddingVertical: 60,
    },
    emptyEmoji: {
        fontSize: 48,
        marginBottom: 16,
    },
    emptyText: {
        color: '#94a3b8',
        fontSize: 16,
    },
    levelSection: {
        marginBottom: 24,
    },
    levelTitle: {
        fontSize: 14,
        fontWeight: '600',
        color: '#3b82f6',
        marginBottom: 12,
        textTransform: 'uppercase',
        letterSpacing: 1,
    },
    subjectCard: {
        backgroundColor: '#1e293b',
        borderRadius: 16,
        marginBottom: 12,
        overflow: 'hidden',
        borderWidth: 1,
        borderColor: '#334155',
    },
    subjectHeader: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        padding: 16,
    },
    subjectInfo: {
        flexDirection: 'row',
        alignItems: 'center',
        gap: 12,
    },
    subjectIcon: {
        fontSize: 24,
    },
    subjectName: {
        fontSize: 16,
        fontWeight: '600',
        color: '#fff',
    },
    expandIcon: {
        color: '#94a3b8',
        fontSize: 12,
    },
    lessonsList: {
        borderTopWidth: 1,
        borderTopColor: '#334155',
        padding: 12,
    },
    lessonItem: {
        flexDirection: 'row',
        alignItems: 'center',
        padding: 12,
        backgroundColor: '#0f172a',
        borderRadius: 10,
        marginBottom: 8,
        opacity: 0.5,
    },
    lessonUnlocked: {
        opacity: 1,
    },
    lessonCompleted: {
        opacity: 1,
        backgroundColor: 'rgba(34, 197, 94, 0.1)',
    },
    lessonStatus: {
        marginRight: 12,
    },
    lessonStatusIcon: {
        fontSize: 18,
    },
    lessonContent: {
        flex: 1,
    },
    lessonTitle: {
        color: '#fff',
        fontWeight: '500',
        marginBottom: 2,
    },
    lessonLevel: {
        color: '#94a3b8',
        fontSize: 12,
    },
});

export default LessonsScreen;
