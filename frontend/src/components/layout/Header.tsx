'use client';

import React from 'react';
import { Bell, Command, Search, HelpCircle } from 'lucide-react';

export function Header() {
  return (
    <header className="h-14 border-b border-border bg-card/50 backdrop-blur-sm flex items-center justify-between px-4 z-10">
      
      {/* Left side - Breadcrumbs or active collection */}
      <div className="flex items-center">
        <div className="text-sm font-medium text-muted-foreground flex items-center gap-2">
          <span>Global Workspace</span>
        </div>
      </div>

      {/* Right side - Actions */}
      <div className="flex items-center gap-4">
        {/* Command Palette Trigger */}
        <button className="flex items-center gap-2 px-3 py-1.5 bg-muted/50 hover:bg-muted border border-border rounded-md text-sm text-muted-foreground transition-colors">
          <Search className="w-4 h-4" />
          <span>Search or jump to...</span>
          <div className="flex items-center gap-0.5 ml-4">
            <kbd className="bg-background border border-border rounded px-1 text-[10px] font-mono">⌘</kbd>
            <kbd className="bg-background border border-border rounded px-1 text-[10px] font-mono">K</kbd>
          </div>
        </button>

        <div className="flex items-center gap-2">
          <button className="p-2 text-muted-foreground hover:text-foreground rounded-full hover:bg-muted transition-colors">
            <HelpCircle className="w-5 h-5" />
          </button>
          
          <button className="p-2 text-muted-foreground hover:text-foreground rounded-full hover:bg-muted transition-colors relative">
            <Bell className="w-5 h-5" />
            <span className="absolute top-1.5 right-2 w-2 h-2 bg-primary rounded-full"></span>
          </button>
        </div>
      </div>
    </header>
  );
}
