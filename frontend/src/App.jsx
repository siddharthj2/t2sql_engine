import React from 'react';
import ChatWindow from './components/ChatWindow';

function App() {
    return (
        <div className="flex h-screen bg-gpt-dark-bg text-gpt-text-main overflow-hidden flex-col">
            <header className="w-full py-3 px-6 border-b border-gpt-border bg-gpt-dark-bg/50 backdrop-blur-md flex items-center justify-between shrink-0">
                <div className="flex items-center gap-2">
                    <div className="w-6 h-6 bg-primary rounded-sm flex items-center justify-center text-[10px] font-bold text-white">B</div>
                    <h1 className="text-sm font-semibold tracking-tight">Team Barood Bot</h1>
                </div>
            </header>
            <main className="flex-1 relative flex flex-col items-center overflow-hidden">
                <ChatWindow />
            </main>
        </div>
    );
}

export default App;
