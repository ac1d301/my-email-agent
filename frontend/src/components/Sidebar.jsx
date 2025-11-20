import React from 'react';
import { Mail, Settings, MessageSquare, FileText, Inbox } from 'lucide-react';
import { Link, useLocation } from 'react-router-dom';

const Sidebar = () => {
    const location = useLocation();

    const navItems = [
        { path: '/', icon: Inbox, label: 'Inbox' },
        { path: '/prompts', icon: Settings, label: 'Prompts' },
        { path: '/chat', icon: MessageSquare, label: 'Agent Chat' },
        { path: '/drafts', icon: FileText, label: 'Drafts' },
    ];

    return (
        <div className="w-64 bg-white border-r border-gray-200 min-h-screen p-4">
            <div className="mb-8">
                <div className="flex items-center gap-2 mb-2">
                    <Mail className="w-8 h-8 text-primary" />
                    <h1 className="text-xl font-bold text-gray-900">Email Agent</h1>
                </div>
                <p className="text-sm text-gray-600">AI-Powered Inbox</p>
            </div>

            <nav className="space-y-2">
                {navItems.map((item) => {
                    const Icon = item.icon;
                    const isActive = location.pathname === item.path;

                    return (
                        <Link
                            key={item.path}
                            to={item.path}
                            className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-colors ${isActive
                                    ? 'bg-primary text-white'
                                    : 'text-gray-700 hover:bg-gray-100'
                                }`}
                        >
                            <Icon className="w-5 h-5" />
                            <span className="font-medium">{item.label}</span>
                        </Link>
                    );
                })}
            </nav>

            <div className="mt-8 p-4 bg-blue-50 rounded-lg">
                <h3 className="font-semibold text-sm mb-2">About</h3>
                <p className="text-xs text-gray-600">
                    Uses AI to categorize emails, extract tasks, and provide intelligent assistance.
                </p>
            </div>
        </div>
    );
};

export default Sidebar;
