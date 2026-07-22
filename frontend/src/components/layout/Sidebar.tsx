'use client';

import React, { useState } from 'react';
import { NavLink, useLocation } from 'react-router-dom';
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
  ShieldCheck,
  LogOut,
  Database
} from 'lucide-react';
import { useAuthStore } from '@/stores/authStore';
import { cn } from '@/lib/utils/cn';

interface NavItemProps {
  to: string;
  icon: React.ReactNode;
  label: string;
  isCollapsed: boolean;
  badge?: number;
}

const NavItem = ({ to, icon, label, isCollapsed, badge }: NavItemProps) => (
  <NavLink 
    to={to}
    className={({ isActive }) => cn(
      "flex items-center gap-3 px-3 py-2 rounded-md transition-all group relative",
      isActive 
        ? "bg-primary/10 text-primary font-medium" 
        : "text-muted-foreground hover:bg-muted hover:text-foreground"
    )}
  >
    {({ isActive }) => (
      <>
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
      </>
    )}
  </NavLink>
);

export function Sidebar() {
  const [isCollapsed, setIsCollapsed] = useState(false);
  const location = useLocation();
  const isWorkspace = location.pathname === '/workspace' || location.pathname === '/';
  
  const user = useAuthStore(state => state.user);
  const logout = useAuthStore(state => state.logout);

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
          <NavLink 
            to="/workspace"
            className={({ isActive }) => cn(
              "flex items-center gap-3 px-3 py-2 rounded-md transition-all group relative",
              isActive || isWorkspace
                ? "bg-primary/10 text-primary font-medium" 
                : "text-muted-foreground hover:bg-muted hover:text-foreground"
            )}
          >
            <div className={cn("flex-shrink-0", isWorkspace && "text-primary")}>
              <Search className="w-5 h-5" />
            </div>
            {!isCollapsed && <span className="flex-1 truncate text-sm">Workspace</span>}
            {isCollapsed && (
              <div className="absolute left-full ml-2 px-2 py-1 bg-popover text-popover-foreground text-xs rounded opacity-0 pointer-events-none group-hover:opacity-100 z-50 whitespace-nowrap border">
                Workspace
              </div>
            )}
          </NavLink>
        </div>

        {/* Query Section */}
        <div className="space-y-1">
          {!isCollapsed && <div className="text-xs font-semibold text-muted-foreground mb-2 px-2 uppercase tracking-wider">Analysis</div>}
          <NavItem to="/history" icon={<Clock className="w-4 h-4" />} label="History" isCollapsed={isCollapsed} />
          <NavItem to="/saved" icon={<Bookmark className="w-4 h-4" />} label="Saved Answers" isCollapsed={isCollapsed} />
          <NavItem to="/compare" icon={<GitCompare className="w-4 h-4" />} label="Compare Docs" isCollapsed={isCollapsed} />
          <NavItem to="/graph" icon={<Network className="w-4 h-4" />} label="Knowledge Graph" isCollapsed={isCollapsed} />
        </div>

        {/* Documents Section */}
        <div className="space-y-1">
          {!isCollapsed && <div className="text-xs font-semibold text-muted-foreground mb-2 px-2 uppercase tracking-wider">Library</div>}
          <NavItem to="/documents" icon={<FileText className="w-4 h-4" />} label="Indexed Knowledge" isCollapsed={isCollapsed} badge={142} />
          <NavItem to="/collections" icon={<Folder className="w-4 h-4" />} label="Collections" isCollapsed={isCollapsed} />
          <NavItem to="/datasources" icon={<Database className="w-4 h-4" />} label="Data Sources" isCollapsed={isCollapsed} />
        </div>
        
        {/* System Section */}
        <div className="space-y-1">
          {!isCollapsed && <div className="text-xs font-semibold text-muted-foreground mb-2 px-2 uppercase tracking-wider">System</div>}
          <NavItem to="/audit" icon={<Activity className="w-4 h-4" />} label="Audit Logs" isCollapsed={isCollapsed} />
          <NavItem to="/settings" icon={<Settings className="w-4 h-4" />} label="Settings" isCollapsed={isCollapsed} />
        </div>
      </div>

      {/* User Area */}
      <div className="p-3 border-t border-border mt-auto">
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 rounded-full bg-primary/20 flex items-center justify-center text-primary font-medium flex-shrink-0">
            {user?.name.split(' ').map(n => n[0]).join('') || 'U'}
          </div>
          {!isCollapsed && (
            <div className="flex flex-col overflow-hidden flex-1">
              <span className="text-sm font-medium truncate">{user?.name || 'Guest'}</span>
              <span className="text-xs text-muted-foreground truncate">{user?.role || 'User'}</span>
            </div>
          )}
          {!isCollapsed && (
            <button 
              onClick={() => logout()}
              className="p-1.5 text-muted-foreground hover:text-destructive hover:bg-destructive/10 rounded transition-colors ml-auto"
              title="Sign Out"
            >
              <LogOut className="w-4 h-4" />
            </button>
          )}
        </div>
      </div>
    </aside>
  );
}
