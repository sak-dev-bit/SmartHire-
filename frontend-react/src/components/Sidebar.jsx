import React from 'react';
import { logoutAPI } from '../services/api';
import { MessageSquare, FileText, Settings, LogOut, Sparkles } from 'lucide-react';

const Sidebar = ({ onLogout }) => {
  const handleLogout = () => {
    logoutAPI();
    onLogout();
  };

  return (
    <aside className="w-72 bg-card border-r border-slate-800/80 flex flex-col h-full z-20 shadow-xl">
      <div className="p-8">
        <h1 className="text-2xl font-extrabold bg-gradient-to-r from-primary to-secondary bg-clip-text text-transparent flex items-center gap-3">
          <Sparkles className="text-primary w-7 h-7" />
          SmartHire
        </h1>
        <p className="text-xs text-slate-500 mt-2 ml-10 font-medium tracking-wide uppercase">AI Workspace</p>
      </div>
      
      <nav className="flex-1 px-4 py-4 space-y-3">
        <a href="#" className="flex items-center gap-3 px-4 py-3.5 bg-primary/10 text-primary rounded-2xl transition-colors border border-primary/20">
          <MessageSquare className="w-5 h-5" />
          <span className="font-semibold">HR Assistant</span>
        </a>
        <a href="#" className="flex items-center gap-3 px-4 py-3.5 text-slate-400 hover:text-white hover:bg-slate-800/50 rounded-2xl transition-colors group">
          <FileText className="w-5 h-5 group-hover:text-secondary transition-colors" />
          <span className="font-medium">Knowledge Base</span>
        </a>
        <a href="#" className="flex items-center gap-3 px-4 py-3.5 text-slate-400 hover:text-white hover:bg-slate-800/50 rounded-2xl transition-colors group">
          <Settings className="w-5 h-5 group-hover:text-accent transition-colors" />
          <span className="font-medium">Settings</span>
        </a>
      </nav>
      
      <div className="p-6 mt-auto border-t border-slate-800/50">
        <button 
          onClick={handleLogout}
          className="w-full flex items-center gap-3 px-4 py-3.5 text-slate-400 hover:text-red-400 hover:bg-red-400/10 rounded-2xl transition-all group border border-transparent hover:border-red-400/20"
        >
          <LogOut className="w-5 h-5 group-hover:-translate-x-1 transition-transform" />
          <span className="font-medium">Sign Out</span>
        </button>
      </div>
    </aside>
  );
};

export default Sidebar;
