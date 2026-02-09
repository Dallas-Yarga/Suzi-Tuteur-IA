import { useState } from 'react';
import { Outlet, useLocation } from 'react-router-dom';
import Sidebar from './Sidebar';
import { Menu, Star, User, WifiOff, RefreshCw, Cloud } from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import useOnlineStatus from '../hooks/useOnlineStatus';

const Layout = () => {
    const [sidebarOpen, setSidebarOpen] = useState(false);
    const { user, logout } = useAuth();
    const location = useLocation();
    const { isOnline, isSyncing, pendingCount, syncNow } = useOnlineStatus();

    // Mapping path to title
    const pageTitles = {
        '/dashboard': 'Tableau de Bord',
        '/lessons': 'Leçons',
        '/chat': 'Chat Tuteur',
        '/exercises': 'Exercices',
        '/gamification': 'Gamification',
        '/settings': 'Paramètres'
    };

    return (
        <div className="flex h-screen bg-slate-950 text-white overflow-hidden">
            {/* Sidebar Desktop */}
            <div className="hidden md:block w-64 shrink-0 transition-transform duration-300">
                <Sidebar />
            </div>

            {/* Content Area */}
            <main className="flex-1 overflow-auto bg-gradient-to-br from-slate-900 to-slate-950 p-4 relative">

                {/* Mobile Header */}
                <header className="flex items-center justify-between mb-6 md:mb-8 sticky top-0 z-40 bg-slate-900/80 backdrop-blur-md p-4 rounded-xl shadow-lg border border-slate-800">
                    <div className="flex items-center gap-4">
                        <button
                            className="p-2 hover:bg-slate-800 rounded-lg md:hidden"
                            onClick={() => setSidebarOpen(!sidebarOpen)}
                        >
                            <Menu size={24} />
                        </button>
                        <h2 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-400">
                            {pageTitles[location.pathname] || 'Suzi Tuteur'}
                        </h2>
                    </div>

                    <div className="flex items-center gap-4">
                        {/* Offline/Online Status Indicator */}
                        {!isOnline ? (
                            <div className="flex items-center gap-2 bg-orange-500/10 px-3 py-1.5 rounded-full border border-orange-500/20 text-orange-400 text-sm font-medium animate-pulse">
                                <WifiOff size={16} />
                                <span className="hidden sm:inline">Hors ligne</span>
                            </div>
                        ) : pendingCount > 0 ? (
                            <button
                                onClick={syncNow}
                                disabled={isSyncing}
                                className="flex items-center gap-2 bg-blue-500/10 px-3 py-1.5 rounded-full border border-blue-500/20 text-blue-400 text-sm font-medium hover:bg-blue-500/20 transition-colors"
                            >
                                <RefreshCw size={16} className={isSyncing ? 'animate-spin' : ''} />
                                <span className="hidden sm:inline">{isSyncing ? 'Sync...' : `${pendingCount} en attente`}</span>
                            </button>
                        ) : (
                            <div className="hidden sm:flex items-center gap-2 bg-green-500/10 px-2 py-1.5 rounded-full border border-green-500/20 text-green-400 text-sm">
                                <Cloud size={14} />
                            </div>
                        )}

                        <div className="hidden sm:flex items-center gap-2 bg-yellow-500/10 px-3 py-1.5 rounded-full border border-yellow-500/20 text-yellow-400 text-sm font-medium">
                            <Star size={16} className="fill-yellow-400" />
                            <span>{user?.points || 0} pts</span>
                        </div>

                        <div className="flex items-center gap-3 cursor-pointer group hover:bg-slate-800/50 p-1.5 rounded-lg transition-colors" onClick={logout}>
                            <div className="w-10 h-10 rounded-full bg-slate-800 flex items-center justify-center overflow-hidden border border-slate-700">
                                {user?.avatar_image ? (
                                    <img src={user.avatar_image} alt="Avatar" className="w-full h-full object-cover" />
                                ) : (user?.avatar && user.avatar !== 'default' && user.avatar !== 'custom') ? (
                                    <span className="text-xl">{user.avatar}</span>
                                ) : (
                                    <User size={20} className="text-slate-400" />
                                )}
                            </div>
                            <div className="hidden md:block text-right leading-tight">
                                <div className="font-semibold text-sm">{user?.username || 'Élève'}</div>
                                <div className="text-xs text-slate-500">{user?.classe_actuelle || user?.niveau_scolaire || 'Niveau 1'}</div>
                            </div>
                        </div>
                    </div>
                </header>

                {/* Main Content */}
                <div className="bg-slate-900/40 rounded-2xl border border-slate-800/50 p-6 shadow-xl min-h-[calc(100vh-140px)]">
                    <Outlet />
                </div>

            </main>

            {/* Mobile Sidebar Overlay */}
            {sidebarOpen && (
                <div
                    className="fixed inset-0 bg-slate-950/80 z-50 md:hidden"
                    onClick={() => setSidebarOpen(false)}
                >
                    <div
                        className="absolute left-0 top-0 h-full w-64 bg-slate-900 shadow-2xl animate-slideIn"
                        onClick={(e) => e.stopPropagation()}
                    >
                        <Sidebar onClose={() => setSidebarOpen(false)} />
                    </div>
                </div>
            )}
        </div>
    );
};

export default Layout;
