'use client';

import React, { useState } from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  MessageSquare, 
  Search, 
  Clock, 
  Bookmark, 
  FileText, 
  Folder, 
  UploadCloud, 
  Network, 
  GitCompare, 
  Activity, 
  Settings, 
  ChevronLeft,
  ChevronRight,
  ShieldCheck
} from 'lucide-react';
import { cn } from '@/lib/utils/cn';

interface NavItemProps {
  href: string;
  icon: React.ReactNode;
  label: string;
  isActive: boolean;
  isCollapsed: boolean;
  badge?: number;
}

const NavItem = ({ href, icon, label, isActive, isCollapsed, badge }: NavItemProps) => (
  <Link 
    href={href}
    className={cn(
      "flex items-center gap-3 px-3 py-2 rounded-md transition-all group relative",
      isActive 
        ? "bg-primary/10 text-primary font-medium" 
        : "text-muted-foreground hover:bg-muted hover:text-foreground"
    )}
  >
    <div className={cn("flex-shrink-0", isActive && "text-primary")}>
      {icon}
    </div>
    
    {!isCollapsed && (
      <span className="flex-1 truncate text-sm">{label}</span>
    )}
    
    {!isCollapsed && badge !== undefined && badge > 0 && (
      <span className="bg-primary text-primary-foreground text-[10px] font-bold px-1.5 py-0.5 rounded-full">
        {badge}
      </span>
    )}
    
    {isCollapsed && (
      <div className="absolute left-full ml-2 px-2 py-1 bg-popover text-popover-foreground text-xs rounded opacity-0 pointer-events-none group-hover:opacity-100 z-50 whitespace-nowrap border">
        {label}
      </div>
    )}
  </Link>
);

export function Sidebar() {
  const [isCollapsed, setIsCollapsed] = useState(false);
  const pathname = usePathname();

  const isWorkspace = pathname === '/workspace' || pathname === '/';

  return (
    <aside 
      className={cn(
        "flex flex-col border-r border-border bg-card transition-all duration-300 relative z-20",
        isCollapsed ? "w-[68px]" : "w-[240px]"
      )}
    >
      {/* Logo Area */}
      <div className="h-14 flex items-center px-4 border-b border-border">
        <div className="flex items-center gap-2 overflow-hidden">
          <div className="bg-primary p-1 rounded">
            <ShieldCheck className="w-5 h-5 text-white" />
          </div>
          {!isCollapsed && <span className="font-bold text-lg tracking-tight">LexRAG</span>}
        </div>
      </div>

      {/* Collapse Toggle */}
      <button 
        onClick={() => setIsCollapsed(!isCollapsed)}
        className="absolute -right-3 top-16 bg-card border border-border rounded-full p-1 hover:bg-muted text-muted-foreground hover:text-foreground z-30"
      >
        {isCollapsed ? <ChevronRight className="w-4 h-4" /> : <ChevronLeft className="w-4 h-4" />}
      </button>

      {/* Navigation */}
      <div className="flex-1 overflow-y-auto py-4 px-3 space-y-6 custom-scrollbar">
        
        {/* Workspace Primary */}
        <div className="space-y-1">
          <NavItem 
            href="/workspace" 
            icon={<Search className="w-5 h-5" />} 
            label="Workspace" 
            isActive={isWorkspace} 
            isCollapsed={isCollapsed} 
          />
        </div>

        {/* Query Section */}
        <div className="space-y-1">
          {!isCollapsed && <div className="text-xs font-semibold text-muted-foreground mb-2 px-2 uppercase tracking-wider">Analysis</div>}
          <NavItem href="/history" icon={<Clock className="w-4 h-4" />} label="History" isActive={pathname === '/history'} isCollapsed={isCollapsed} />
          <NavItem href="/saved" icon={<Bookmark className="w-4 h-4" />} label="Saved Answers" isActive={pathname === '/saved'} isCollapsed={isCollapsed} />
          <NavItem href="/compare" icon={<GitCompare className="w-4 h-4" />} label="Compare Docs" isActive={pathname === '/compare'} isCollapsed={isCollapsed} />
          <NavItem href="/graph" icon={<Network className="w-4 h-4" />} label="Knowledge Graph" isActive={pathname === '/graph'} isCollapsed={isCollapsed} />
        </div>

        {/* Documents Section */}
        <div className="space-y-1">
          {!isCollapsed && <div className="text-xs font-semibold text-muted-foreground mb-2 px-2 uppercase tracking-wider">Library</div>}
          <NavItem href="/documents" icon={<FileText className="w-4 h-4" />} label="All Documents" isActive={pathname === '/documents'} isCollapsed={isCollapsed} badge={142} />
          <NavItem href="/collections" icon={<Folder className="w-4 h-4" />} label="Collections" isActive={pathname === '/collections'} isCollapsed={isCollapsed} />
          <NavItem href="/upload" icon={<UploadCloud className="w-4 h-4" />} label="Upload" isActive={pathname === '/upload'} isCollapsed={isCollapsed} />
        </div>
        
        {/* System Section */}
        <div className="space-y-1">
          {!isCollapsed && <div className="text-xs font-semibold text-muted-foreground mb-2 px-2 uppercase tracking-wider">System</div>}
          <NavItem href="/audit" icon={<Activity className="w-4 h-4" />} label="Audit Logs" isActive={pathname === '/audit'} isCollapsed={isCollapsed} />
          <NavItem href="/settings" icon={<Settings className="w-4 h-4" />} label="Settings" isActive={pathname === '/settings'} isCollapsed={isCollapsed} />
        </div>
      </div>

      {/* User Area */}
      <div className="p-3 border-t border-border">
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 rounded-full bg-primary/20 flex items-center justify-center text-primary font-medium flex-shrink-0">
            JD
          </div>
          {!isCollapsed && (
            <div className="flex flex-col overflow-hidden">
              <span className="text-sm font-medium truncate">Jane Doe</span>
              <span className="text-xs text-muted-foreground truncate">Senior Counsel</span>
            </div>
          )}
        </div>
      </div>
    </aside>
  );
}
