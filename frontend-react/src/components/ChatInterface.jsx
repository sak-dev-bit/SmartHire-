import React, { useState, useRef, useEffect } from 'react';
import { Send, User, Sparkles } from 'lucide-react';
import { askQuestion } from '../services/api';

const ChatInterface = ({ onSourcesUpdate }) => {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      content: 'Hello! I am the SmartHire HR Assistant. I can securely search our internal policies, benefits, and guidelines. How can I help you today?',
      sources: []
    }
  ]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!input.trim() || isLoading) return;

    const query = input;
    setInput('');
    setMessages(prev => [...prev, { role: 'user', content: query }]);
    setIsLoading(true);
    onSourcesUpdate([]);

    try {
      const response = await askQuestion(query);
      const newAssistantMsg = {
        role: 'assistant',
        content: response.answer,
        sources: response.sources || []
      };
      
      setMessages(prev => [...prev, newAssistantMsg]);
      onSourcesUpdate(response.sources || []);
      
    } catch (error) {
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: "I'm sorry, I couldn't connect to the backend API. Please ensure the NestJS service is running.",
        sources: [],
        isError: true
      }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full pt-8 relative bg-slate-900/20">
      
      {/* Decorative Ambient Lighting */}
      <div className="absolute top-[10%] right-[10%] w-96 h-96 bg-primary rounded-full blur-[150px] opacity-10 pointer-events-none"></div>
      
      {/* Messages Area */}
      <div className="flex-1 overflow-y-auto px-8 pb-8 space-y-8 custom-scrollbar">
        {messages.map((msg, index) => (
          <div key={index} className={`flex gap-4 ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            
            {msg.role === 'assistant' && (
              <div className="w-11 h-11 rounded-2xl bg-gradient-to-br from-primary to-indigo-600 flex items-center justify-center shrink-0 shadow-lg shadow-primary/30 border border-primary/20">
                <Sparkles className="w-5 h-5 text-white" />
              </div>
            )}
            
            <div className={`max-w-[80%] rounded-3xl px-6 py-5 shadow-sm ${
              msg.role === 'user' 
                ? 'bg-primary text-white rounded-tr-sm shadow-primary/10 shadow-lg' 
                : 'bg-card border border-slate-700/60 text-slate-200 rounded-tl-sm shadow-xl'
            } ${msg.isError ? 'border-red-500/50 text-red-200 bg-red-950/30' : ''}`}>
              <p className="leading-relaxed whitespace-pre-wrap text-[15px] font-medium tracking-wide">{msg.content}</p>
              
              {msg.sources && msg.sources.length > 0 && (
                <div className="mt-5 pt-4 border-t border-slate-700/50">
                  <p className="text-[11px] font-bold text-slate-500 uppercase tracking-wider mb-2">Referenced Sources</p>
                  <div className="flex flex-wrap gap-2">
                    {msg.sources.map((s, i) => (
                      <span key={i} className="text-xs font-medium px-2.5 py-1.5 bg-slate-800/80 rounded-lg text-secondary border border-secondary/20">
                        {s.split('/').pop() || s}
                      </span>
                    ))}
                  </div>
                </div>
              )}
            </div>

            {msg.role === 'user' && (
              <div className="w-11 h-11 rounded-2xl bg-slate-700 flex items-center justify-center shrink-0 border border-slate-600 shadow-lg shadow-slate-900/20">
                <User className="w-5 h-5 text-slate-300" />
              </div>
            )}
          </div>
        ))}
        
        {isLoading && (
          <div className="flex gap-4 justify-start">
            <div className="w-11 h-11 rounded-2xl bg-gradient-to-br from-primary to-indigo-600 flex items-center justify-center shrink-0 shadow-lg shadow-primary/30 border border-primary/20">
              <Sparkles className="w-5 h-5 text-white" />
            </div>
            <div className="bg-card border border-slate-700/60 rounded-3xl rounded-tl-sm px-6 py-5 flex items-center gap-2 shadow-xl">
               <div className="w-2 h-2 bg-primary rounded-full typing-dot"></div>
               <div className="w-2 h-2 bg-primary rounded-full typing-dot"></div>
               <div className="w-2 h-2 bg-primary rounded-full typing-dot"></div>
            </div>
          </div>
        )}
        
        <div ref={messagesEndRef} className="h-4" />
      </div>

      {/* Input Area */}
      <div className="p-6 bg-card/80 backdrop-blur-xl border-t border-slate-800">
        <form onSubmit={handleSubmit} className="relative flex items-end gap-3 max-w-4xl mx-auto">
          <div className="relative flex-1">
            <textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault();
                  handleSubmit(e);
                }
              }}
              placeholder="Ask a question about HR policies..."
              className="w-full bg-slate-900/50 border border-slate-700 text-white rounded-2xl pl-5 pr-12 py-4 focus:outline-none focus:ring-2 focus:ring-primary/50 focus:border-primary transition-all resize-none max-h-32 min-h-[56px] block overflow-hidden shadow-inner text-sm font-medium"
              rows={1}
            />
          </div>
          <button
            type="submit"
            disabled={!input.trim() || isLoading}
            className="shrink-0 h-[56px] w-[56px] bg-primary hover:bg-primary/90 disabled:opacity-50 disabled:hover:bg-primary text-white rounded-2xl flex items-center justify-center transition-all shadow-lg shadow-primary/20 hover:shadow-primary/40 active:scale-95"
          >
            <Send className="w-5 h-5 ml-1" />
          </button>
        </form>
        <div className="flex justify-center mt-3">
          <p className="text-[11px] font-medium text-slate-500 bg-slate-800/50 px-3 py-1 rounded-full">
            SmartHire AI can make mistakes. Consider verifying critical HR policies.
          </p>
        </div>
      </div>
    </div>
  );
};

export default ChatInterface;
