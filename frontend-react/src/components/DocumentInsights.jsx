import React from 'react';
import { FileCode2, Info, CheckCircle2 } from 'lucide-react';

const DocumentInsights = ({ sources }) => {
  return (
    <div className="h-full flex flex-col p-8">
      <div className="flex items-center gap-3 mb-8 pb-4 border-b border-slate-800">
        <div className="p-2 bg-secondary/10 rounded-lg">
           <Info className="w-5 h-5 text-secondary" />
        </div>
        <h2 className="text-xl font-bold text-white">Reference Context</h2>
      </div>
      
      <div className="flex-1 overflow-y-auto pr-2 custom-scrollbar">
        {(!sources || sources.length === 0) ? (
          <div className="flex flex-col items-center justify-center h-48 text-center p-6 border-2 border-dashed border-slate-700/50 rounded-2xl bg-slate-800/20">
            <FileCode2 className="w-10 h-10 text-slate-600 mb-3" />
            <p className="text-slate-400 text-sm font-medium">No documents referenced yet.<br/>Ask a question to see insights.</p>
          </div>
        ) : (
          <div className="space-y-4">
            <h3 className="text-xs font-bold text-slate-500 uppercase tracking-wider mb-4">Retrieved Sources</h3>
            {sources.map((src, idx) => (
              <div key={idx} className="bg-slate-800/40 border border-slate-700/60 rounded-2xl p-5 hover:border-secondary/50 transition-all cursor-pointer group hover:bg-slate-800/80 hover:shadow-lg hover:shadow-secondary/5">
                <div className="flex items-start gap-4">
                  <div className="p-2.5 bg-secondary/10 rounded-xl text-secondary group-hover:bg-secondary/20 transition-colors shrink-0">
                    <CheckCircle2 className="w-5 h-5" />
                  </div>
                  <div className="overflow-hidden">
                    <h4 className="text-sm font-semibold text-slate-200 truncate" title={src}>
                      {src.split('/').pop() || src}
                    </h4>
                    <p className="text-xs text-slate-400 mt-1.5 flex items-center gap-1.5">
                      <span className="w-1.5 h-1.5 rounded-full bg-secondary"></span>
                      Verified via RAG
                    </p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default DocumentInsights;
