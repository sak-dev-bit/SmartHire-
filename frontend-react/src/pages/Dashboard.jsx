import React, { useState } from 'react';
import Sidebar from '../components/Sidebar';
import ChatInterface from '../components/ChatInterface';
import DocumentInsights from '../components/DocumentInsights';

const Dashboard = ({ onLogout }) => {
  const [activeSources, setActiveSources] = useState([]);
  
  return (
    <div className="flex h-screen bg-background overflow-hidden relative">
      <Sidebar onLogout={onLogout} />
      
      <main className="flex-1 flex overflow-hidden">
        <div className="flex-1 flex flex-col relative max-w-4xl mx-auto border-r border-slate-800/50 shadow-2xl">
          <ChatInterface onSourcesUpdate={setActiveSources} />
        </div>
        
        {/* Document Insights Side Panel */}
        <div className="hidden xl:block w-96 bg-card/40 backdrop-blur-md z-10 shadow-[-10px_0_30px_-15px_rgba(0,0,0,0.5)]">
          <DocumentInsights sources={activeSources} />
        </div>
      </main>
    </div>
  );
};

export default Dashboard;
