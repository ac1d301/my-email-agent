import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import Sidebar from './components/Sidebar';
import Header from './components/Header';
import Inbox from './pages/Inbox';
import EmailDetail from './pages/EmailDetail';
import PromptConfig from './pages/PromptConfig';
import AgentChat from './pages/AgentChat';
import Drafts from './pages/Drafts';

const queryClient = new QueryClient({
    defaultOptions: {
        queries: {
            refetchOnWindowFocus: false,
            retry: 1,
        },
    },
});

function App() {
    return (
        <QueryClientProvider client={queryClient}>
            <Router>
                <div className="flex h-screen bg-gray-50">
                    <Sidebar />
                    <div className="flex-1 flex flex-col overflow-hidden">
                        <Header />
                        <main className="flex-1 overflow-y-auto">
                            <Routes>
                                <Route path="/" element={<Inbox />} />
                                <Route path="/email/:id" element={<EmailDetail />} />
                                <Route path="/prompts" element={<PromptConfig />} />
                                <Route path="/chat" element={<AgentChat />} />
                                <Route path="/drafts" element={<Drafts />} />
                            </Routes>
                        </main>
                    </div>
                </div>
            </Router>
        </QueryClientProvider>
    );
}

export default App;
