import { useState, useEffect } from 'react';
import { useSearchParams, useLocation } from 'react-router-dom';
import {
    BookCheck, Play, CheckCircle2, XCircle, Timer, Trophy,
    Loader2, ChevronRight, Sparkles, ArrowRight, RotateCcw,
    Target, Zap, Brain
} from 'lucide-react';
import api from '../api/axios';
import confetti from 'canvas-confetti';

const Exercises = () => {
    const [searchParams] = useSearchParams();
    const location = useLocation();
    const [exercises, setExercises] = useState([]);
    const [loading, setLoading] = useState(true);
    const [currentIndex, setCurrentIndex] = useState(0);
    const [selectedAnswer, setSelectedAnswer] = useState(null);
    const [showResult, setShowResult] = useState(false);
    const [result, setResult] = useState(null);
    const [submitting, setSubmitting] = useState(false);
    const [sessionStats, setSessionStats] = useState({ correct: 0, total: 0, points: 0 });
    const [sessionComplete, setSessionComplete] = useState(false);
    const [startTime, setStartTime] = useState(null);

    // Filters from URL or defaults
    const subjectFilter = searchParams.get('subject');
    const levelFilter = searchParams.get('level');

    useEffect(() => {
        if (location.state?.exercises) {
            setExercises(location.state.exercises);
            setLoading(false);
            setStartTime(Date.now());
        } else {
            fetchExercises();
        }
    }, [subjectFilter, levelFilter, location.state]);

    const fetchExercises = async () => {
        try {
            setLoading(true);
            let url = '/exercises/recommended/?limit=5';
            if (subjectFilter || levelFilter) {
                const params = new URLSearchParams();
                if (subjectFilter) params.append('subject', subjectFilter);
                if (levelFilter) params.append('level', levelFilter);
                params.append('limit', '5');
                url = `/exercises/?${params.toString()}`;
            }
            const response = await api.get(url);
            setExercises(response.data);
            setCurrentIndex(0);
            setSessionStats({ correct: 0, total: 0, points: 0 });
            setSessionComplete(false);
            setStartTime(Date.now());
        } catch (err) {
            console.error("Failed to fetch exercises", err);
        } finally {
            setLoading(false);
        }
    };

    const currentExercise = exercises[currentIndex];

    const handleSelectAnswer = (answer) => {
        if (showResult) return;
        setSelectedAnswer(answer);
    };

    const handleSubmit = async () => {
        if (!selectedAnswer || submitting) return;

        setSubmitting(true);
        const timeSpent = Math.round((Date.now() - startTime) / 1000);

        try {
            const response = await api.post(`/exercises/${currentExercise.id}/submit/`, {
                answer: selectedAnswer,
                time_spent: timeSpent
            });

            setResult(response.data);
            setShowResult(true);

            // Update session stats
            setSessionStats(prev => ({
                correct: prev.correct + (response.data.is_correct ? 1 : 0),
                total: prev.total + 1,
                points: prev.points + response.data.points_earned
            }));

            // Confetti for correct answer!
            if (response.data.is_correct) {
                confetti({
                    particleCount: 100,
                    spread: 70,
                    origin: { y: 0.6 }
                });
            }
        } catch (err) {
            console.error("Failed to submit answer", err);
        } finally {
            setSubmitting(false);
        }
    };

    const handleNext = () => {
        if (currentIndex < exercises.length - 1) {
            setCurrentIndex(prev => prev + 1);
            setSelectedAnswer(null);
            setShowResult(false);
            setResult(null);
            setStartTime(Date.now());
        } else {
            setSessionComplete(true);
            // Big confetti for completing session!
            confetti({
                particleCount: 200,
                spread: 100,
                origin: { y: 0.5 }
            });
        }
    };

    const handleRestart = () => {
        fetchExercises();
    };

    // Render exercise type-specific UI
    const renderExerciseContent = () => {
        if (!currentExercise) return null;

        const { type, question, options } = currentExercise;

        return (
            <div className="space-y-6">
                {/* Question */}
                <div className="bg-slate-800/50 p-6 rounded-2xl border border-slate-700/50">
                    <div className="flex items-start gap-4">
                        <div className="bg-gradient-to-br from-purple-500 to-indigo-600 p-3 rounded-xl shrink-0">
                            <Brain size={24} className="text-white" />
                        </div>
                        <div>
                            <p className="text-slate-400 text-sm mb-2">
                                {currentExercise.subject} • {currentExercise.type_display}
                            </p>
                            <p className="text-white text-lg leading-relaxed whitespace-pre-wrap">
                                {question}
                            </p>
                        </div>
                    </div>
                </div>

                {/* Answer Options based on type */}
                {type === 'qcm' && options && options.length > 0 && (
                    <div className="grid gap-3">
                        {options.map((option, index) => {
                            const isSelected = selectedAnswer === option;
                            const isCorrect = showResult && option === result?.correct_answer;
                            const isWrong = showResult && isSelected && !result?.is_correct;

                            let bgClass = 'bg-slate-800/50 border-slate-700/50 hover:border-purple-500/50';
                            if (isSelected && !showResult) bgClass = 'bg-purple-600/30 border-purple-500';
                            if (isCorrect) bgClass = 'bg-green-600/30 border-green-500';
                            if (isWrong) bgClass = 'bg-red-600/30 border-red-500';

                            return (
                                <button
                                    key={index}
                                    onClick={() => handleSelectAnswer(option)}
                                    disabled={showResult}
                                    className={`w-full p-4 rounded-xl border-2 text-left transition-all flex items-center gap-4 ${bgClass}`}
                                >
                                    <span className="w-10 h-10 rounded-full bg-slate-700/50 flex items-center justify-center text-white font-bold">
                                        {String.fromCharCode(65 + index)}
                                    </span>
                                    <span className="text-white flex-1">{option}</span>
                                    {isCorrect && <CheckCircle2 className="text-green-400" size={24} />}
                                    {isWrong && <XCircle className="text-red-400" size={24} />}
                                </button>
                            );
                        })}
                    </div>
                )}

                {type === 'true_false' && (
                    <div className="grid grid-cols-2 gap-4">
                        {['Vrai', 'Faux'].map((option) => {
                            const isSelected = selectedAnswer === option;
                            const isCorrect = showResult && option === result?.correct_answer;
                            const isWrong = showResult && isSelected && !result?.is_correct;

                            let bgClass = 'bg-slate-800/50 border-slate-700/50 hover:border-purple-500/50';
                            if (isSelected && !showResult) bgClass = 'bg-purple-600/30 border-purple-500';
                            if (isCorrect) bgClass = 'bg-green-600/30 border-green-500';
                            if (isWrong) bgClass = 'bg-red-600/30 border-red-500';

                            return (
                                <button
                                    key={option}
                                    onClick={() => handleSelectAnswer(option)}
                                    disabled={showResult}
                                    className={`p-6 rounded-xl border-2 text-center transition-all ${bgClass}`}
                                >
                                    <span className="text-2xl mb-2 block">{option === 'Vrai' ? '✓' : '✗'}</span>
                                    <span className="text-white text-lg font-semibold">{option}</span>
                                </button>
                            );
                        })}
                    </div>
                )}

                {/* Show textarea for short_answer, problem, or QCM without options */}
                {(type === 'short_answer' || type === 'problem' || (type === 'qcm' && (!options || options.length === 0))) && (
                    <div>
                        <textarea
                            value={selectedAnswer || ''}
                            onChange={(e) => setSelectedAnswer(e.target.value)}
                            disabled={showResult}
                            placeholder="Écris ta réponse ici..."
                            className="w-full p-4 rounded-xl bg-slate-800/50 border-2 border-slate-700/50 text-white placeholder-slate-500 focus:border-purple-500 focus:outline-none resize-none h-32"
                        />
                    </div>
                )}
            </div>
        );
    };

    // Loading state
    if (loading) {
        return (
            <div className="flex items-center justify-center h-64">
                <Loader2 className="animate-spin text-purple-500" size={48} />
            </div>
        );
    }

    // No exercises
    if (exercises.length === 0) {
        return (
            <div className="text-center py-16">
                <BookCheck size={64} className="mx-auto text-slate-600 mb-4" />
                <h2 className="text-xl font-bold text-white mb-2">Aucun exercice disponible</h2>
                <p className="text-slate-400 mb-6">Commence par explorer les leçons pour débloquer des exercices</p>
                <button
                    onClick={() => window.location.href = '/lessons'}
                    className="bg-gradient-to-r from-purple-600 to-indigo-600 px-6 py-3 rounded-xl text-white font-semibold hover:opacity-90 transition"
                >
                    Voir les leçons
                </button>
            </div>
        );
    }

    // Session complete
    if (sessionComplete) {
        const successRate = Math.round((sessionStats.correct / sessionStats.total) * 100);

        return (
            <div className="max-w-xl mx-auto text-center py-8">
                <div className="bg-gradient-to-br from-purple-900/50 to-indigo-900/50 rounded-3xl p-8 border border-purple-500/30">
                    <div className="w-20 h-20 mx-auto mb-6 rounded-full bg-gradient-to-br from-yellow-400 to-orange-500 flex items-center justify-center">
                        <Trophy size={40} className="text-white" />
                    </div>

                    <h2 className="text-3xl font-bold text-white mb-2">Session terminée !</h2>
                    <p className="text-slate-400 mb-8">Excellent travail, continue comme ça !</p>

                    <div className="grid grid-cols-3 gap-4 mb-8">
                        <div className="bg-slate-800/50 rounded-xl p-4">
                            <p className="text-3xl font-bold text-green-400">{sessionStats.correct}</p>
                            <p className="text-slate-500 text-sm">Correctes</p>
                        </div>
                        <div className="bg-slate-800/50 rounded-xl p-4">
                            <p className="text-3xl font-bold text-purple-400">{successRate}%</p>
                            <p className="text-slate-500 text-sm">Réussite</p>
                        </div>
                        <div className="bg-slate-800/50 rounded-xl p-4">
                            <p className="text-3xl font-bold text-yellow-400">+{sessionStats.points}</p>
                            <p className="text-slate-500 text-sm">Points</p>
                        </div>
                    </div>

                    <button
                        onClick={handleRestart}
                        className="bg-gradient-to-r from-purple-600 to-indigo-600 px-8 py-4 rounded-xl text-white font-semibold hover:opacity-90 transition flex items-center gap-2 mx-auto"
                    >
                        <RotateCcw size={20} />
                        Nouvelle session
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className="max-w-3xl mx-auto space-y-6">
            {/* Header */}
            <div className="flex items-center justify-between">
                <div className="flex items-center gap-3">
                    <div className="bg-gradient-to-br from-purple-600 to-indigo-700 p-3 rounded-xl shadow-lg shadow-purple-500/20">
                        <Target size={24} className="text-white" />
                    </div>
                    <div>
                        <h1 className="text-xl font-bold text-white">Exercices</h1>
                        <p className="text-slate-400 text-sm">Question {currentIndex + 1} sur {exercises.length}</p>
                    </div>
                </div>

                {/* Progress & Points */}
                <div className="flex items-center gap-4">
                    <div className="flex items-center gap-2 bg-slate-800/50 px-4 py-2 rounded-full">
                        <Zap size={18} className="text-yellow-400" />
                        <span className="text-white font-semibold">{sessionStats.points} pts</span>
                    </div>
                    <div className="flex items-center gap-2 bg-slate-800/50 px-4 py-2 rounded-full">
                        <CheckCircle2 size={18} className="text-green-400" />
                        <span className="text-white font-semibold">{sessionStats.correct}/{sessionStats.total}</span>
                    </div>
                </div>
            </div>

            {/* Progress Bar */}
            <div className="h-2 bg-slate-800 rounded-full overflow-hidden">
                <div
                    className="h-full bg-gradient-to-r from-purple-600 to-indigo-600 transition-all duration-500"
                    style={{ width: `${((currentIndex + 1) / exercises.length) * 100}%` }}
                />
            </div>

            {/* Exercise Content */}
            {renderExerciseContent()}

            {/* Result Feedback */}
            {showResult && result && (
                <div className={`p-6 rounded-2xl border-2 ${result.is_correct ? 'bg-green-900/30 border-green-500/50' : 'bg-red-900/30 border-red-500/50'}`}>
                    <div className="flex items-start gap-4">
                        {result.is_correct ? (
                            <CheckCircle2 size={32} className="text-green-400 shrink-0" />
                        ) : (
                            <XCircle size={32} className="text-red-400 shrink-0" />
                        )}
                        <div>
                            <h3 className={`font-bold text-lg ${result.is_correct ? 'text-green-400' : 'text-red-400'}`}>
                                {result.is_correct ? 'Bravo ! +' + result.points_earned + ' points' : 'Pas tout à fait...'}
                            </h3>
                            {result.feedback && (
                                <p className="text-slate-300 mt-2">{result.feedback}</p>
                            )}
                            {!result.is_correct && (
                                <p className="text-slate-400 mt-2">
                                    Bonne réponse : <span className="text-green-400 font-semibold">{result.correct_answer}</span>
                                </p>
                            )}
                        </div>
                    </div>
                </div>
            )}

            {/* Action Buttons */}
            <div className="flex justify-end gap-4">
                {!showResult ? (
                    <button
                        onClick={handleSubmit}
                        disabled={!selectedAnswer || submitting}
                        className="bg-gradient-to-r from-purple-600 to-indigo-600 px-8 py-4 rounded-xl text-white font-semibold hover:opacity-90 transition disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
                    >
                        {submitting ? (
                            <Loader2 className="animate-spin" size={20} />
                        ) : (
                            <CheckCircle2 size={20} />
                        )}
                        Valider
                    </button>
                ) : (
                    <button
                        onClick={handleNext}
                        className="bg-gradient-to-r from-green-600 to-emerald-600 px-8 py-4 rounded-xl text-white font-semibold hover:opacity-90 transition flex items-center gap-2"
                    >
                        {currentIndex < exercises.length - 1 ? 'Question suivante' : 'Voir les résultats'}
                        <ArrowRight size={20} />
                    </button>
                )}
            </div>
        </div>
    );
};

export default Exercises;
