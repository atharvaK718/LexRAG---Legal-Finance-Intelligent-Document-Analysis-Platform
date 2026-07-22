import React, { useState } from 'react';
import { GitCompare, ChevronDown, Check, File, X, Info } from 'lucide-react';
import { Button } from '@/components/ui/Button';

export function CompareDocsPage() {
  const [doc1, setDoc1] = useState<string | null>('Master_Service_Agreement_Acme.pdf');
  const [doc2, setDoc2] = useState<string | null>(null);

  const mockDiff = [
    { type: 'unchanged', text: '1. Term and Termination' },
    { type: 'removed', text: 'This Agreement shall commence on the Effective Date and continue for a period of one (1) year.' },
    { type: 'added', text: 'This Agreement shall commence on the Effective Date and continue for a period of three (3) years unless terminated earlier.' },
    { type: 'unchanged', text: '2. Payment Terms' },
    { type: 'removed', text: 'Client shall pay all undisputed invoices within thirty (30) days of receipt.' },
    { type: 'added', text: 'Client shall pay all undisputed invoices within forty-five (45) days of receipt.' },
  ];

  return (
    <div className="flex flex-col h-full bg-background overflow-hidden">
      <div className="p-6 border-b border-border bg-card/30 flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold tracking-tight">Compare Documents</h1>
          <p className="text-sm text-muted-foreground mt-1">Select two documents to perform a semantic side-by-side comparison.</p>
        </div>
        <Button className="gap-2" disabled={!doc1 || !doc2}>
          <GitCompare className="w-4 h-4" /> Run Semantic Diff
        </Button>
      </div>

      <div className="flex-1 overflow-hidden flex flex-col md:flex-row p-6 gap-6">
        {/* Doc 1 Panel */}
        <div className="flex-1 flex flex-col border border-border rounded-xl bg-card overflow-hidden">
          <div className="p-4 border-b border-border bg-muted/20 flex justify-between items-center">
            <div className="flex items-center gap-2 text-sm font-medium">
              <span className="w-6 h-6 rounded bg-primary/20 text-primary flex items-center justify-center text-xs">1</span>
              {doc1 || 'Select Base Document'}
            </div>
            <Button variant="ghost" size="sm" className="text-xs">Change</Button>
          </div>
          <div className="flex-1 overflow-y-auto p-6 font-mono text-sm leading-loose">
            {doc1 ? (
              mockDiff.map((block, i) => (
                <div key={i} className={`p-2 rounded mb-2 ${block.type === 'removed' ? 'bg-destructive/20 text-destructive-foreground line-through' : block.type === 'added' ? 'hidden' : 'text-foreground'}`}>
                  {block.text}
                </div>
              ))
            ) : (
              <div className="h-full flex flex-col items-center justify-center text-muted-foreground">
                <File className="w-12 h-12 mb-4 opacity-20" />
                <p>No document selected</p>
              </div>
            )}
          </div>
        </div>

        {/* Middle separator */}
        <div className="hidden md:flex flex-col items-center justify-center text-muted-foreground px-2">
          <GitCompare className="w-6 h-6" />
        </div>

        {/* Doc 2 Panel */}
        <div className="flex-1 flex flex-col border border-border rounded-xl bg-card overflow-hidden">
          <div className="p-4 border-b border-border bg-muted/20 flex justify-between items-center">
            <div className="flex items-center gap-2 text-sm font-medium">
              <span className="w-6 h-6 rounded bg-primary/20 text-primary flex items-center justify-center text-xs">2</span>
              {doc2 || 'Select Comparison Document'}
            </div>
            {!doc2 ? (
              <Button size="sm" onClick={() => setDoc2('Vendor_Contract_Revised.pdf')}>Select File</Button>
            ) : (
              <Button variant="ghost" size="sm" className="text-xs text-destructive" onClick={() => setDoc2(null)}><X className="w-4 h-4"/></Button>
            )}
          </div>
          <div className="flex-1 overflow-y-auto p-6 font-mono text-sm leading-loose">
            {doc2 ? (
              mockDiff.map((block, i) => (
                <div key={i} className={`p-2 rounded mb-2 ${block.type === 'added' ? 'bg-success/20 text-success-foreground' : block.type === 'removed' ? 'hidden' : 'text-foreground'}`}>
                  {block.text}
                </div>
              ))
            ) : (
              <div className="h-full flex flex-col items-center justify-center text-muted-foreground">
                <File className="w-12 h-12 mb-4 opacity-20" />
                <p>No document selected</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
