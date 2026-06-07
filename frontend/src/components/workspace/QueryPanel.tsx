'use client';

import React, { useState } from 'react';
import { Send, FileText, Search, Plus, Filter, Zap, LayoutTemplate } from 'lucide-react';
import { useWorkspaceStore } from '@/stores/workspaceStore';
import { Button } from '@/components/ui/Button';
import { Textarea } from '@/components/ui/Textarea';
import { QueryApi } from '@/lib/api/queries';

export function QueryPanel() {
  const { 
    currentQuery, 
    setQuery, 
    queryMode, 
    setQueryMode,
    startStreaming,
    finishStreaming,
    selectedDocuments
  } = useWorkspaceStore();

  const handleQuerySubmit = async () => {
    if (!currentQuery.trim()) return;
    
    startStreaming();
    try {
      const response = await QueryApi.submitQuery(currentQuery, selectedDocuments.map(d => d.id));
      finishStreaming(response);
    } catch (error) {
      console.error(error);
      // Handle error in real app
    }
  };

  return (
    <div className="flex flex-col h-full border-r border-border bg-card/30">
      {/* Mode Selector */}
      <div className="p-4 border-b border-border">
        <div className="flex bg-muted p-1 rounded-lg">
          {['Ask', 'Compare', 'Extract'].map((mode) => (
            <button
              key={mode}
              onClick={() => setQueryMode(mode as any)}
              className={`flex-1 py-1.5 text-xs font-medium rounded-md transition-colors ${
                queryMode === mode 
                  ? 'bg-background text-foreground shadow-sm' 
                  : 'text-muted-foreground hover:text-foreground'
              }`}
            >
              {mode}
            </button>
          ))}
        </div>
      </div>

      {/* Query Input Area */}
      <div className="p-4 border-b border-border space-y-4">
        {/* Document Context Selector (Mock) */}
        <div className="flex flex-col gap-2">
          <label className="text-xs font-semibold text-muted-foreground uppercase tracking-wider">Context</label>
          <div className="flex items-center gap-2 px-3 py-2 border border-border bg-background rounded-md text-sm cursor-pointer hover:border-primary/50 transition-colors">
            <FileText className="w-4 h-4 text-muted-foreground" />
            <span className="flex-1 text-muted-foreground">Search entire knowledge base...</span>
            <Plus className="w-4 h-4 text-muted-foreground" />
          </div>
        </div>

        {/* The Textarea */}
        <div className="relative">
          <Textarea 
            placeholder="Ask a legal or financial question..."
            value={currentQuery}
            onChange={(e) => setQuery(e.target.value)}
            className="min-h-[120px] resize-none pr-10 pb-10"
            onKeyDown={(e) => {
              if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                handleQuerySubmit();
              }
            }}
          />
          <div className="absolute bottom-3 right-3 flex items-center gap-2">
            <Button size="icon" variant="ghost" className="w-8 h-8 rounded-full">
              <Zap className="w-4 h-4 text-muted-foreground" />
            </Button>
            <Button size="icon" className="w-8 h-8 rounded-full" onClick={handleQuerySubmit}>
              <Send className="w-4 h-4" />
            </Button>
          </div>
        </div>
        
        <div className="flex items-center justify-between text-xs text-muted-foreground">
          <div className="flex items-center gap-1 cursor-pointer hover:text-foreground">
            <Filter className="w-3 h-3" /> Advanced Filters
          </div>
          <div className="flex items-center gap-1 cursor-pointer hover:text-foreground">
            <LayoutTemplate className="w-3 h-3" /> Templates
          </div>
        </div>
      </div>

      {/* History / Suggestions Area */}
      <div className="flex-1 overflow-y-auto p-4 custom-scrollbar">
        <h4 className="text-xs font-semibold text-muted-foreground uppercase tracking-wider mb-3">Suggested Queries</h4>
        <div className="space-y-2">
          {[
            "What are the termination conditions for cause?",
            "Identify all indemnification obligations with a cap.",
            "Compare the IP ownership clauses across these 3 documents."
          ].map((q, i) => (
            <div 
              key={i} 
              onClick={() => setQuery(q)}
              className="text-sm p-3 border border-border rounded-lg bg-background hover:border-primary/50 cursor-pointer transition-colors"
            >
              <span className="text-muted-foreground">{q}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
