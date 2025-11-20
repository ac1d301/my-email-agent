import React, { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { getEmails, processAllEmails } from '../services/api';
import { RefreshCw, Zap } from 'lucide-react';
import { useNavigate } from 'react-router-dom';
import CategoryBadge from '../components/CategoryBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import { format } from 'date-fns';

const Inbox = () => {
    const [categoryFilter, setCategoryFilter] = useState('All');
    const navigate = useNavigate();
    const queryClient = useQueryClient();

    const { data: emails = [], isLoading, error, refetch } = useQuery({
        queryKey: ['emails', categoryFilter],
        queryFn: () => getEmails(categoryFilter === 'All' ? null : categoryFilter),
    });

    const processAllMutation = useMutation({
        mutationFn: processAllEmails,
        onSuccess: () => {
            queryClient.invalidateQueries(['emails']);
            alert('All emails processed successfully!');
        },
        onError: (error) => {
            alert('Failed to process emails: ' + error.message);
        },
    });

    const categories = ['All', 'Important', 'To-Do', 'Newsletter', 'Spam'];

    // Calculate statistics
    const stats = {
        Important: emails.filter(e => e.category === 'Important').length,
        'To-Do': emails.filter(e => e.category === 'To-Do').length,
        Newsletter: emails.filter(e => e.category === 'Newsletter').length,
        Spam: emails.filter(e => e.category === 'Spam').length,
    };

    if (error) {
        return (
            <div className="p-6">
                <div className="bg-red-50 border border-red-200 rounded-lg p-4 text-red-700">
                    Error loading emails: {error.message}. Make sure the backend is running.
                </div>
            </div>
        );
    }

    return (
        <div className="p-6">
            <div className="mb-6">
                <h1 className="text-3xl font-bold text-gray-900 mb-2">📬 Email Inbox</h1>
                <p className="text-gray-600">Manage and categorize your emails with AI</p>
            </div>

            {/* Controls */}
            <div className="flex gap-4 mb-6">
                <select
                    value={categoryFilter}
                    onChange={(e) => setCategoryFilter(e.target.value)}
                    className="input-field max-w-xs"
                >
                    {categories.map(cat => (
                        <option key={cat} value={cat}>{cat}</option>
                    ))}
                </select>

                <button onClick={() => refetch()} className="btn-secondary flex items-center gap-2">
                    <RefreshCw className="w-4 h-4" />
                    Refresh
                </button>

                <button
                    onClick={() => processAllMutation.mutate()}
                    disabled={processAllMutation.isPending}
                    className="btn-primary flex items-center gap-2"
                >
                    <Zap className="w-4 h-4" />
                    {processAllMutation.isPending ? 'Processing...' : 'Process All'}
                </button>
            </div>

            {/* Statistics */}
            <div className="grid grid-cols-4 gap-4 mb-6">
                <div className="card">
                    <p className="text-sm text-gray-600 mb-1">Important</p>
                    <p className="text-3xl font-bold text-important">{stats.Important}</p>
                </div>
                <div className="card">
                    <p className="text-sm text-gray-600 mb-1">To-Do</p>
                    <p className="text-3xl font-bold text-todo">{stats['To-Do']}</p>
                </div>
                <div className="card">
                    <p className="text-sm text-gray-600 mb-1">Newsletter</p>
                    <p className="text-3xl font-bold text-newsletter">{stats.Newsletter}</p>
                </div>
                <div className="card">
                    <p className="text-sm text-gray-600 mb-1">Spam</p>
                    <p className="text-3xl font-bold text-spam">{stats.Spam}</p>
                </div>
            </div>

            {/* Email List */}
            {isLoading ? (
                <LoadingSpinner text="Loading emails..." />
            ) : emails.length === 0 ? (
                <div className="card text-center py-12">
                    <p className="text-gray-500">No emails found. Make sure to seed the database.</p>
                </div>
            ) : (
                <div className="space-y-3">
                    {emails.map(email => (
                        <div key={email.id} className="card hover:shadow-lg transition-shadow cursor-pointer">
                            <div className="flex items-start justify-between">
                                <div className="flex-1" onClick={() => navigate(`/email/${email.id}`)}>
                                    <h3 className="font-semibold text-lg mb-2">{email.subject}</h3>
                                    <p className="text-sm text-gray-600 mb-2">
                                        From: {email.sender} • {format(new Date(email.timestamp), 'MMM d, yyyy h:mm a')}
                                    </p>
                                    <CategoryBadge category={email.category} />
                                </div>
                                <button
                                    onClick={() => navigate(`/email/${email.id}`)}
                                    className="btn-secondary ml-4"
                                >
                                    View
                                </button>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
};

export default Inbox;
