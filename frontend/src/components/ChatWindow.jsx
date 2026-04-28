import React, { useState, useRef, useEffect } from 'react';
import { sendMessage } from '../services/api';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { Bot, User, Database, Copy, Check, Table, MessageSquare, Sparkles } from 'lucide-react';

const ChatWindow = () => {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [isLoading, setIsLoading] = useState(false);
    const messagesEndRef = useRef(null);

    const [isCopied, setIsCopied] = useState(false);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(scrollToBottom, [messages]);

    const copyToClipboard = (text) => {
        navigator.clipboard.writeText(text);
        setIsCopied(true);
        setTimeout(() => setIsCopied(false), 2000);
    };

    const handleSend = async () => {
        if (!input.trim()) return;

        const userMessage = { text: input, sender: 'user' };
        setMessages(prev => [...prev, userMessage]);
        setInput('');
        setIsLoading(true);

        try {
            const data = await sendMessage(userMessage.text);
            const botMessage = {
                text: data.response,
                sender: 'bot',
                sql: data.sql,
                intent: data.intent,
                results: data.data // Add structured results
            };
            setMessages(prev => [...prev, botMessage]);
        } catch (error) {
            setMessages(prev => [...prev, { text: "Error: Could not get response.", sender: 'bot' }]);
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="flex flex-col h-full w-full max-w-3xl mx-auto">
            {/* Chat Area */}
            <div className="flex-1 overflow-y-auto px-4 py-8 space-y-8 scroll-smooth">
                {messages.length === 0 && (
                    <div className="h-full flex flex-col items-center justify-center text-gpt-text-muted animate-fade-in">
                        <div className="w-12 h-12 bg-gpt-surface rounded-full flex items-center justify-center mb-4 border border-gpt-border">
                            <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6 text-primary" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                            </svg>
                        </div>
                        <h2 className="text-2xl font-semibold text-gpt-text-main mb-2">How can I help you today?</h2>
                        <p className="text-sm opacity-60">Query your database using natural language</p>
                    </div>
                )}

                {messages.map((msg, index) => (
                    <div key={index} className={`flex w-full ${msg.sender === 'user' ? 'justify-end' : 'justify-start'} animate-fade-in`}>
                        <div className={`group relative flex gap-4 w-full p-6 rounded-2xl transition-all duration-300 ${msg.sender === 'user'
                            ? 'max-w-[85%] bg-gpt-user-msg ml-auto border border-gpt-border shadow-sm'
                            : 'max-w-full bg-gpt-bot-msg'
                            }`}>
                            {msg.sender === 'bot' && (
                                <div className="flex-shrink-0 w-9 h-9 rounded-lg bg-primary/10 border border-primary/20 flex items-center justify-center mt-1">
                                    <Sparkles className="h-5 w-5 text-primary" />
                                </div>
                            )}
                            {msg.sender === 'user' && (
                                <div className="flex-shrink-0 w-9 h-9 rounded-lg bg-gpt-surface border border-gpt-border flex items-center justify-center mt-1 order-last">
                                    <User className="h-5 w-5 text-gpt-text-muted" />
                                </div>
                            )}
                            <div className="flex-1 space-y-5 overflow-hidden">
                                <div className={`text-gpt-text-main leading-relaxed prose prose-invert prose-p:leading-relaxed prose-pre:bg-black/50 prose-pre:border prose-pre:border-gpt-border max-w-none ${msg.sender === 'user' ? 'text-right' : ''}`}>
                                    {msg.sender === 'bot' ? (
                                        <ReactMarkdown remarkPlugins={[remarkGfm]}>
                                            {msg.text}
                                        </ReactMarkdown>
                                    ) : (
                                        msg.text
                                    )}
                                </div>

                                {msg.intent === 'SQL' && msg.sql && (
                                    <div className="bg-[#0d0d0d] rounded-xl border border-gpt-border overflow-hidden">
                                        <div className="bg-gpt-surface/50 px-4 py-2 border-b border-gpt-border flex justify-between items-center">
                                            <div className="flex items-center gap-2">
                                                <Database className="w-3.5 h-3.5 text-gpt-text-muted" />
                                                <span className="text-xs font-mono text-gpt-text-muted uppercase tracking-wider">SQL Query</span>
                                            </div>
                                            <button
                                                onClick={() => copyToClipboard(msg.sql)}
                                                className="p-1.5 hover:bg-white/10 rounded-md transition-colors text-gpt-text-muted hover:text-gpt-text-main"
                                                title="Copy to clipboard"
                                            >
                                                {isCopied ? <Check className="w-3.5 h-3.5 text-primary" /> : <Copy className="w-3.5 h-3.5" />}
                                            </button>
                                        </div>
                                        <div className="p-4 overflow-x-auto">
                                            <pre className="text-sm font-mono text-[#4ade80]">
                                                <code>{msg.sql}</code>
                                            </pre>
                                        </div>
                                    </div>
                                )}

                                {msg.intent === 'SQL' && msg.results && Array.isArray(msg.results) && msg.results.length > 0 && (
                                    <div className="mt-4 rounded-xl border border-gpt-border overflow-hidden bg-white/[0.02] shadow-2xl">
                                        <div className="bg-gpt-surface/50 px-4 py-3 border-b border-gpt-border flex items-center gap-2">
                                            <Table className="w-4 h-4 text-primary" />
                                            <span className="text-xs font-semibold text-gpt-text-main uppercase tracking-widest">Live Dataset</span>
                                        </div>
                                        <div className="overflow-x-auto max-h-[400px] overflow-y-auto">
                                            <table className="min-w-full divide-y divide-gpt-border">
                                                <thead className="bg-gpt-surface sticky top-0 z-10">
                                                    <tr>
                                                        {Object.keys(msg.results[0]).map(key => (
                                                            <th key={key} className="px-4 py-3 text-left text-[10px] font-bold text-gpt-text-muted uppercase tracking-widest whitespace-nowrap">
                                                                {key.replace(/_/g, ' ')}
                                                            </th>
                                                        ))}
                                                    </tr>
                                                </thead>
                                                <tbody className="divide-y divide-gpt-border">
                                                    {msg.results.map((row, idx) => (
                                                        <tr key={idx} className="hover:bg-white/5 transition-colors">
                                                            {Object.values(row).map((val, i) => (
                                                                <td key={i} className="px-4 py-3 text-sm text-gpt-text-main whitespace-nowrap">
                                                                    {val === null ? <span className="text-gpt-text-muted italic text-[10px]">null</span> :
                                                                        typeof val === 'number' ? val.toLocaleString() : String(val)}
                                                                </td>
                                                            ))}
                                                        </tr>
                                                    ))}
                                                </tbody>
                                            </table>
                                        </div>
                                        {msg.results.length > 10 && (
                                            <div className="bg-gpt-surface/30 px-4 py-2 border-t border-gpt-border">
                                                <p className="text-[10px] text-gpt-text-muted italic">Showing all {msg.results.length} results</p>
                                            </div>
                                        )}
                                    </div>
                                )}
                            </div>
                        </div>
                    </div>
                ))}

                {isLoading && (
                    <div className="flex justify-start animate-fade-in p-4">
                        <div className="flex gap-4">
                            <div className="flex-shrink-0 w-8 h-8 rounded-full bg-primary flex items-center justify-center animate-pulse">
                                <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6H3m18-6h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2zM9 9h6v6H9V9z" />
                                </svg>
                            </div>
                            <div className="flex items-center space-x-1 mt-3">
                                <div className="w-1.5 h-1.5 bg-gpt-text-muted rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                                <div className="w-1.5 h-1.5 bg-gpt-text-muted rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                                <div className="w-1.5 h-1.5 bg-gpt-text-muted rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
                            </div>
                        </div>
                    </div>
                )}
                <div ref={messagesEndRef} className="h-4" />
            </div>

            {/* Input Area */}
            <div className="p-4 sm:p-6 bg-gpt-dark-bg/80 backdrop-blur-sm">
                <div className="max-w-3xl mx-auto relative group">
                    <div className="relative flex items-end w-full bg-gpt-surface border border-gpt-border rounded-2xl focus-within:border-gpt-text-muted transition-all duration-200 p-1.5 pr-3 shadow-lg">
                        <textarea
                            rows="1"
                            value={input}
                            onChange={(e) => setInput(e.target.value)}
                            onKeyDown={(e) => {
                                if (e.key === 'Enter' && !e.shiftKey) {
                                    e.preventDefault();
                                    handleSend();
                                }
                            }}
                            placeholder="Message Text2SQL..."
                            className="flex-1 max-h-[200px] min-h-[44px] bg-transparent text-gpt-text-main border-none focus:ring-0 resize-none py-3 px-4 placeholder-gpt-text-muted scrollbar-hide"
                            disabled={isLoading}
                        />
                        <button
                            onClick={handleSend}
                            disabled={isLoading || !input.trim()}
                            className={`mb-1 p-2 rounded-xl transition-all duration-200 ${isLoading || !input.trim()
                                ? 'text-gpt-border cursor-not-allowed'
                                : 'bg-primary text-white hover:bg-primary-hover active:scale-95'
                                }`}
                        >
                            <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                                <path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z" />
                            </svg>
                        </button>
                    </div>
                    <div className="mt-3 text-center">
                        <p className="text-[10px] text-gpt-text-muted opacity-60">
                            AI can make mistakes. Consider checking important information.
                        </p>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default ChatWindow;
