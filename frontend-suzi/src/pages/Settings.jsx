import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';
import {
    User, Settings as SettingsIcon, Shield, LogOut,
    Volume2, VolumeX, Moon, Sun, Save, Loader2,
    CheckCircle2, AlertCircle, Camera
} from 'lucide-react';

const Settings = () => {
    const { user, updateUser, logout } = useAuth();
    const [loading, setLoading] = useState(false);
    const [avatarFile, setAvatarFile] = useState(null);
    const [previewUrl, setPreviewUrl] = useState(null);
    const [success, setSuccess] = useState('');
    const [error, setError] = useState('');
    const [activeTab, setActiveTab] = useState('profile');

    // Profile State
    const [formData, setFormData] = useState({
        first_name: '',
        last_name: '',
        email: '',
        avatar: '👨‍🎓'
    });

    // Preferences State
    const [preferences, setPreferences] = useState({
        sound_enabled: true,
        dark_mode: true
    });

    // Password State
    const [passData, setPassData] = useState({
        current_password: '',
        new_password: '',
        confirm_password: ''
    });

    // Available Avatars
    const avatars = ['👨‍🎓', '👩‍🎓', '🦸‍♂️', '🦸‍♀️', '🧙‍♂️', '🥷', '🦁', '🐯', '🐼', '🐨', '🦊', '🐶', '🐱', '🦄', '🐲', '🚀', '⭐', '💻', '🎮', '🎨'];

    useEffect(() => {
        if (user) {
            setFormData({
                first_name: user.first_name || '',
                last_name: user.last_name || '',
                email: user.email || '',
                avatar: user.avatar || '👨‍🎓'
            });

            if (user.avatar_image) {
                setPreviewUrl(user.avatar_image);
                setFormData(prev => ({ ...prev, avatar: 'custom' }));
            }

            // Load preferences from localStorage or user profile
            const savedSound = localStorage.getItem('sound_enabled') !== 'false';
            const savedTheme = localStorage.getItem('theme') !== 'light';
            setPreferences({
                sound_enabled: savedSound,
                dark_mode: savedTheme
            });
        }
    }, [user]);

    const handleProfileUpdate = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError('');
        setSuccess('');

        try {
            const data = new FormData();
            if (formData.first_name) data.append('first_name', formData.first_name);
            if (formData.last_name) data.append('last_name', formData.last_name);

            // Si on a un fichier, on l'envoie
            if (avatarFile) {
                data.append('avatar_image', avatarFile);
                // On peut aussi dire que avatar='custom' ou laisser l'avatar actuel
            } else {
                // Si pas de fichier, on envoie l'emoji choisi
                data.append('avatar', formData.avatar);
            }

            const response = await api.patch('/students/me/', data);
            setSuccess('Profil mis à jour avec succès !');
            updateUser(response.data);

            // Reset file input if successful
            setAvatarFile(null);
        } catch (err) {
            console.error(err);
            const errorMsg = err.response?.data
                ? (typeof err.response.data === 'string' ? err.response.data :
                    err.response.data.detail ? err.response.data.detail :
                        Object.entries(err.response.data).map(([k, v]) => `${k}: ${v}`).join(', '))
                : 'Erreur lors de la mise à jour du profil.';
            setError(errorMsg);
        } finally {
            setLoading(false);
        }
    };

    const handlePreferenceChange = (key) => {
        setPreferences(prev => {
            const newState = { ...prev, [key]: !prev[key] };

            // Apply changes
            if (key === 'sound_enabled') {
                localStorage.setItem('sound_enabled', newState.sound_enabled);
            } else if (key === 'dark_mode') {
                localStorage.setItem('theme', newState.dark_mode ? 'dark' : 'light');
                if (newState.dark_mode) {
                    document.documentElement.classList.add('dark');
                } else {
                    document.documentElement.classList.remove('dark');
                }
            }
            return newState;
        });
    };

    const handlePasswordUpdate = async (e) => {
        e.preventDefault();
        if (passData.new_password !== passData.confirm_password) {
            setError('Les mots de passe ne correspondent pas.');
            return;
        }

        setLoading(true);
        setError('');
        setSuccess('');

        try {
            // Utiliser le même endpoint PATCH /student/me/ avec le champ password
            await api.patch('/student/me/', { password: passData.new_password });
            setSuccess('Mot de passe modifié avec succès !');
            setPassData({ current_password: '', new_password: '', confirm_password: '' });
        } catch (err) {
            setError('Erreur lors de la modification du mot de passe.');
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const tabs = [
        { id: 'profile', label: 'Mon Profil', icon: User },
        { id: 'preferences', label: 'Préférences', icon: SettingsIcon },
        { id: 'account', label: 'Compte & Sécurité', icon: Shield }
    ];

    return (
        <div className="max-w-4xl mx-auto space-y-6">
            <h1 className="text-2xl font-bold text-white flex items-center gap-2">
                <SettingsIcon className="text-purple-400" />
                Paramètres
            </h1>

            {/* Tabs Navigation */}
            <div className="flex gap-2 bg-slate-800/50 p-1 rounded-xl overflow-x-auto">
                {tabs.map(tab => (
                    <button
                        key={tab.id}
                        onClick={() => { setActiveTab(tab.id); setError(''); setSuccess(''); }}
                        className={`flex-1 flex items-center justify-center gap-2 py-3 px-4 rounded-lg font-semibold transition-all whitespace-nowrap ${activeTab === tab.id
                            ? 'bg-gradient-to-r from-purple-600 to-indigo-600 text-white shadow-lg'
                            : 'text-slate-400 hover:text-white hover:bg-slate-700/50'
                            }`}
                    >
                        <tab.icon size={18} />
                        {tab.label}
                    </button>
                ))}
            </div>

            {/* Content Area */}
            <div className="bg-slate-800/50 rounded-2xl p-6 md:p-8 border border-slate-700/50">

                {/* Status Messages */}
                {success && (
                    <div className="mb-6 p-4 bg-green-500/20 border border-green-500/50 rounded-xl flex items-center gap-2 text-green-400">
                        <CheckCircle2 size={20} />
                        {success}
                    </div>
                )}
                {error && (
                    <div className="mb-6 p-4 bg-red-500/20 border border-red-500/50 rounded-xl flex items-center gap-2 text-red-400">
                        <AlertCircle size={20} />
                        {error}
                    </div>
                )}

                {/* PROFILE TAB */}
                {activeTab === 'profile' && (
                    <form onSubmit={handleProfileUpdate} className="space-y-8">
                        {/* Avatar Selection */}
                        <div>
                            <label className="block text-slate-400 text-sm font-semibold mb-4">Avatar</label>

                            {/* File Upload Preview */}
                            <div className="flex items-center gap-6 mb-6">
                                <div className="relative group">
                                    <div className="w-24 h-24 rounded-full bg-slate-700 flex items-center justify-center overflow-hidden ring-4 ring-slate-800 shadow-xl">
                                        {previewUrl ? (
                                            <img src={previewUrl} alt="Preview" className="w-full h-full object-cover" />
                                        ) : (
                                            <span className="text-4xl">{formData.avatar}</span>
                                        )}
                                    </div>
                                    <label htmlFor="avatar-upload" className="absolute bottom-0 right-0 bg-purple-600 hover:bg-purple-500 p-2 rounded-full cursor-pointer shadow-lg transition-transform hover:scale-110">
                                        <Camera size={16} className="text-white" />
                                        <input
                                            id="avatar-upload"
                                            type="file"
                                            accept="image/*"
                                            className="hidden"
                                            onChange={(e) => {
                                                const file = e.target.files[0];
                                                if (file) {
                                                    setAvatarFile(file);
                                                    setPreviewUrl(URL.createObjectURL(file));
                                                    setFormData(prev => ({ ...prev, avatar: 'custom' }));
                                                }
                                            }}
                                        />
                                    </label>
                                </div>
                                <div className="text-sm text-slate-400">
                                    <p>Choisis un émoji ou télécharge ta photo.</p>
                                    <p className="text-xs mt-1 text-slate-500">JPG, PNG ou GIF max 2MB.</p>
                                </div>
                            </div>

                            <div className="flex flex-wrap gap-3">
                                {avatars.map(av => (
                                    <button
                                        key={av}
                                        type="button"
                                        onClick={() => {
                                            setFormData({ ...formData, avatar: av });
                                            setAvatarFile(null);
                                            setPreviewUrl(null);
                                        }}
                                        className={`w-12 h-12 text-2xl rounded-xl flex items-center justify-center transition-all ${formData.avatar === av && !avatarFile
                                            ? 'bg-purple-600 ring-2 ring-purple-400 ring-offset-2 ring-offset-slate-900 scale-110'
                                            : 'bg-slate-700/50 hover:bg-slate-600'
                                            }`}
                                    >
                                        {av}
                                    </button>
                                ))}
                            </div>
                        </div>

                        <div className="grid md:grid-cols-2 gap-6">
                            <div>
                                <label className="block text-slate-400 text-sm font-semibold mb-2">Prénom</label>
                                <input
                                    type="text"
                                    value={formData.first_name}
                                    onChange={(e) => setFormData({ ...formData, first_name: e.target.value })}
                                    className="w-full bg-slate-900/50 border border-slate-700 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-purple-500 transition"
                                />
                            </div>
                            <div>
                                <label className="block text-slate-400 text-sm font-semibold mb-2">Nom</label>
                                <input
                                    type="text"
                                    value={formData.last_name}
                                    onChange={(e) => setFormData({ ...formData, last_name: e.target.value })}
                                    className="w-full bg-slate-900/50 border border-slate-700 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-purple-500 transition"
                                />
                            </div>
                        </div>

                        <div>
                            <label className="block text-slate-400 text-sm font-semibold mb-2">Email</label>
                            <input
                                type="email"
                                value={formData.email}
                                disabled
                                className="w-full bg-slate-900/30 border border-slate-800 rounded-xl px-4 py-3 text-slate-500 cursor-not-allowed"
                            />
                            <p className="text-xs text-slate-500 mt-1">L'email ne peut pas être modifié.</p>
                        </div>

                        <button
                            type="submit"
                            disabled={loading}
                            className="bg-purple-600 hover:bg-purple-500 text-white px-6 py-3 rounded-xl font-semibold transition flex items-center gap-2 disabled:opacity-50"
                        >
                            {loading ? <Loader2 className="animate-spin" size={20} /> : <Save size={20} />}
                            Sauvegarder les modifications
                        </button>
                    </form>
                )}

                {/* PREFERENCES TAB */}
                {activeTab === 'preferences' && (
                    <div className="space-y-6">
                        <div className="flex items-center justify-between p-4 bg-slate-900/50 rounded-xl border border-slate-700">
                            <div className="flex items-center gap-4">
                                <div className={`p-3 rounded-xl ${preferences.sound_enabled ? 'bg-green-500/20 text-green-400' : 'bg-slate-700/50 text-slate-400'}`}>
                                    {preferences.sound_enabled ? <Volume2 size={24} /> : <VolumeX size={24} />}
                                </div>
                                <div>
                                    <h3 className="font-semibold text-white">Effets sonores & Lecture</h3>
                                    <p className="text-slate-400 text-sm">Activer la lecture automatique des messages et les sons.</p>
                                </div>
                            </div>
                            <button
                                onClick={() => handlePreferenceChange('sound_enabled')}
                                className={`w-14 h-8 rounded-full transition-colors relative ${preferences.sound_enabled ? 'bg-purple-600' : 'bg-slate-700'}`}
                            >
                                <div className={`absolute top-1 w-6 h-6 rounded-full bg-white transition-transform ${preferences.sound_enabled ? 'left-7' : 'left-1'}`} />
                            </button>
                        </div>

                        <div className="flex items-center justify-between p-4 bg-slate-900/50 rounded-xl border border-slate-700">
                            <div className="flex items-center gap-4">
                                <div className={`p-3 rounded-xl ${preferences.dark_mode ? 'bg-indigo-500/20 text-indigo-400' : 'bg-yellow-500/20 text-yellow-400'}`}>
                                    {preferences.dark_mode ? <Moon size={24} /> : <Sun size={24} />}
                                </div>
                                <div>
                                    <h3 className="font-semibold text-white">Apparence</h3>
                                    <p className="text-slate-400 text-sm">{preferences.dark_mode ? 'Mode Sombre activé' : 'Mode Clair activé'}</p>
                                </div>
                            </div>
                            <button
                                onClick={() => handlePreferenceChange('dark_mode')}
                                className={`w-14 h-8 rounded-full transition-colors relative ${preferences.dark_mode ? 'bg-purple-600' : 'bg-slate-700'}`}
                            >
                                <div className={`absolute top-1 w-6 h-6 rounded-full bg-white transition-transform ${preferences.dark_mode ? 'left-7' : 'left-1'}`} />
                            </button>
                        </div>
                    </div>
                )}

                {/* ACCOUNT TAB */}
                {activeTab === 'account' && (
                    <div className="space-y-8">
                        <form onSubmit={handlePasswordUpdate} className="space-y-6">
                            <h3 className="text-lg font-semibold text-white mb-4">Changer le mot de passe</h3>

                            <div className="grid md:grid-cols-2 gap-6">
                                <div>
                                    <label className="block text-slate-400 text-sm font-semibold mb-2">Nouveau mot de passe</label>
                                    <input
                                        type="password"
                                        value={passData.new_password}
                                        onChange={(e) => setPassData({ ...passData, new_password: e.target.value })}
                                        className="w-full bg-slate-900/50 border border-slate-700 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-purple-500 transition"
                                        placeholder="••••••••"
                                    />
                                </div>
                                <div>
                                    <label className="block text-slate-400 text-sm font-semibold mb-2">Confirmer le mot de passe</label>
                                    <input
                                        type="password"
                                        value={passData.confirm_password}
                                        onChange={(e) => setPassData({ ...passData, confirm_password: e.target.value })}
                                        className="w-full bg-slate-900/50 border border-slate-700 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-purple-500 transition"
                                        placeholder="••••••••"
                                    />
                                </div>
                            </div>

                            <button
                                type="submit"
                                disabled={loading || !passData.new_password}
                                className="bg-slate-700 hover:bg-slate-600 text-white px-6 py-3 rounded-xl font-semibold transition flex items-center gap-2 disabled:opacity-50"
                            >
                                {loading ? <Loader2 className="animate-spin" size={20} /> : <Shield size={20} />}
                                Mettre à jour le mot de passe
                            </button>
                        </form>

                        <div className="pt-8 border-t border-slate-700">
                            <h3 className="text-lg font-semibold text-red-400 mb-4">Zone de danger</h3>
                            <button
                                onClick={logout}
                                className="w-full md:w-auto bg-red-500/10 hover:bg-red-500/20 text-red-400 border border-red-500/50 px-6 py-4 rounded-xl font-semibold transition flex items-center justify-center gap-2"
                            >
                                <LogOut size={20} />
                                Se déconnecter de la session
                            </button>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
};

export default Settings;
