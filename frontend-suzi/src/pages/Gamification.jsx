import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import {
    Trophy, Medal, Star, Crown, Flame, Target, Users,
    Award, Zap, Calendar, CheckCircle2, Loader2,
    TrendingUp, ChevronRight, Play
} from 'lucide-react';
import api from '../api/axios';
import confetti from 'canvas-confetti';

const Gamification = () => {
    const [profile, setProfile] = useState(null);
    const navigate = useNavigate();
    const [badges, setBadges] = useState({ earned: [], available: [] });
    const [leaderboard, setLeaderboard] = useState({ leaderboard: [], my_rank: null });
    const [challenges, setChallenges] = useState([]);
    const [loading, setLoading] = useState(true);
    const [activeTab, setActiveTab] = useState('badges');

    useEffect(() => {
        fetchData();
    }, []);

    const fetchData = async () => {
        try {
            setLoading(true);
            const [profileRes, badgesRes, leaderboardRes, challengesRes] = await Promise.all([
                api.get('/gamification/profile/'),
                api.get('/gamification/badges/'),
                api.get('/gamification/leaderboard/?limit=10'),
                api.get('/gamification/challenges/')
            ]);
            setProfile(profileRes.data);
            setBadges(badgesRes.data);
            setLeaderboard(leaderboardRes.data);
            setChallenges(challengesRes.data);
        } catch (err) {
            console.error("Failed to fetch gamification data", err);
        } finally {
            setLoading(false);
        }
    };

    const joinChallenge = async (challengeId) => {
        try {
            await api.post(`/gamification/${challengeId}/join/`);
            confetti({ particleCount: 50, spread: 60 });
            fetchData();
        } catch (err) {
            console.error("Failed to join challenge", err);
        }
    };

    const startChallengeSession = async (challenge) => {
        try {
            setLoading(true);
            const response = await api.post('/exercises/generate/', {
                subject_id: challenge.subject_id,
                count: 5
            });
            navigate('/exercises', {
                state: {
                    exercises: response.data,
                    mode: 'challenge',
                    challengeId: challenge.id
                }
            });
        } catch (err) {
            console.error("Failed to start challenge session", err);
            setLoading(false);
        }
    };

    const getRarityColor = (rarity) => {
        switch (rarity) {
            case 'legendary': return 'from-yellow-400 to-orange-500 ring-yellow-400/50';
            case 'epic': return 'from-purple-500 to-pink-500 ring-purple-400/50';
            case 'rare': return 'from-blue-500 to-cyan-500 ring-blue-400/50';
            default: return 'from-slate-500 to-slate-600 ring-slate-400/50';
        }
    };

    const getRarityLabel = (rarity) => {
        switch (rarity) {
            case 'legendary': return '⭐ Légendaire';
            case 'epic': return '💎 Épique';
            case 'rare': return '💠 Rare';
            default: return 'Commun';
        }
    };

    if (loading) {
        return (
            <div className="flex items-center justify-center h-64">
                <Loader2 className="animate-spin text-purple-500" size={48} />
            </div>
        );
    }

    return (
        <div className="space-y-6">
            {/* Profile Header */}
            {profile && (
                <div className="bg-gradient-to-br from-purple-900/50 to-indigo-900/50 rounded-3xl p-6 border border-purple-500/30">
                    <div className="flex flex-col md:flex-row items-center gap-6">
                        <div className="relative">
                            <div className="w-24 h-24 rounded-full bg-gradient-to-br from-purple-600 to-indigo-700 flex items-center justify-center text-4xl shadow-xl shadow-purple-500/30 overflow-hidden">
                                {profile.avatar_image ? (
                                    <img src={profile.avatar_image} alt="Avatar" className="w-full h-full object-cover" />
                                ) : (
                                    profile.avatar === 'default' ? '🎮' : profile.avatar
                                )}
                            </div>
                            <div className="absolute -bottom-2 -right-2 bg-yellow-500 rounded-full p-2 shadow-lg">
                                <Crown size={16} className="text-white" />
                            </div>
                        </div>

                        <div className="text-center md:text-left flex-1">
                            <h1 className="text-2xl font-bold text-white">{profile.username}</h1>
                            <p className="text-purple-300">Rang #{typeof profile.rank === 'object' ? profile.rank?.rank : profile.rank || '—'}</p>
                        </div>

                        <div className="grid grid-cols-3 gap-4">
                            <div className="bg-slate-800/50 rounded-xl p-4 text-center">
                                <Zap className="mx-auto text-yellow-400 mb-2" size={24} />
                                <p className="text-2xl font-bold text-white">{profile.points}</p>
                                <p className="text-slate-500 text-sm">Points</p>
                            </div>
                            <div className="bg-slate-800/50 rounded-xl p-4 text-center">
                                <Flame className="mx-auto text-orange-400 mb-2" size={24} />
                                <p className="text-2xl font-bold text-white">{profile.streak_days}</p>
                                <p className="text-slate-500 text-sm">Jours</p>
                            </div>
                            <div className="bg-slate-800/50 rounded-xl p-4 text-center">
                                <Medal className="mx-auto text-indigo-400 mb-2" size={24} />
                                <p className="text-2xl font-bold text-white">{profile.badge_count}</p>
                                <p className="text-slate-500 text-sm">Badges</p>
                            </div>
                        </div>
                    </div>
                </div>
            )}

            {/* Tabs */}
            <div className="flex gap-2 bg-slate-800/50 p-1 rounded-xl">
                {[
                    { id: 'badges', label: 'Badges', icon: Award },
                    { id: 'leaderboard', label: 'Classement', icon: Trophy },
                    { id: 'challenges', label: 'Défis', icon: Target }
                ].map(tab => (
                    <button
                        key={tab.id}
                        onClick={() => setActiveTab(tab.id)}
                        className={`flex-1 flex items-center justify-center gap-2 py-3 rounded-lg font-semibold transition-all ${activeTab === tab.id
                            ? 'bg-gradient-to-r from-purple-600 to-indigo-600 text-white'
                            : 'text-slate-400 hover:text-white'
                            }`}
                    >
                        <tab.icon size={20} />
                        <span className="hidden sm:inline">{tab.label}</span>
                    </button>
                ))}
            </div>

            {/* Badges Tab */}
            {activeTab === 'badges' && (
                <div className="space-y-6">
                    {/* Earned Badges */}
                    <div>
                        <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
                            <CheckCircle2 className="text-green-400" />
                            Badges obtenus ({badges.total_earned})
                        </h2>
                        {badges.earned.length > 0 ? (
                            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
                                {badges.earned.map((badge, idx) => (
                                    <div
                                        key={idx}
                                        className={`bg-gradient-to-br ${getRarityColor(badge.rarity)} p-1 rounded-2xl ring-2 ring-offset-2 ring-offset-slate-900`}
                                    >
                                        <div className="bg-slate-900 rounded-xl p-4 text-center h-full">
                                            <div className="text-4xl mb-2">{badge.icon}</div>
                                            <h3 className="font-bold text-white text-sm">{badge.name}</h3>
                                            <p className="text-slate-400 text-xs mt-1">{badge.description}</p>
                                            <span className={`inline-block mt-2 text-xs px-2 py-1 rounded-full ${badge.rarity === 'legendary' ? 'bg-yellow-500/20 text-yellow-400' :
                                                badge.rarity === 'epic' ? 'bg-purple-500/20 text-purple-400' :
                                                    badge.rarity === 'rare' ? 'bg-blue-500/20 text-blue-400' :
                                                        'bg-slate-500/20 text-slate-400'
                                                }`}>
                                                {getRarityLabel(badge.rarity)}
                                            </span>
                                        </div>
                                    </div>
                                ))}
                            </div>
                        ) : (
                            <div className="text-center py-8 bg-slate-800/30 rounded-2xl">
                                <Medal size={48} className="mx-auto text-slate-600 mb-3" />
                                <p className="text-slate-400">Aucun badge obtenu pour le moment</p>
                                <p className="text-slate-500 text-sm mt-1">Continue à apprendre pour débloquer des badges !</p>
                            </div>
                        )}
                    </div>

                    {/* Available Badges */}
                    {badges.available.length > 0 && (
                        <div>
                            <h2 className="text-xl font-bold text-white mb-4 flex items-center gap-2">
                                <Star className="text-yellow-400" />
                                Badges à débloquer ({badges.total_available})
                            </h2>
                            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
                                {badges.available.map((badge, idx) => (
                                    <div key={idx} className="bg-slate-800/50 rounded-2xl p-4 text-center border border-slate-700/50 opacity-60 hover:opacity-100 transition-opacity">
                                        <div className="text-4xl mb-2 grayscale">{badge.icon}</div>
                                        <h3 className="font-bold text-slate-400 text-sm">{badge.name}</h3>
                                        <p className="text-slate-500 text-xs mt-1">{badge.description}</p>
                                        <div className="mt-2 text-xs text-purple-400">
                                            {badge.points_required} pts requis
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    )}
                </div>
            )}

            {/* Leaderboard Tab */}
            {activeTab === 'leaderboard' && (
                <div className="space-y-4">
                    <h2 className="text-xl font-bold text-white flex items-center gap-2">
                        <Trophy className="text-yellow-400" />
                        Top 10 des meilleurs élèves
                    </h2>

                    <div className="space-y-2">
                        {leaderboard.leaderboard.map((student, index) => (
                            <div
                                key={index}
                                className={`flex items-center gap-4 p-4 rounded-xl transition-all ${index === 0 ? 'bg-gradient-to-r from-yellow-500/20 to-orange-500/20 border border-yellow-500/30' :
                                    index === 1 ? 'bg-gradient-to-r from-slate-400/20 to-slate-500/20 border border-slate-400/30' :
                                        index === 2 ? 'bg-gradient-to-r from-orange-700/20 to-orange-800/20 border border-orange-700/30' :
                                            'bg-slate-800/50 border border-slate-700/30'
                                    }`}
                            >
                                <div className={`w-10 h-10 rounded-full flex items-center justify-center font-bold text-lg ${index === 0 ? 'bg-yellow-500 text-white' :
                                    index === 1 ? 'bg-slate-400 text-white' :
                                        index === 2 ? 'bg-orange-700 text-white' :
                                            'bg-slate-700 text-slate-300'
                                    }`}>
                                    {index === 0 ? '🥇' : index === 1 ? '🥈' : index === 2 ? '🥉' : index + 1}
                                </div>

                                <div className="flex-1">
                                    <p className="font-semibold text-white">{student.username}</p>
                                    <p className="text-slate-500 text-sm">{student.badge_count || 0} badges</p>
                                </div>

                                <div className="flex items-center gap-2">
                                    <Zap className="text-yellow-400" size={18} />
                                    <span className="font-bold text-white">{student.points}</span>
                                    <span className="text-slate-500 text- sm">pts</span>
                                </div>
                            </div>
                        ))}
                    </div>

                    {/* My Rank */}
                    {leaderboard.my_rank && (
                        <div className="mt-6 p-4 bg-gradient-to-r from-purple-600/20 to-indigo-600/20 rounded-xl border border-purple-500/30">
                            <div className="flex items-center gap-4">
                                <div className="w-10 h-10 rounded-full bg-purple-600 flex items-center justify-center font-bold text-white">
                                    {leaderboard.my_rank.rank}
                                </div>
                                <div className="flex-1">
                                    <p className="font-bold text-white">Ta position</p>
                                    <p className="text-purple-300 text-sm">Continue pour monter dans le classement !</p>
                                </div>
                                <TrendingUp className="text-green-400" size={24} />
                            </div>
                        </div>
                    )}
                </div>
            )}

            {/* Challenges Tab */}
            {activeTab === 'challenges' && (
                <div className="space-y-4">
                    <h2 className="text-xl font-bold text-white flex items-center gap-2">
                        <Target className="text-purple-400" />
                        Défis de la semaine
                    </h2>

                    {challenges.active?.length > 0 ? (
                        <div className="grid gap-4">
                            {challenges.active.map((challenge, idx) => (
                                <div key={idx} className="bg-slate-800/50 rounded-2xl p-6 border border-slate-700/50">
                                    <div className="flex items-start justify-between mb-4">
                                        <div>
                                            <h3 className="font-bold text-white text-lg">{challenge.title}</h3>
                                            <p className="text-slate-400 text-sm mt-1">{challenge.description}</p>
                                        </div>
                                        <div className="bg-yellow-500/20 text-yellow-400 px-3 py-1 rounded-full text-sm font-semibold">
                                            +{challenge.reward_points} pts
                                        </div>
                                    </div>

                                    {/* Progress */}
                                    {challenge.joined ? (
                                        <div className="space-y-3">
                                            <div className="flex justify-between text-sm">
                                                <span className="text-slate-400">Progression</span>
                                                <span className="text-white font-semibold">
                                                    {challenge.exercises_completed}/{challenge.target_exercises}
                                                </span>
                                            </div>
                                            <div className="h-3 bg-slate-700 rounded-full overflow-hidden">
                                                <div
                                                    className="h-full bg-gradient-to-r from-purple-600 to-indigo-600 transition-all"
                                                    style={{ width: `${(challenge.exercises_completed / challenge.target_exercises) * 100}%` }}
                                                />
                                            </div>

                                            {!challenge.is_completed ? (
                                                <button
                                                    onClick={() => startChallengeSession(challenge)}
                                                    className="w-full mt-2 bg-slate-700 hover:bg-slate-600 text-white py-2 rounded-lg font-medium transition flex items-center justify-center gap-2"
                                                >
                                                    <Play size={16} className="text-green-400" fill="currentColor" />
                                                    Lancer une série d'exercices
                                                </button>
                                            ) : (
                                                <div className="flex items-center gap-2 text-green-400 mt-2">
                                                    <CheckCircle2 size={18} />
                                                    <span className="font-semibold">Défi complété !</span>
                                                </div>
                                            )}
                                        </div>
                                    ) : (
                                        <button
                                            onClick={() => joinChallenge(challenge.id)}
                                            className="w-full bg-gradient-to-r from-purple-600 to-indigo-600 py-3 rounded-xl text-white font-semibold hover:opacity-90 transition flex items-center justify-center gap-2"
                                        >
                                            Participer
                                            <ChevronRight size={18} />
                                        </button>
                                    )}

                                    {/* Dates */}
                                    <div className="flex items-center gap-2 mt-4 text-slate-500 text-sm">
                                        <Calendar size={14} />
                                        <span>Du {new Date(challenge.start_date).toLocaleDateString('fr-FR')} au {new Date(challenge.end_date).toLocaleDateString('fr-FR')}</span>
                                    </div>
                                </div>
                            ))}
                        </div>
                    ) : (
                        <div className="text-center py-12 bg-slate-800/30 rounded-2xl">
                            <Target size={48} className="mx-auto text-slate-600 mb-3" />
                            <p className="text-slate-400">Aucun défi actif pour le moment</p>
                            <p className="text-slate-500 text-sm mt-1">Reviens bientôt pour de nouveaux défis !</p>
                        </div>
                    )}
                </div>
            )}
        </div>
    );
};

export default Gamification;
