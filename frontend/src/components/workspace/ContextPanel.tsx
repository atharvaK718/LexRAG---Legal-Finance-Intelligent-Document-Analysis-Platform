'use client';

import React from 'react';
import { useWorkspaceStore } from '@/stores/workspaceStore';
import { CheckCircle2, ShieldAlert, FileText, Database, Info } from 'lucide-react';
import { Progress } from '@/components/ui/Progress'; // Will implement next or use a div

export function ContextPanel() {
  const { currentAnswer, isStreaming } = useWorkspaceStore();

  if (!currentAnswer && !isStreaming) {
    return (
      <div className="flex flex-col h-full border-l border-border bg-card/30 items-center justify-center p-6 text-center text-muted-foreground">
        <Info className="w-8 h-8 mb-3 opacity-50" />
        <p className="text-sm">Context and verification details will appear here once you run a query.</p>
      </div>
    );
  }

  const confidence = currentAnswer?.verification.score || 0;
  const isHighConf = confidence > 0.85;

  return (
    <div className="flex flex-col h-full border-l border-border bg-card/30 overflow-y-auto custom-scrollbar">
      
      {/* Verification Score Card */}
      <div className="p-5 border-b border-border">
        <h3 className="text-xs font-semibold text-muted-foreground uppercase tracking-wider mb-4 flex items-center gap-2">
          <ShieldAlert className="w-4 h-4" /> Verification Engine
        </h3>
        
        <div className="flex flex-col items-center justify-center py-4">
          {/* Mock Gauge */}
          <div className={`relative w-32 h-32 rounded-full border-[8px] flex items-center justify-center ${isHighConf ? 'border-success/20 glow-success' : 'border-warning/20'}`}>
            <svg className="absolute inset-0 w-full h-full transform -rotate-90">
              <circle 
                cx="64" cy="64" r="56" 
                fill="none" 
                stroke={isHighConf ? 'var(--success)' : 'var(--warning)'} 
                strokeWidth="8" 
                strokeDasharray={`${(confidence * 100) * 3.51} 351`} 
                className="transition-all duration-1000 ease-out"
              />
            </svg>
            <div className="text-center">
              <span className="text-3xl font-bold">{Math.round(confidence * 100)}%</span>
            </div>
          </div>
          <div className="mt-4 flex items-center gap-2 text-sm font-medium">
            <CheckCircle2 className={`w-4 h-4 ${isHighConf ? 'text-success' : 'text-warning'}`} />
            {isHighConf ? 'Highly Verified' : 'Partially Verified'}
          </div>
        </div>

        {/* Metrics Breakdown */}
        <div className="mt-4 space-y-3">
          <div className="space-y-1">
            <div className="flex justify-between text-xs">
              <span className="text-muted-foreground">Faithfulness</span>
              <span className="font-medium">95%</span>
            </div>
            <div className="h-1.5 w-full bg-muted rounded-full overflow-hidden">
              <div className="h-full bg-success w-[95%]" />
            </div>
          </div>
          <div className="space-y-1">
            <div className="flex justify-between text-xs">
              <span className="text-muted-foreground">Numerical Accuracy</span>
              <span className="font-medium">100%</span>
            </div>
            <div className="h-1.5 w-full bg-muted rounded-full overflow-hidden">
              <div className="h-full bg-success w-full" />
            </div>
          </div>
        </div>
      </div>

      {/* Sources Summary */}
      <div className="p-5 border-b border-border">
        <h3 className="text-xs font-semibold text-muted-foreground uppercase tracking-wider mb-4 flex items-center gap-2">
          <Database className="w-4 h-4" /> Retrieval Coverage
        </h3>
        <div className="text-sm space-y-2 text-muted-foreground">
          <p>Searched <strong>142</strong> documents</p>
          <p>Retrieved <strong>12</strong> relevant chunks</p>
          <p>Synthesized from <strong>2</strong> primary sources</p>
        </div>
      </div>

      {/* Key Entities */}
      <div className="p-5">
        <h3 className="text-xs font-semibold text-muted-foreground uppercase tracking-wider mb-4 flex items-center gap-2">
          <FileText className="w-4 h-4" /> Key Entities Detected
        </h3>
        <div className="flex flex-wrap gap-2">
          <span className="px-2 py-1 text-xs rounded bg-legal/10 text-legal border border-legal/20">Acme Corp</span>
          <span className="px-2 py-1 text-xs rounded bg-legal/10 text-legal border border-legal/20">Globex Inc</span>
          <span className="px-2 py-1 text-xs rounded bg-finance/10 text-finance border border-finance/20">$50,000,000</span>
          <span className="px-2 py-1 text-xs rounded bg-muted text-foreground border border-border">Indemnification</span>
        </div>
      </div>

    </div>
  );
}
