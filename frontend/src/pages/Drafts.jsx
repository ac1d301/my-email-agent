import React from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { getAllDrafts, deleteDraft } from '../services/api';
import { useNavigate } from 'react-router-dom';
import { Trash2, Eye, RefreshCw } from 'lucide-react';
import LoadingSpinner from '../components/LoadingSpinner';
import { format } from 'date-fns';

const Drafts = () => {
    const navigate = useNavigate();
    const queryClient = useQueryClient();

    const { data: drafts = [], isLoading, refetch } = useQuery({
        queryKey: ['drafts'],
        queryFn: getAllDrafts,
    });

    const deleteMutation = useMutation({
        mutationFn: deleteDraft,
        onSuccess: () => {
            queryClient.invalidateQueries(['drafts']);
            alert('Draft deleted successfully!');
        },
    });

    if (isLoading) return <LoadingSpinner text="Loading drafts..." />;

    return (
        <div className="p-6">
            <div className="flex items-center justify-between mb-6">
                <div>
                    <h1 className="text-3xl font-bold text-gray-900 mb-2">✍️ Email Drafts</h1>
                    <p className="text-gray-600">View and manage your auto-generated email drafts</p>
                </div>

                <button onClick={() => refetch()} className="btn-secondary flex items-center gap-2">
                    <RefreshCw className="w-4 h-4" />
                    Refresh
                </button>
            </div>

            {drafts.length === 0 ? (
                <div className="card text-center py-12">
                    <p className="text-gray-500">
                        No drafts found. Process emails to generate auto-drafts.
                    </p>
                </div>
            ) : (
                <div className="space-y-4">
                    {drafts.map(draft => (
                        <div key={draft.id} className="card">
                            <div className="flex items-start justify-between mb-4">
                                <div className="flex-1">
                                    <h3 className="font-semibold text-lg mb-2">📧 {draft.subject}</h3>
                                    <p className="text-sm text-gray-600 mb-2">
                                        Created: {format(new Date(draft.created_at), 'MMM d, yyyy h:mm a')}
                                    </p>
                                    {draft.email_id && (
                                        <p className="text-sm text-gray-600">Reply to Email ID: {draft.email_id}</p>
                                    )}
                                </div>
                            </div>

                            <div className="bg-gray-50 p-4 rounded border border-gray-200 mb-4">
                                <p className="font-semibold mb-2">Subject:</p>
                                <p className="mb-4">{draft.subject}</p>

                                <p className="font-semibold mb-2">Body:</p>
                                <p className="whitespace-pre-wrap text-gray-700">{draft.body}</p>
                            </div>

                            <div className="flex gap-3">
                                {draft.email_id && (
                                    <button
                                        onClick={() => navigate(`/email/${draft.email_id}`)}
                                        className="btn-secondary flex items-center gap-2"
                                    >
                                        <Eye className="w-4 h-4" />
                                        View Original Email
                                    </button>
                                )}

                                <button
                                    onClick={() => {
                                        if (confirm('Are you sure you want to delete this draft?')) {
                                            deleteMutation.mutate(draft.id);
                                        }
                                    }}
                                    disabled={deleteMutation.isPending}
                                    className="btn-secondary flex items-center gap-2 text-red-600 hover:bg-red-50"
                                >
                                    <Trash2 className="w-4 h-4" />
                                    Delete
                                </button>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
};

export default Drafts;
