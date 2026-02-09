import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { BookOpen, ChevronRight, ChevronDown, GraduationCap, Loader2, Layers } from 'lucide-react';
import api from '../api/axios';
import { useAuth } from '../context/AuthContext';

const Lessons = () => {
    const [curriculumTree, setCurriculumTree] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [expandedLevel, setExpandedLevel] = useState(null);
    const [expandedSubject, setExpandedSubject] = useState(null);
    const { user } = useAuth();
    const navigate = useNavigate();

    useEffect(() => {
        const fetchCurriculum = async () => {
            try {
                const response = await api.get('/curriculum/tree/');
                setCurriculumTree(response.data);
                // Auto-expand user's level if available
                if (response.data.length > 0) {
                    setExpandedLevel(response.data[0].id);
                }
            } catch (err) {
                console.error("Failed to fetch curriculum", err);
                setError("Impossible de charger le programme. Vérifiez votre connexion.");
            } finally {
                setLoading(false);
            }
        };
        fetchCurriculum();
    }, []);

    // Map lesson titles to kids categories for CP & CE1 levels
    const getLessonCategory = (lesson, subjectName) => {
        const title = lesson.title?.toLowerCase() || '';
        const chapter = lesson.chapter?.toLowerCase() || '';
        const subject = subjectName?.toLowerCase() || '';

        // Math lessons (Calcul / Mathématiques)
        if (subject.includes('math') || subject.includes('calcul')) {
            // CE1 Specific
            if (title.includes('100')) return 'counting_100';
            if (title.includes('multiplication')) return 'multiplication';
            if (title.includes('addition') && title.includes('soustraction')) return 'addition_100';

            // CP & Default
            if (title.includes('compter') || title.includes('nombre')) return 'counting';
            if (title.includes('addition') || chapter.includes('addition')) return 'addition';
            if (title.includes('soustraction') || chapter.includes('soustraction')) return 'subtraction';
            if (title.includes('géométrie') || title.includes('forme')) return 'counting'; // Fallback
            return 'counting';
        }

        // French lessons (Langage / Français)
        if (subject.includes('français') || subject.includes('francais') || subject.includes('langage')) {
            // Alphabet/Sounds
            if (title.includes('alphabet') || title.includes('lettre') || title.includes('son')) return 'letter';
            if (title.includes('voyelle')) return 'vowel';
            if (title.includes('consonne')) return 'letter';

            // Reading basics
            if (title.includes('syllable')) return 'syllable';
            if (title.includes('mot') || chapter.includes('lecture')) return 'word';
            if (title.includes('grammaire') || title.includes('verbe')) return 'word'; // CE1 Grammar
            if (title.includes('conjugaison')) return 'word'; // CE1 Conjugation

            // Stories/Expression
            if (title.includes('histoire') || title.includes('phrase') || chapter.includes('expression')) return 'story';
            if (title.includes('lecture')) return 'story'; // CE1 Lecture

            return 'letter';
        }

        // EDD / Sciences / Discovery
        if (subject.includes('edd') || subject.includes('science') || subject.includes('découverte') || subject.includes('vivant')) {
            return 'story';
        }

        // Default
        return 'story';
    };

    const startLesson = (lesson, subjectName, levelName) => {
        // Check if this is a CP or CE1 level - redirect to kids interface
        if (levelName === 'CP1' || levelName === 'CP2' || levelName === 'CE1') {
            // Get the appropriate category for the kids interface
            const category = getLessonCategory(lesson, subjectName);
            // Open the Django kids interface
            window.location.href = `http://localhost:8000/cp/?category=${category}&lesson_id=${lesson.id}`;
            return;
        }

        // For other levels, navigate to chat as usual
        navigate('/chat', { state: { lesson: { ...lesson, matiere: subjectName } } });
    };

    const subjectColors = {
        'Mathématiques': 'from-blue-600 to-indigo-600',
        'Calcul': 'from-blue-600 to-indigo-600',
        'Français': 'from-pink-600 to-rose-600',
        'Langage': 'from-pink-600 to-rose-600',
        'Sciences': 'from-green-600 to-emerald-600',
        'EDD': 'from-green-600 to-emerald-600',
        'Histoire-Géographie': 'from-amber-600 to-orange-600',
        'Anglais': 'from-teal-600 to-cyan-600',
    };

    if (loading) {
        return (
            <div className="flex items-center justify-center h-64">
                <Loader2 className="animate-spin text-blue-500" size={48} />
            </div>
        );
    }

    if (error) {
        return (
            <div className="bg-red-500/10 border border-red-500/30 text-red-400 p-6 rounded-xl text-center">
                {error}
            </div>
        );
    }

    // Group lessons by chapter within each subject
    const groupByChapter = (lessons) => {
        return lessons.reduce((acc, lesson) => {
            const chapter = lesson.chapter || 'Général';
            if (!acc[chapter]) acc[chapter] = [];
            acc[chapter].push(lesson);
            return acc;
        }, {});
    };

    return (
        <div className="space-y-6">
            <div className="flex items-center gap-3 mb-8">
                <div className="bg-gradient-to-br from-blue-500 to-purple-600 p-3 rounded-xl shadow-lg shadow-blue-500/20">
                    <GraduationCap size={28} className="text-white" />
                </div>
                <div>
                    <h1 className="text-2xl font-bold text-white">Mes Leçons</h1>
                    <p className="text-slate-400 text-sm">Explore le programme et apprends avec Suzi</p>
                </div>
            </div>

            {curriculumTree.length === 0 ? (
                <div className="text-center text-slate-500 py-12">
                    <BookOpen size={48} className="mx-auto mb-4 opacity-50" />
                    <p>Aucune leçon disponible pour le moment.</p>
                </div>
            ) : (
                <div className="space-y-4">
                    {curriculumTree.map((level) => (
                        <div
                            key={level.id}
                            className="bg-slate-800/50 rounded-xl border border-slate-700/50 overflow-hidden"
                        >
                            {/* Level Header */}
                            <button
                                onClick={() => setExpandedLevel(expandedLevel === level.id ? null : level.id)}
                                className="w-full flex items-center justify-between p-4 hover:bg-slate-800/80 transition-colors"
                            >
                                <div className="flex items-center gap-3">
                                    <div className="bg-gradient-to-br from-purple-600 to-indigo-700 p-2 rounded-lg">
                                        <Layers size={20} className="text-white" />
                                    </div>
                                    <div className="text-left">
                                        <span className="text-white font-semibold text-lg block">{level.name}</span>
                                        <span className="text-slate-500 text-xs">{level.cycle}</span>
                                    </div>
                                </div>
                                {expandedLevel === level.id ? (
                                    <ChevronDown className="text-slate-400" />
                                ) : (
                                    <ChevronRight className="text-slate-400" />
                                )}
                            </button>

                            {/* Subjects */}
                            {expandedLevel === level.id && level.subjects && (
                                <div className="border-t border-slate-700/50">
                                    {level.subjects.map((subject) => (
                                        <div key={subject.id} className="border-b border-slate-700/30 last:border-b-0">
                                            {/* Subject Header */}
                                            <button
                                                onClick={() => setExpandedSubject(expandedSubject === subject.id ? null : subject.id)}
                                                className="w-full flex items-center justify-between p-3 pl-8 hover:bg-slate-800/60 transition-colors"
                                            >
                                                <div className="flex items-center gap-3">
                                                    <div className={`bg-gradient-to-br ${subjectColors[subject.name] || 'from-slate-600 to-slate-700'} p-2 rounded-lg`}>
                                                        <BookOpen size={16} className="text-white" />
                                                    </div>
                                                    <span className="text-slate-300 font-medium">{subject.name}</span>
                                                    <span className="text-slate-500 text-xs">
                                                        ({subject.lessons?.length || 0} leçons)
                                                    </span>
                                                </div>
                                                {expandedSubject === subject.id ? (
                                                    <ChevronDown size={18} className="text-slate-500" />
                                                ) : (
                                                    <ChevronRight size={18} className="text-slate-500" />
                                                )}
                                            </button>

                                            {/* Lessons grouped by chapter */}
                                            {expandedSubject === subject.id && subject.lessons && (
                                                <div className="bg-slate-900/50 py-2">
                                                    {Object.entries(groupByChapter(subject.lessons)).map(([chapter, lessons]) => (
                                                        <div key={chapter} className="mb-2 last:mb-0">
                                                            <div className="px-12 py-1.5 text-slate-500 text-xs font-medium uppercase tracking-wider">
                                                                {chapter}
                                                            </div>
                                                            {lessons.map((lesson) => (
                                                                <button
                                                                    key={lesson.id}
                                                                    onClick={() => !lesson.is_locked && startLesson(lesson, subject.name, level.name)}
                                                                    disabled={lesson.is_locked}
                                                                    className={`w-full text-left px-14 py-2.5 transition-colors flex items-center gap-2 group ${lesson.is_locked
                                                                        ? 'text-slate-600 cursor-not-allowed'
                                                                        : 'hover:bg-blue-500/10 hover:text-blue-400 text-slate-400'
                                                                        }`}
                                                                >
                                                                    {/* Icone Statut */}
                                                                    <div className={`w-5 h-5 flex items-center justify-center rounded-full mr-2 ${lesson.is_completed
                                                                        ? 'bg-green-500/20 text-green-500'
                                                                        : lesson.is_locked
                                                                            ? 'bg-slate-700 text-slate-500'
                                                                            : 'bg-blue-500/20 text-blue-500'
                                                                        }`}>
                                                                        {lesson.is_completed ? (
                                                                            <svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>
                                                                        ) : lesson.is_locked ? (
                                                                            <svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
                                                                        ) : (
                                                                            <svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 9.9-1"></path></svg>
                                                                        )}
                                                                    </div>

                                                                    <span>{lesson.title}</span>

                                                                    {!lesson.is_locked && (
                                                                        <ChevronRight size={14} className="ml-auto opacity-0 group-hover:opacity-100 transition-opacity" />
                                                                    )}
                                                                </button>
                                                            ))}
                                                        </div>
                                                    ))}
                                                </div>
                                            )}
                                        </div>
                                    ))}
                                </div>
                            )}
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
};

export default Lessons;
