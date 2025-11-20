import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { getEmailById, processEmail } from '../services/api';
import { ArrowLeft, RefreshCw, MessageSquare, FileText } from 'lucide-react';
import CategoryBadge from '../components/CategoryBadge';
import LoadingSpinner from '../components/LoadingSpinner';
import { format } from 'date-fns';

const EmailDetail = () => {
    const { id } = useParams();
    const navigate = useNavigate();
    const queryClient = useQueryClient();

    const { data: email, isLoading, error } = useQuery({
        queryKey: ['email', id],
        queryFn: () => getEmailById(id),
    });

    const processMutation = useMutation({
        mutationFn: () => processEmail(id),
        onSuccess: (data) => {
            queryClient.invalidateQueries(['email', id]);
            alert(`Email processed! Category: ${data.category}`);
        },
    });

    if (isLoading) return <LoadingSpinner text="Loading email..." />;
    if (error) return <div className="p-6 text-red-600">Error: {error.message}</div>;
    if (!email) return <div className="p-6">Email not found</div>;

    return (
        <div className="p-6">
            <button onClick={() => navigate('/')} className="btn-secondary mb-6 flex items-center gap-2">
                <ArrowLeft className="w-4 h-4" />
                Back to Inbox
            </button>

            <div className="card mb-6">
                <h1 className="text-2xl font-bold mb-4">{email.subject}</h1>
                <div className="flex items-center gap-4 mb-4">
                    <p className="text-gray-700"><strong>From:</strong> {email.sender}</p>
                    <p className="text-gray-700"><strong>Date:</strong> {format(new Date(email.timestamp), 'MMM d, yyyy h:mm a')}</p>
                </div>
                <CategoryBadge category={email.category} />
            </div>

            <div className="card mb-6">
                <h2 className="font-semibold mb-3">Message</h2>
                <div className="whitespace-pre-wrap text-gray-700 bg-gray-50 p-4 rounded border border-gray-200">
                    {email.body}
                </div>
            </div>

            {email.action_items && email.action_items.length > 0 && (
                <div className="card mb-6">
                    <h2 className="font-semibold mb-3">📋 Action Items</h2>
                    <ul className="space-y-2">
                        {email.action_items.map((item, idx) => (
                            <li key={idx} className="bg-blue-50 p-3 rounded border border-blue-200">
                                <p><strong>Task:</strong> {item.task || 'N/A'}</p>
                                {item.deadline && <p className="text-sm text-gray-600"><strong>Deadline:</strong> {item.deadline}</p>}
                            </li>
                        ))}
                    </ul>
                </div>
            )}

            <div className="card">
                <h2 className="font-semibold mb-4">⚡ Quick Actions</h2>
                <div className="grid grid-cols-3 gap-4">
                    <button
                        onClick={() => processMutation.mutate()}
                        disabled={processMutation.isPending}
                        className="btn-primary flex items-center justify-center gap-2"
                    >
                        <RefreshCw className="w-4 h-4" />
                        {processMutation.isPending ? 'Processing...' : 'Process Email'}
                    </button>

                    <button
                        onClick={() => navigate('/chat')}
                        className="btn-secondary flex items-center justify-center gap-2"
                    >
                        <MessageSquare className="w-4 h-4" />
                        Chat About This
                    </button>

                    <button
                        onClick={() => navigate('/drafts')}
                        className="btn-secondary flex items-center justify-center gap-2"
                    >
                        <FileText className="w-4 h-4" />
                        View Drafts
                    </button>
                </div>
            </div>
        </div>
    );
};

export default EmailDetail;
