import { Flame, Award, Play, WifiOff, Zap } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

const Dashboard = () => {
    const { user } = useAuth();

    const openOfflineExercises = () => {
        const level = user?.classe_actuelle || 'CE2';
        window.open(`http://localhost:8000/cp/exercises/?level=${level}`, '_blank');
    };

    return (
        <div className="space-y-6 animate-fadeIn">
            {/* Welcome Banner */}
            <div className="bg-gradient-to-r from-blue-600 to-purple-600 rounded-2xl p-6 shadow-lg relative overflow-hidden">
                <div className="relative z-10">
                    <h1 className="text-3xl font-bold mb-2">Bonjour, {user?.username} ! 👋</h1>
                    <p className="text-blue-100 max-w-xl">
                        Prêt à apprendre de nouvelles choses aujourd'hui ?
                        Continue ta progression pour débloquer le badge "Expert".
                    </p>
                    <div className="flex gap-3 mt-6">
                        <button className="bg-white text-blue-600 px-6 py-2.5 rounded-xl font-bold shadow-md hover:bg-blue-50 transition-colors flex items-center gap-2">
                            <Play size={20} fill="currentColor" />
                            Reprendre la leçon
                        </button>
                        <button
                            onClick={openOfflineExercises}
                            className="bg-slate-900/30 text-white px-6 py-2.5 rounded-xl font-bold shadow-md hover:bg-slate-900/50 transition-colors flex items-center gap-2 border border-white/20"
                        >
                            <Zap size={20} />
                            Exercices Offline
                        </button>
                    </div>
                </div>
                {/* Background Pattern */}
                <div className="absolute right-0 top-0 h-full w-1/3 bg-gradient-to-l from-white/10 to-transparent skew-x-12" />
                <div className="absolute -bottom-10 -right-10 w-40 h-40 bg-purple-500/30 rounded-full blur-3xl" />
            </div>

            {/* Stats Grid */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div className="bg-slate-800/50 p-5 rounded-xl border border-slate-700/50 flex flex-col items-center justify-center text-center hover:bg-slate-800/80 transition-colors group">
                    <div className="bg-orange-500/10 p-3 rounded-full mb-3 group-hover:scale-110 transition-transform">
                        <Flame size={32} className="text-orange-500" />
                    </div>
                    <div className="text-3xl font-bold text-white mb-1">{user?.streak_days || 0}</div>
                    <div className="text-slate-400 text-sm">Jours de série</div>
                </div>

                <div className="bg-slate-800/50 p-5 rounded-xl border border-slate-700/50 flex flex-col items-center justify-center text-center hover:bg-slate-800/80 transition-colors group">
                    <div className="bg-yellow-500/10 p-3 rounded-full mb-3 group-hover:scale-110 transition-transform">
                        <Award size={32} className="text-yellow-500" />
                    </div>
                    <div className="text-3xl font-bold text-white mb-1">{user?.points || 0}</div>
                    <div className="text-slate-400 text-sm">Points totaux</div>
                </div>

                <div className="bg-slate-800/50 p-5 rounded-xl border border-slate-700/50 flex flex-col items-center justify-center text-center hover:bg-slate-800/80 transition-colors group">
                    {/* Badge placeholder */}
                    <div className="bg-purple-500/10 p-3 rounded-full mb-3 group-hover:scale-110 transition-transform">
                        <div className="w-8 h-8 rounded-full bg-purple-500/40" />
                    </div>
                    <div className="text-xl font-bold text-white mb-1">Novice</div>
                    <div className="text-slate-400 text-sm">Badge actuel</div>
                </div>
            </div>

            {/* Offline Exercises Section */}
            <div>
                <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
                    <span className="w-1 h-6 bg-green-500 rounded-full"></span>
                    Mode Hors Ligne
                </h2>
                <div
                    onClick={openOfflineExercises}
                    className="bg-gradient-to-r from-green-600/20 to-emerald-600/20 rounded-xl p-6 border border-green-500/30 hover:border-green-500/50 cursor-pointer transition-all hover:scale-[1.01] group"
                >
                    <div className="flex items-center justify-between">
                        <div className="flex items-center gap-4">
                            <div className="bg-green-500/20 p-4 rounded-xl group-hover:scale-110 transition-transform">
                                <WifiOff size={28} className="text-green-400" />
                            </div>
                            <div>
                                <h3 className="text-lg font-bold text-white">Exercices sans connexion</h3>
                                <p className="text-slate-400 text-sm">Maths, Français - Tous niveaux (CE2 → Terminale)</p>
                            </div>
                        </div>
                        <div className="text-green-400 font-semibold flex items-center gap-2">
                            Démarrer <Zap size={18} />
                        </div>
                    </div>
                </div>
            </div>

            {/* Recent Activity Section */}
            <div>
                <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
                    <span className="w-1 h-6 bg-blue-500 rounded-full"></span>
                    Activité Récente
                </h2>
                <div className="bg-slate-800/30 rounded-xl p-6 text-center text-slate-500 border border-slate-700/30 border-dashed">
                    Aucune activité récente. Commence une leçon !
                </div>
            </div>
        </div>
    );
};

export default Dashboard;

