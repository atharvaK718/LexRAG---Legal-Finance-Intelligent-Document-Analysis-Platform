'use client';

import React from 'react';
import { useWorkspaceStore } from '@/stores/workspaceStore';
import { Bot, User, CheckCircle2, AlertTriangle, FileText, BarChart3, Network } from 'lucide-react';
import { Badge } from '@/components/ui/Badge';

export function AnswerPanel() {
  const { 
    currentQuery, 
    currentAnswer, 
    isStreaming, 
    streamedText,
    pipelineStage,
    activeCenterTab,
    setActiveCenterTab
  } = useWorkspaceStore();

  return (
    <div className="flex flex-col h-full bg-background relative">
      {/* Tab Navigation */}
      <div className="h-12 border-b border-border flex items-center px-4 gap-6 bg-card/50">
        {[
          { id: 'answer', label: 'Answer', icon: <Bot className="w-4 h-4" /> },
          { id: 'sources', label: 'Sources', icon: <FileText className="w-4 h-4" /> },
          { id: 'visualizations', label: 'Visualizations', icon: <BarChart3 className="w-4 h-4" /> },
          { id: 'graph', label: 'Graph View', icon: <Network className="w-4 h-4" /> },
        ].map((tab) => (
          <button
            key={tab.id}
            onClick={() => setActiveCenterTab(tab.id)}
            className={`flex items-center gap-2 h-full text-sm font-medium border-b-2 transition-colors ${
              activeCenterTab === tab.id 
                ? 'border-primary text-primary' 
                : 'border-transparent text-muted-foreground hover:text-foreground'
            }`}
          >
            {tab.icon}
            {tab.label}
          </button>
        ))}
      </div>

      {/* Main Content Area */}
      <div className="flex-1 overflow-y-auto p-8 custom-scrollbar">
        
        {/* User Query Bubble */}
        {(currentQuery && (isStreaming || currentAnswer)) && (
          <div className="flex gap-4 mb-8 max-w-4xl mx-auto">
            <div className="w-8 h-8 rounded-full bg-muted flex items-center justify-center flex-shrink-0 mt-1">
              <User className="w-5 h-5 text-muted-foreground" />
            </div>
            <div className="pt-1.5">
              <h2 className="text-xl font-semibold text-foreground">{currentQuery}</h2>
            </div>
          </div>
        )}

        {/* Status indicator when streaming */}
        {isStreaming && (
          <div className="max-w-4xl mx-auto pl-12 mb-6">
            <div className="flex items-center gap-2 text-sm text-primary">
              <div className="w-4 h-4 border-2 border-primary border-t-transparent rounded-full animate-spin" />
              <span>{pipelineStage}...</span>
            </div>
          </div>
        )}

        {/* AI Answer Bubble */}
        {(streamedText || currentAnswer) && activeCenterTab === 'answer' && (
          <div className="flex gap-4 max-w-4xl mx-auto">
            <div className="w-8 h-8 rounded-full bg-primary/20 flex items-center justify-center flex-shrink-0 mt-1 ring-1 ring-primary/30">
              <Bot className="w-5 h-5 text-primary" />
            </div>
            <div className="pt-1.5 flex-1">
              
              {/* Conflict Alert Mock */}
              {currentAnswer?.conflicts && currentAnswer.conflicts.length > 0 && (
                <div className="mb-4 p-3 rounded-lg border border-conflict/30 bg-conflict/5 flex items-start gap-3">
                  <AlertTriangle className="w-5 h-5 text-conflict flex-shrink-0 mt-0.5" />
                  <div>
                    <h4 className="text-sm font-semibold text-conflict">Conflict Detected</h4>
                    <p className="text-sm text-muted-foreground mt-1">
                      Found contradictory statements regarding indemnification across retrieved sources.
                    </p>
                  </div>
                </div>
              )}

              {/* Text rendering */}
              <div className="prose prose-invert max-w-none legal-text text-lg leading-relaxed">
                {streamedText}
                {isStreaming && <span className="inline-block w-2 h-5 bg-primary ml-1 cursor-blink align-middle" />}
              </div>

              {/* Source citations mock */}
              {currentAnswer && (
                <div className="mt-8 pt-6 border-t border-border flex flex-wrap gap-2">
                  <span className="text-sm text-muted-foreground mr-2">Sources referenced:</span>
                  {currentAnswer.sources.map((s, i) => (
                    <Badge key={i} variant="outline" className="cursor-pointer hover:bg-muted">
                      [{i + 1}] {s.section_path || `Source ${i+1}`}
                    </Badge>
                  ))}
                </div>
              )}
            </div>
          </div>
        )}

        {/* Empty State */}
        {!currentQuery && !isStreaming && !currentAnswer && (
          <div className="h-full flex flex-col items-center justify-center text-center opacity-50">
            <div className="w-16 h-16 bg-muted rounded-full flex items-center justify-center mb-4">
              <ShieldCheck className="w-8 h-8" />
            </div>
            <h3 className="text-xl font-semibold mb-2">LexRAG Workspace</h3>
            <p className="text-sm max-w-md">
              Ask a question on the left to begin analyzing your legal and financial documents.
            </p>
          </div>
        )}
      </div>
    </div>
  );
}

// Ensure ShieldCheck is imported for the empty state
import { ShieldCheck } from 'lucide-react';
