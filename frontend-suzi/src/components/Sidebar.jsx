import { NavLink } from 'react-router-dom';
import { Home, BookOpen, MessageCircle, FileText, Trophy, Settings, LogOut, X } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

const Sidebar = ({ onClose }) => {
    const { logout } = useAuth();

    const navItems = [
        { icon: <Home size={20} />, label: "Tableau de Bord", path: "/dashboard" },
        { icon: <BookOpen size={20} />, label: "Leçons", path: "/lessons" },
        { icon: <MessageCircle size={20} />, label: "Chat Tuteur", path: "/chat" },
        { icon: <FileText size={20} />, label: "Exercices", path: "/exercises" },
        { icon: <Trophy size={20} />, label: "Gamification", path: "/gamification" },
    ];

    const handleLinkClick = () => {
        if (onClose) onClose();
    };

    return (
        <aside className="h-full bg-slate-900 border-r border-slate-800/50 flex flex-col p-4 shadow-xl select-none relative">

            {/* Mobile Close Button */}
            {onClose && (
                <button
                    onClick={onClose}
                    className="absolute right-4 top-4 md:hidden text-slate-400 hover:text-white"
                >
                    <X size={24} />
                </button>
            )}

            <div className="flex items-center gap-3 mb-8 px-2 select-none">
                <div className="bg-gradient-to-br from-blue-500 to-purple-600 w-10 h-10 rounded-xl flex items-center justify-center shadow-lg shadow-blue-500/20 transform rotate-3">
                    <span className="text-white font-bold text-xl">S</span>
                </div>
                <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-400 tracking-tight">
                    SUZI
                </h1>
            </div>

            <nav className="flex-1 space-y-1.5 overflow-y-auto custom-scrollbar">
                {navItems.map((item) => (
                    <NavLink
                        key={item.path}
                        to={item.path}
                        onClick={handleLinkClick}
                        className={({ isActive }) =>
                            `flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-200 group relative overflow-hidden ${isActive
                                ? 'bg-blue-600/10 text-blue-400 font-medium shadow-inner border border-blue-500/20'
                                : 'text-slate-400 hover:bg-slate-800 hover:text-slate-200'
                            }`
                        }
                    >
                        {({ isActive }) => (
                            <>
                                {isActive && (
                                    <div className="absolute left-0 top-0 bottom-0 w-1 bg-blue-500 rounded-r-full" />
                                )}
                                <span className={isActive ? 'text-blue-400' : 'text-slate-500 group-hover:text-slate-300 transition-colors'}>
                                    {item.icon}
                                </span>
                                <span>{item.label}</span>
                            </>
                        )}
                    </NavLink>
                ))}
            </nav>

            <div className="pt-4 mt-4 border-t border-slate-800">
                <NavLink
                    to="/settings"
                    onClick={handleLinkClick}
                    className="flex items-center gap-3 px-4 py-3 rounded-xl hover:bg-slate-800 hover:text-white transition-colors text-sm text-slate-400 mb-1"
                >
                    <Settings size={18} />
                    <span>Paramètres</span>
                </NavLink>

                <button
                    onClick={logout}
                    className="w-full flex items-center gap-3 px-4 py-3 rounded-xl bg-red-500/5 hover:bg-red-500/10 text-red-400 hover:text-red-300 transition-colors text-sm font-medium border border-red-500/10 hover:border-red-500/20"
                >
                    <LogOut size={18} />
                    <span>Déconnexion</span>
                </button>
            </div>
        </aside>
    );
};

export default Sidebar;
