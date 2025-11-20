import React, { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { getAllPrompts, updatePrompt } from '../services/api';
import { Save } from 'lucide-react';
import LoadingSpinner from '../components/LoadingSpinner';
import { format } from 'date-fns';

const PromptConfig = () => {
    const queryClient = useQueryClient();
    const [editedPrompts, setEditedPrompts] = useState({});

    const { data: prompts = [], isLoading } = useQuery({
        queryKey: ['prompts'],
        queryFn: getAllPrompts,
    });

    const updateMutation = useMutation({
        mutationFn: ({ promptType, promptText }) => updatePrompt(promptType, promptText),
        onSuccess: (data, variables) => {
            queryClient.invalidateQueries(['prompts']);
            alert(`${variables.promptType} prompt updated successfully!`);
            setEditedPrompts(prev => {
                const newState = { ...prev };
                delete newState[variables.promptType];
                return newState;
            });
        },
    });

    const handleSave = (promptType) => {
        const newText = editedPrompts[promptType];
        if (newText !== undefined) {
            updateMutation.mutate({ promptType, promptText: newText });
        }
    };

    const handleChange = (promptType, value) => {
        setEditedPrompts(prev => ({ ...prev, [promptType]: value }));
    };

    const getDisplayName = (type) => {
        return type.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase());
    };

    if (isLoading) return <LoadingSpinner text="Loading prompts..." />;

    return (
        <div className="p-6">
            <div className="mb-6">
                <h1 className="text-3xl font-bold text-gray-900 mb-2">🎯 Prompt Configuration</h1>
                <p className="text-gray-600">
                    Customize the AI prompts to control email categorization, task extraction, and reply generation.
                    Changes take effect immediately.
                </p>
            </div>

            <div className="space-y-6">
                {prompts.map(prompt => (
                    <div key={prompt.id} className="card">
                        <h2 className="text-xl font-semibold mb-3">{getDisplayName(prompt.prompt_type)}</h2>

                        <textarea
                            value={editedPrompts[prompt.prompt_type] ?? prompt.prompt_text}
                            onChange={(e) => handleChange(prompt.prompt_type, e.target.value)}
                            className="input-field font-mono text-sm min-h-[150px] mb-3"
                            placeholder="Enter prompt text..."
                        />

                        <div className="flex items-center justify-between">
                            <p className="text-sm text-gray-500">
                                Last updated: {format(new Date(prompt.updated_at), 'MMM d, yyyy h:mm a')}
                            </p>

                            <button
                                onClick={() => handleSave(prompt.prompt_type)}
                                disabled={
                                    editedPrompts[prompt.prompt_type] === undefined ||
                                    editedPrompts[prompt.prompt_type] === prompt.prompt_text ||
                                    updateMutation.isPending
                                }
                                className="btn-primary flex items-center gap-2"
                            >
                                <Save className="w-4 h-4" />
                                {updateMutation.isPending ? 'Saving...' : 'Save'}
                            </button>
                        </div>
                    </div>
                ))}
            </div>

            {prompts.length === 0 && (
                <div className="card text-center py-12">
                    <p className="text-gray-500">No prompts found. Make sure the backend is initialized.</p>
                </div>
            )}
        </div>
    );
};

export default PromptConfig;
