import React, { useEffect, useState } from 'react';
import { CheckCircle, XCircle } from 'lucide-react';
import { checkHealth } from '../services/api';

const Header = () => {
    const [backendStatus, setBackendStatus] = useState('checking');

    useEffect(() => {
        const checkBackend = async () => {
            try {
                const health = await checkHealth();
                setBackendStatus(health.status === 'healthy' ? 'online' : 'offline');
            } catch (error) {
                setBackendStatus('offline');
            }
        };

        checkBackend();
        const interval = setInterval(checkBackend, 30000); // Check every 30s

        return () => clearInterval(interval);
    }, []);

    return (
        <header className="bg-white border-b border-gray-200 px-6 py-4">
            <div className="flex justify-between items-center">
                <h2 className="text-2xl font-bold text-gray-900">Email Productivity Agent</h2>

                <div className="flex items-center gap-2">
                    {backendStatus === 'online' ? (
                        <>
                            <CheckCircle className="w-5 h-5 text-green-500" />
                            <span className="text-sm text-green-600 font-medium">Backend Online</span>
                        </>
                    ) : backendStatus === 'offline' ? (
                        <>
                            <XCircle className="w-5 h-5 text-red-500" />
                            <span className="text-sm text-red-600 font-medium">Backend Offline</span>
                        </>
                    ) : (
                        <span className="text-sm text-gray-500">Checking...</span>
                    )}
                </div>
            </div>
        </header>
    );
};

export default Header;
