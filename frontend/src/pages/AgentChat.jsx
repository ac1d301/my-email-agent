import React, { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { chatWithAgent } from '../services/api';
import { Send, Trash2 } from 'lucide-react';
import LoadingSpinner from '../components/LoadingSpinner';

const AgentChat = () => {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');

    const chatMutation = useMutation({
        mutationFn: (query) => chatWithAgent(query),
        onSuccess: (data) => {
            if (!data.error) {
                setMessages(prev => [...prev, {
                    role: 'agent',
                    content: data.response,
                }]);
            } else {
                setMessages(prev => [...prev, {
                    role: 'agent',
                    content: 'Sorry, I couldn\'t process your request. Make sure the backend has a valid Gemini API key.',
                }]);
            }
        },
        onError: () => {
            setMessages(prev => [...prev, {
                role: 'agent',
                content: 'Error connecting to backend. Please check your connection.',
            }]);
        },
    });

    const handleSend = () => {
        if (!input.trim()) return;

        const userMessage = input.trim();
        setMessages(prev => [...prev, { role: 'user', content: userMessage }]);
        setInput('');
        chatMutation.mutate(userMessage);
    };

    const handleClear = () => {
        setMessages([]);
    };

    const exampleQueries = [
        "Show me all urgent emails",
        "What tasks do I have this week?",
        "Summarize emails about meetings",
        "Which emails need immediate attention?",
    ];

    return (
        <div className="p-6 h-[calc(100vh-80px)] flex flex-col">
            <div className="mb-6">
                <h1 className="text-3xl font-bold text-gray-900 mb-2">💬 Email Agent Chat</h1>
                <p className="text-gray-600 mb-4">
                    Ask questions about your emails, get summaries, or request actions.
                </p>

                <div className="flex flex-wrap gap-2">
                    {exampleQueries.map((query, idx) => (
                        <button
                            key={idx}
                            onClick={() => setInput(query)}
                            className="text-sm bg-gray-100 hover:bg-gray-200 px-3 py-1 rounded-full transition-colors"
                        >
                            "{query}"
                        </button>
                    ))}
                </div>
            </div>

            {/* Messages */}
            <div className="flex-1 overflow-y-auto mb-4 space-y-4 card min-h-[400px]">
                {messages.length === 0 ? (
                    <div className="flex items-center justify-center h-full text-gray-400">
                        <p>Start a conversation by asking about your emails...</p>
                    </div>
                ) : (
                    messages.map((msg, idx) => (
                        <div
                            key={idx}
                            className={`p-4 rounded-lg ${msg.role === 'user'
                                    ? 'bg-primary text-white ml-12'
                                    : 'bg-gray-100 text-gray-900 mr-12'
                                }`}
                        >
                            <p className="font-semibold mb-1">
                                {msg.role === 'user' ? 'You' : 'Agent'}
                            </p>
                            <p className="whitespace-pre-wrap">{msg.content}</p>
                        </div>
                    ))
                )}
                {chatMutation.isPending && (
                    <div className="mr-12">
                        <LoadingSpinner size="sm" text="Agent is thinking..." />
                    </div>
                )}
            </div>

            {/* Input */}
            <div className="flex gap-3">
                <input
                    type="text"
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                    placeholder="Ask me anything about your emails..."
                    className="input-field flex-1"
                    disabled={chatMutation.isPending}
                />
                <button
                    onClick={handleSend}
                    disabled={!input.trim() || chatMutation.isPending}
                    className="btn-primary flex items-center gap-2 px-6"
                >
                    <Send className="w-4 h-4" />
                    Send
                </button>
                <button
                    onClick={handleClear}
                    className="btn-secondary flex items-center gap-2 px-6"
                >
                    <Trash2 className="w-4 h-4" />
                    Clear
                </button>
            </div>
        </div>
    );
};

export default AgentChat;
