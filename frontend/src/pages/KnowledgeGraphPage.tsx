import React, { useState, useEffect } from 'react';
import { Network, Search, Filter, ZoomIn, ZoomOut, Maximize, MousePointer2 } from 'lucide-react';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';

export function KnowledgeGraphPage() {
  const [isGraphLoaded, setIsGraphLoaded] = useState(false);

  useEffect(() => {
    // Simulate graph data loading
    const timer = setTimeout(() => setIsGraphLoaded(true), 1500);
    return () => clearTimeout(timer);
  }, []);

  return (
    <div className="flex flex-col h-full bg-background overflow-hidden relative">
      {/* Overlay UI */}
      <div className="absolute top-0 left-0 right-0 p-6 flex justify-between items-start z-10 pointer-events-none">
        <div>
          <h1 className="text-2xl font-bold tracking-tight pointer-events-auto">Knowledge Graph</h1>
          <p className="text-sm text-muted-foreground mt-1 pointer-events-auto">Visualizing entity relationships across all indexed documents.</p>
        </div>
        
        <div className="flex items-center gap-2 pointer-events-auto bg-card border border-border p-2 rounded-lg shadow-lg">
          <div className="relative">
            <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" />
            <Input className="h-9 w-[250px] pl-9 bg-background border-none focus-visible:ring-1" placeholder="Search entities..." />
          </div>
          <div className="w-px h-6 bg-border mx-1"></div>
          <Button variant="ghost" size="icon" className="h-8 w-8"><Filter className="w-4 h-4" /></Button>
        </div>
      </div>

      <div className="absolute bottom-6 right-6 flex flex-col gap-2 z-10 pointer-events-auto bg-card border border-border p-2 rounded-lg shadow-lg">
        <Button variant="ghost" size="icon" className="h-8 w-8"><ZoomIn className="w-4 h-4" /></Button>
        <Button variant="ghost" size="icon" className="h-8 w-8"><ZoomOut className="w-4 h-4" /></Button>
        <Button variant="ghost" size="icon" className="h-8 w-8"><Maximize className="w-4 h-4" /></Button>
      </div>

      {/* Graph Canvas Area */}
      <div className="flex-1 bg-black relative flex items-center justify-center">
        {/* Abstract grid background */}
        <div className="absolute inset-0 bg-[linear-gradient(to_right,#ffffff05_1px,transparent_1px),linear-gradient(to_bottom,#ffffff05_1px,transparent_1px)] bg-[size:40px_40px]" />
        
        {!isGraphLoaded ? (
          <div className="flex flex-col items-center gap-4 text-primary relative z-10">
            <Network className="w-12 h-12 animate-pulse" />
            <p className="text-sm font-medium tracking-wider uppercase">Querying Neo4j Graph...</p>
          </div>
        ) : (
          <div className="relative w-full h-full">
            {/* Mock Graph Nodes (Pure CSS visualization for prototype) */}
            <div className="absolute top-[40%] left-[30%] -translate-x-1/2 -translate-y-1/2 flex flex-col items-center group cursor-pointer">
              <div className="w-16 h-16 rounded-full bg-blue-500/20 border-2 border-blue-500 flex items-center justify-center shadow-[0_0_30px_rgba(59,130,246,0.3)] group-hover:scale-110 transition-transform z-20">
                <span className="text-blue-500 font-bold">Acme</span>
              </div>
            </div>
            
            <div className="absolute top-[60%] left-[60%] -translate-x-1/2 -translate-y-1/2 flex flex-col items-center group cursor-pointer">
              <div className="w-20 h-20 rounded-full bg-purple-500/20 border-2 border-purple-500 flex items-center justify-center shadow-[0_0_30px_rgba(168,85,247,0.3)] group-hover:scale-110 transition-transform z-20">
                <span className="text-purple-500 font-bold">Globex</span>
              </div>
            </div>

            <div className="absolute top-[30%] left-[70%] -translate-x-1/2 -translate-y-1/2 flex flex-col items-center group cursor-pointer">
              <div className="w-14 h-14 rounded-full bg-green-500/20 border-2 border-green-500 flex items-center justify-center shadow-[0_0_30px_rgba(34,197,94,0.3)] group-hover:scale-110 transition-transform z-20">
                <span className="text-green-500 text-xs font-bold text-center">Term<br/>Sheet</span>
              </div>
            </div>

            {/* Mock Edges (SVG lines connecting nodes) */}
            <svg className="absolute inset-0 w-full h-full z-10 pointer-events-none">
              <defs>
                <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stopColor="#3b82f6" stopOpacity="0.5" />
                  <stop offset="100%" stopColor="#a855f7" stopOpacity="0.5" />
                </linearGradient>
              </defs>
              <line x1="30%" y1="40%" x2="60%" y2="60%" stroke="url(#grad1)" strokeWidth="2" strokeDasharray="5,5" className="animate-[dash_20s_linear_infinite]" />
              <line x1="60%" y1="60%" x2="70%" y2="30%" stroke="#22c55e" strokeOpacity="0.3" strokeWidth="2" />
            </svg>
            
            <div className="absolute top-[50%] left-[45%] bg-background/80 backdrop-blur border border-border px-2 py-1 rounded text-xs text-muted-foreground z-30">
              ACQUIRES
            </div>
            <div className="absolute top-[45%] left-[65%] bg-background/80 backdrop-blur border border-border px-2 py-1 rounded text-xs text-muted-foreground z-30">
              MENTIONED_IN
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
