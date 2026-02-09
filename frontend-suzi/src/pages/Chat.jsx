import { useState, useEffect, useRef } from 'react';
import { useLocation } from 'react-router-dom';
import { Send, User, Loader2, Sparkles } from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import 'katex/dist/katex.min.css';
import api from '../api/axios';
import { useAuth } from '../context/AuthContext';

// Component to render messages with LaTeX and Markdown support
const MessageContent = ({ content, isUser }) => {
    if (isUser) {
        return <p className="whitespace-pre-wrap leading-relaxed">{content}</p>;
    }

    return (
        <div className="prose prose-invert prose-sm max-w-none">
            <ReactMarkdown
                remarkPlugins={[remarkMath]}
                rehypePlugins={[rehypeKatex]}
                components={{
                    // Style paragraphs
                    p: ({ children }) => (
                        <p className="mb-2 last:mb-0 leading-relaxed">{children}</p>
                    ),
                    // Style lists
                    ul: ({ children }) => (
                        <ul className="list-disc pl-4 mb-2 space-y-1">{children}</ul>
                    ),
                    ol: ({ children }) => (
                        <ol className="list-decimal pl-4 mb-2 space-y-1">{children}</ol>
                    ),
                    li: ({ children }) => (
                        <li className="text-slate-200">{children}</li>
                    ),
                    // Style bold text
                    strong: ({ children }) => (
                        <strong className="font-bold text-white">{children}</strong>
                    ),
                    // Style code blocks
                    code: ({ inline, children }) => (
                        inline
                            ? <code className="bg-slate-700 px-1 rounded text-pink-300">{children}</code>
                            : <pre className="bg-slate-900 p-3 rounded-lg overflow-x-auto"><code>{children}</code></pre>
                    ),
                }}
            >
                {content}
            </ReactMarkdown>
        </div>
    );
};

