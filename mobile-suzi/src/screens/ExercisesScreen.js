// src/screens/ExercisesScreen.js
import React, { useState, useEffect } from 'react';
import {
    View,
    Text,
    StyleSheet,
    TouchableOpacity,
    ActivityIndicator,
    ScrollView,
} from 'react-native';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';

const CATEGORIES = {
    maths: [
        { id: 'multiplication', name: 'Multiplication', icon: '✖️' },
        { id: 'division', name: 'Division', icon: '➗' },
        { id: 'probleme', name: 'Problèmes', icon: '📝' },
        { id: 'equations', name: 'Équations', icon: '🔢' },
        { id: 'fonctions', name: 'Fonctions', icon: '📈' },
    ],
    francais: [
        { id: 'conjugaison', name: 'Conjugaison', icon: '📖' },
        { id: 'grammaire', name: 'Grammaire', icon: '✍️' },
        { id: 'vocabulaire', name: 'Vocabulaire', icon: '🔤' },
    ],
};

const ExercisesScreen = () => {
    const { user } = useAuth();
    const [subject, setSubject] = useState('maths');
    const [category, setCategory] = useState(null);
    const [exercise, setExercise] = useState(null);
    const [isLoading, setIsLoading] = useState(false);
    const [selectedAnswer, setSelectedAnswer] = useState(null);
    const [isCorrect, setIsCorrect] = useState(null);
    const [score, setScore] = useState(0);
    const [questionCount, setQuestionCount] = useState(0);

    const level = user?.classe_actuelle || 'CE2';

    const loadExercise = async (cat) => {
        setIsLoading(true);
        setSelectedAnswer(null);
        setIsCorrect(null);

        try {
            const response = await api.get(`/cp/offline/${level}/${cat}/`);
            if (response.data.success) {
                setExercise(response.data.exercise);
            }
        } catch (error) {
            console.error('Error loading exercise:', error);
            // Fallback local
            setExercise(generateLocalExercise());
        } finally {
            setIsLoading(false);
        }
    };

    const generateLocalExercise = () => {
        const a = Math.floor(Math.random() * 10) + 2;
        const b = Math.floor(Math.random() * 10) + 2;
        const correct = a * b;
        const options = [correct];
        while (options.length < 4) {
            const wrong = correct + Math.floor(Math.random() * 21) - 10;
            if (wrong !== correct && wrong > 0 && !options.includes(wrong)) {
                options.push(wrong);
            }
        }
        options.sort(() => Math.random() - 0.5);

        return {
            question: `Combien font ${a} × ${b} ?`,
            visual: `${a} × ${b} = ?`,
            options: options,
            correct: correct,
            explanation: `${a} × ${b} = ${correct}`
        };
    };

    const selectCategory = (cat) => {
        setCategory(cat);
        loadExercise(cat);
    };

    const checkAnswer = (answer) => {
        if (selectedAnswer !== null) return;

        setSelectedAnswer(answer);
        const correct = String(answer) === String(exercise.correct);
        setIsCorrect(correct);
        setQuestionCount(prev => prev + 1);

        if (correct) {
            setScore(prev => prev + 10);
        }
    };

    const nextExercise = () => {
        loadExercise(category);
    };

    const goBack = () => {
        setCategory(null);
        setExercise(null);
        setScore(0);
        setQuestionCount(0);
    };

    // Subject Selection View
    if (!category) {
        return (
            <ScrollView style={styles.container}>
                {/* Subject Tabs */}
                <View style={styles.subjectTabs}>
                    <TouchableOpacity
                        style={[styles.subjectTab, subject === 'maths' && styles.subjectTabActive]}
                        onPress={() => setSubject('maths')}
                    >
                        <Text style={[styles.subjectTabText, subject === 'maths' && styles.subjectTabTextActive]}>
                            📐 Maths
                        </Text>
                    </TouchableOpacity>
                    <TouchableOpacity
                        style={[styles.subjectTab, subject === 'francais' && styles.subjectTabActive]}
                        onPress={() => setSubject('francais')}
                    >
                        <Text style={[styles.subjectTabText, subject === 'francais' && styles.subjectTabTextActive]}>
                            📚 Français
                        </Text>
                    </TouchableOpacity>
                </View>

                {/* Level Badge */}
                <View style={styles.levelBadge}>
                    <Text style={styles.levelText}>Niveau: {level}</Text>
                </View>

                {/* Categories */}
                <Text style={styles.sectionTitle}>Choisis une catégorie</Text>
                <View style={styles.categoriesGrid}>
                    {CATEGORIES[subject].map((cat) => (
                        <TouchableOpacity
                            key={cat.id}
                            style={styles.categoryCard}
                            onPress={() => selectCategory(cat.id)}
                        >
                            <Text style={styles.categoryIcon}>{cat.icon}</Text>
                            <Text style={styles.categoryName}>{cat.name}</Text>
                        </TouchableOpacity>
                    ))}
                </View>
            </ScrollView>
        );
    }

    // Exercise View
    return (
        <View style={styles.container}>
            {/* Header */}
            <View style={styles.exerciseHeader}>
                <TouchableOpacity onPress={goBack} style={styles.backButton}>
                    <Text style={styles.backButtonText}>← Retour</Text>
                </TouchableOpacity>
                <View style={styles.scoreDisplay}>
                    <Text style={styles.scoreText}>⭐ {score}</Text>
                </View>
            </View>

            {/* Progress */}
            <View style={styles.progressBar}>
                <View style={[styles.progressFill, { width: `${Math.min(questionCount * 10, 100)}%` }]} />
            </View>
            <Text style={styles.progressText}>{questionCount}/10 questions</Text>

            {isLoading ? (
                <View style={styles.loadingContainer}>
                    <ActivityIndicator size="large" color="#3b82f6" />
                    <Text style={styles.loadingText}>Chargement...</Text>
                </View>
            ) : exercise ? (
                <View style={styles.exerciseCard}>
                    <Text style={styles.questionText}>{exercise.question}</Text>
                    <View style={styles.visualDisplay}>
                        <Text style={styles.visualText}>{exercise.visual}</Text>
                    </View>

                    <View style={styles.optionsGrid}>
                        {exercise.options.map((option, index) => (
                            <TouchableOpacity
                                key={index}
                                style={[
                                    styles.optionButton,
                                    selectedAnswer !== null && String(option) === String(exercise.correct) && styles.optionCorrect,
                                    selectedAnswer === option && !isCorrect && styles.optionIncorrect,
                                ]}
                                onPress={() => checkAnswer(option)}
                                disabled={selectedAnswer !== null}
                            >
                                <Text style={styles.optionText}>{option}</Text>
                            </TouchableOpacity>
                        ))}
                    </View>

                    {selectedAnswer !== null && (
                        <View style={[styles.feedback, isCorrect ? styles.feedbackCorrect : styles.feedbackIncorrect]}>
                            <Text style={styles.feedbackTitle}>
                                {isCorrect ? '✅ Bravo !' : '❌ Pas tout à fait...'}
                            </Text>
                            <Text style={styles.feedbackText}>{exercise.explanation}</Text>
                        </View>
                    )}

                    {selectedAnswer !== null && (
                        <TouchableOpacity style={styles.nextButton} onPress={nextExercise}>
                            <Text style={styles.nextButtonText}>
                                {questionCount >= 10 ? 'Terminer' : 'Exercice Suivant →'}
                            </Text>
                        </TouchableOpacity>
                    )}
                </View>
            ) : null}
        </View>
    );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        backgroundColor: '#0f172a',
        padding: 16,
    },
    subjectTabs: {
        flexDirection: 'row',
        gap: 12,
        marginBottom: 16,
    },
    subjectTab: {
        flex: 1,
        backgroundColor: '#1e293b',
        padding: 14,
        borderRadius: 12,
        alignItems: 'center',
        borderWidth: 2,
        borderColor: 'transparent',
    },
    subjectTabActive: {
        borderColor: '#3b82f6',
        backgroundColor: 'rgba(59, 130, 246, 0.1)',
    },
    subjectTabText: {
        color: '#94a3b8',
        fontWeight: '600',
        fontSize: 16,
    },
    subjectTabTextActive: {
        color: '#fff',
    },
    levelBadge: {
        backgroundColor: 'rgba(59, 130, 246, 0.2)',
        alignSelf: 'flex-start',
        paddingHorizontal: 16,
        paddingVertical: 8,
        borderRadius: 20,
        marginBottom: 24,
    },
    levelText: {
        color: '#3b82f6',
        fontWeight: '600',
    },
    sectionTitle: {
        fontSize: 18,
        fontWeight: '600',
        color: '#fff',
        marginBottom: 16,
    },
    categoriesGrid: {
        flexDirection: 'row',
        flexWrap: 'wrap',
        gap: 12,
    },
    categoryCard: {
        width: '47%',
        backgroundColor: '#1e293b',
        borderRadius: 16,
        padding: 20,
        alignItems: 'center',
        borderWidth: 1,
        borderColor: '#334155',
    },
    categoryIcon: {
        fontSize: 32,
        marginBottom: 8,
    },
    categoryName: {
        color: '#fff',
        fontWeight: '600',
        fontSize: 14,
    },
    exerciseHeader: {
        flexDirection: 'row',
        justifyContent: 'space-between',
        alignItems: 'center',
        marginBottom: 16,
    },
    backButton: {
        backgroundColor: '#1e293b',
        paddingHorizontal: 16,
        paddingVertical: 10,
        borderRadius: 10,
    },
    backButtonText: {
        color: '#fff',
        fontWeight: '500',
    },
    scoreDisplay: {
        backgroundColor: 'rgba(234, 179, 8, 0.2)',
        paddingHorizontal: 16,
        paddingVertical: 10,
        borderRadius: 20,
    },
    scoreText: {
        color: '#eab308',
        fontWeight: '600',
    },
    progressBar: {
        height: 8,
        backgroundColor: '#1e293b',
        borderRadius: 4,
        overflow: 'hidden',
        marginBottom: 8,
    },
    progressFill: {
        height: '100%',
        backgroundColor: '#3b82f6',
        borderRadius: 4,
    },
    progressText: {
        color: '#94a3b8',
        fontSize: 14,
        marginBottom: 20,
    },
    loadingContainer: {
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
    },
    loadingText: {
        color: '#94a3b8',
        marginTop: 12,
    },
    exerciseCard: {
        flex: 1,
    },
    questionText: {
        fontSize: 20,
        fontWeight: '600',
        color: '#fff',
        marginBottom: 20,
        lineHeight: 28,
    },
    visualDisplay: {
        backgroundColor: '#1e293b',
        padding: 24,
        borderRadius: 12,
        alignItems: 'center',
        marginBottom: 24,
    },
    visualText: {
        fontSize: 28,
        fontWeight: '700',
        color: '#fff',
        fontFamily: 'monospace',
    },
    optionsGrid: {
        flexDirection: 'row',
        flexWrap: 'wrap',
        gap: 12,
    },
    optionButton: {
        width: '47%',
        backgroundColor: '#1e293b',
        padding: 20,
        borderRadius: 14,
        alignItems: 'center',
        borderWidth: 2,
        borderColor: '#334155',
    },
    optionCorrect: {
        backgroundColor: 'rgba(34, 197, 94, 0.2)',
        borderColor: '#22c55e',
    },
    optionIncorrect: {
        backgroundColor: 'rgba(239, 68, 68, 0.2)',
        borderColor: '#ef4444',
    },
    optionText: {
        fontSize: 18,
        fontWeight: '600',
        color: '#fff',
    },
    feedback: {
        padding: 16,
        borderRadius: 12,
        marginTop: 20,
    },
    feedbackCorrect: {
        backgroundColor: 'rgba(34, 197, 94, 0.1)',
        borderWidth: 1,
        borderColor: 'rgba(34, 197, 94, 0.3)',
    },
    feedbackIncorrect: {
        backgroundColor: 'rgba(239, 68, 68, 0.1)',
        borderWidth: 1,
        borderColor: 'rgba(239, 68, 68, 0.3)',
    },
    feedbackTitle: {
        fontSize: 18,
        fontWeight: '600',
        color: '#fff',
        marginBottom: 8,
    },
    feedbackText: {
        color: '#94a3b8',
        lineHeight: 22,
    },
    nextButton: {
        backgroundColor: '#3b82f6',
        padding: 18,
        borderRadius: 14,
        alignItems: 'center',
        marginTop: 20,
    },
    nextButtonText: {
        color: '#fff',
        fontSize: 16,
        fontWeight: '600',
    },
});

export default ExercisesScreen;