const Chat = () => {
    const location = useLocation();
    const { user } = useAuth();
    const lesson = location.state?.lesson;

    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const [conversationId, setConversationId] = useState(null);
    const messagesEndRef = useRef(null);

    // Initial greeting
    useEffect(() => {
        const greeting = lesson
            ? `Salut ${user?.username || 'toi'} ! 👋 On va étudier "**${lesson.title || lesson.titre}**" ensemble. Pose-moi toutes tes questions !`
            : `Salut ${user?.username || 'toi'} ! 👋 Je suis **Suzi**, ta tutrice IA. Pose-moi n'importe quelle question en maths, français, sciences... Je suis là pour t'aider !`;

        setMessages([{ role: 'assistant', content: greeting }]);

        // Create a new conversation
        createConversation();
    }, [lesson, user]);

    // Auto-scroll to bottom
    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages]);

    const createConversation = async () => {
        try {
            const response = await api.post('/conversations/', {
                title: lesson ? `Leçon: ${lesson.title || lesson.titre}` : 'Nouvelle conversation'
            });
            setConversationId(response.data.id);
        } catch (err) {
            console.error("Failed to create conversation", err);
        }
    };

    const sendMessage = async (e) => {
        e.preventDefault();
        if (!input.trim() || loading) return;

        const userMessage = input.trim();
        setInput('');
        setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
        setLoading(true);

        try {
            // If no conversation exists, create one first
            let convId = conversationId;
            if (!convId) {
                const convResponse = await api.post('/conversations/', {
                    title: userMessage.substring(0, 50)
                });
                convId = convResponse.data.id;
                setConversationId(convId);
            }

            // Send message to conversation
            const response = await api.post(`/conversations/${convId}/ask/`, {
                question: userMessage
            });

            const assistantContent = response.data.assistant_message?.content ||
                response.data.response ||
                "Je n'ai pas compris, peux-tu reformuler ?";

            setMessages(prev => [...prev, {
                role: 'assistant',
                content: assistantContent
            }]);
        } catch (err) {
            console.error("Chat error", err);
            setMessages(prev => [...prev, {
                role: 'assistant',
                content: "Oups ! J'ai eu un petit problème. Réessaie dans quelques secondes. 🔄"
            }]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="flex flex-col h-[calc(100vh-120px)] max-h-[800px]">
            {/* Header */}
            <div className="flex items-center gap-3 pb-4 border-b border-slate-700/50 mb-4">
                <div className="relative">
                    {/* Suzi Avatar - Female tutor */}
                    <div className="w-12 h-12 rounded-full shadow-lg shadow-purple-500/30 overflow-hidden">
                        <img src="/suzi.png" alt="Suzi" className="w-full h-full object-cover" />
                    </div>
                    <div className="absolute -bottom-1 -right-1 w-4 h-4 bg-green-500 rounded-full border-2 border-slate-900"></div>
                </div>
                <div>
                    <h2 className="text-lg font-bold text-white flex items-center gap-2">
                        Suzi
                        <Sparkles size={16} className="text-yellow-400" />
                    </h2>
                    <p className="text-slate-400 text-xs">
                        {lesson ? `📖 ${lesson.title || lesson.titre}` : 'Ta tutrice IA disponible 24/7'}
                    </p>
                </div>
            </div>

            {/* Messages Area */}
            <div className="flex-1 overflow-y-auto space-y-4 pr-2 custom-scrollbar">
                {messages.map((msg, idx) => (
                    <div
                        key={idx}
                        className={`flex items-start gap-3 ${msg.role === 'user' ? 'flex-row-reverse' : ''}`}
                    >
                        {/* Avatar */}
                        {msg.role === 'user' ? (
                            <div className="shrink-0 p-2 rounded-full bg-indigo-500/20 text-indigo-400">
                                <User size={18} />
                            </div>
                        ) : (
                            <div className="shrink-0 w-9 h-9 rounded-full overflow-hidden">
                                <img src="/suzi.png" alt="Suzi" className="w-full h-full object-cover" />
                            </div>
                        )}

                        {/* Message Bubble */}
                        <div className={`max-w-[80%] p-4 rounded-2xl ${msg.role === 'user'
                            ? 'bg-indigo-600 text-white rounded-br-sm'
                            : 'bg-slate-800 text-slate-200 rounded-bl-sm border border-slate-700/50'
                            }`}>
                            <MessageContent content={msg.content} isUser={msg.role === 'user'} />
                        </div>
                    </div>
                ))}

                {/* Typing Indicator */}
                {loading && (
                    <div className="flex items-start gap-3">
                        <div className="w-9 h-9 rounded-full overflow-hidden">
                            <img src="/suzi.png" alt="Suzi" className="w-full h-full object-cover" />
                        </div>
                        <div className="bg-slate-800 p-4 rounded-2xl rounded-bl-sm border border-slate-700/50">
                            <div className="flex gap-1">
                                <div className="w-2 h-2 bg-slate-500 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                                <div className="w-2 h-2 bg-slate-500 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                                <div className="w-2 h-2 bg-slate-500 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
                            </div>
                        </div>
                    </div>
                )}

                <div ref={messagesEndRef} />
            </div>

            {/* Input Area */}
            <form onSubmit={sendMessage} className="mt-4 pt-4 border-t border-slate-700/50">
                <div className="flex gap-3">
                    <input
                        type="text"
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        placeholder="Pose ta question à Suzi..."
                        disabled={loading}
                        className="flex-1 bg-slate-800/50 border border-slate-700 text-white rounded-xl py-3 px-4 focus:outline-none focus:ring-2 focus:ring-purple-500/50 focus:border-purple-500 transition-all placeholder:text-slate-500 disabled:opacity-50"
                    />
                    <button
                        type="submit"
                        disabled={loading || !input.trim()}
                        className="bg-gradient-to-r from-pink-500 to-purple-600 hover:from-pink-400 hover:to-purple-500 text-white p-3 rounded-xl shadow-lg shadow-purple-500/20 disabled:opacity-50 disabled:cursor-not-allowed transition-all hover:scale-105 active:scale-95"
                    >
                        {loading ? <Loader2 size={20} className="animate-spin" /> : <Send size={20} />}
                    </button>
                </div>
                <p className="text-slate-500 text-xs text-center mt-2">
                    Suzi supporte les formules mathématiques ($x^2$, fractions, etc.)
                </p>
            </form>
        </div>
    );
};

export default Chat;
