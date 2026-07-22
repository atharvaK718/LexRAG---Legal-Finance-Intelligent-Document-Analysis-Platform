'use client';

import React, { useState } from 'react';
import { Bell, Search, HelpCircle, Activity, HeartPulse } from 'lucide-react';
import * as Popover from '@radix-ui/react-popover';
import { useQuery } from '@tanstack/react-query';
import { formatDistanceToNow } from 'date-fns';
import { ApiClient } from '@/lib/api/client';

type ServiceStatus = {
  id: string;
  name: string;
  tech: string;
  status: 'Operational' | 'Degraded' | 'Down';
  latency_ms: number;
};

type SystemStatusResponse = {
  services: ServiceStatus[];
  timestamp: string;
};

// Fallback mock data in case the backend isn't running
const MOCK_STATUS: SystemStatusResponse = {
  services: [
    { id: 'vector', name: 'Vector DB', tech: 'Qdrant', status: 'Operational', latency_ms: 12 },
    { id: 'graph', name: 'Graph DB', tech: 'Neo4j', status: 'Operational', latency_ms: 45 },
    { id: 'search', name: 'Search Engine', tech: 'Elasticsearch', status: 'Operational', latency_ms: 8 },
    { id: 'ai', name: 'AI Services', tech: 'Gemini / Azure OpenAI', status: 'Operational', latency_ms: 320 },
  ],
  timestamp: new Date().toISOString()
};

function SystemStatusIndicator() {
  const { data, isError, dataUpdatedAt } = useQuery<SystemStatusResponse>({
    queryKey: ['system-status'],
    queryFn: async () => {
      try {
        return await ApiClient.get<SystemStatusResponse>('/system/status');
      } catch (err) {
        // Fallback for development if endpoint is missing
        console.warn("Using mock data for system status");
        return MOCK_STATUS;
      }
    },
    refetchInterval: 30000, // 30s polling
    initialData: MOCK_STATUS
  });

  const services = data?.services || [];
  
  const hasDown = services.some(s => s.status === 'Down');
  const hasDegraded = services.some(s => s.status === 'Degraded');
  
  let overallStatus = 'Operational';
  let dotColor = '';
  let iconColor = 'text-muted-foreground hover:text-foreground';
  
  if (hasDown || isError) {
    overallStatus = 'Down';
    dotColor = 'bg-red-500';
    iconColor = 'text-red-500 hover:text-red-600';
  } else if (hasDegraded) {
    overallStatus = 'Degraded';
    dotColor = 'bg-amber-500';
    iconColor = 'text-amber-500 hover:text-amber-600';
  }

  const lastChecked = dataUpdatedAt ? formatDistanceToNow(dataUpdatedAt) : 'just now';

  return (
    <Popover.Root>
      <Popover.Trigger asChild>
        <button className={`p-2 rounded-full hover:bg-muted transition-colors relative ${iconColor}`}>
          <Activity className="w-5 h-5" />
          {overallStatus !== 'Operational' && (
            <span className={`absolute top-1 right-1.5 w-2.5 h-2.5 rounded-full border-2 border-background animate-pulse ${dotColor}`}></span>
          )}
        </button>
      </Popover.Trigger>
      
      <Popover.Portal>
        <Popover.Content 
          className="w-80 bg-popover text-popover-foreground rounded-md border border-border shadow-md z-50 overflow-hidden" 
          sideOffset={8}
          align="end"
        >
          <div className="p-3 border-b border-border flex items-center justify-between bg-muted/30">
            <h3 className="font-medium text-sm">System Status</h3>
            <span className="text-xs text-muted-foreground">Last checked {lastChecked} ago</span>
          </div>
          
          <div className="p-2 flex flex-col gap-1">
            {services.map(service => {
              const sColor = service.status === 'Down' ? 'bg-red-500' : service.status === 'Degraded' ? 'bg-amber-500' : 'bg-green-500';
              return (
                <div key={service.id} className="flex items-center justify-between p-2 rounded hover:bg-muted/50 transition-colors">
                  <div className="flex items-center gap-3">
                    <span className={`w-2 h-2 rounded-full ${sColor}`}></span>
                    <div className="flex flex-col">
                      <span className="text-sm font-medium leading-none">{service.name}</span>
                      <span className="text-xs text-muted-foreground mt-1">{service.tech}</span>
                    </div>
                  </div>
                  <div className="flex flex-col items-end">
                    <span className="text-sm">{service.status}</span>
                    <span className="text-xs text-muted-foreground font-mono mt-1">{service.latency_ms}ms</span>
                  </div>
                </div>
              );
            })}
          </div>
          
          <div className="p-2 border-t border-border bg-muted/30">
            <a href="/traces" className="text-xs text-muted-foreground hover:text-primary transition-colors flex items-center justify-between px-2 py-1 w-full">
              View full history
              <span>&rarr;</span>
            </a>
          </div>
        </Popover.Content>
      </Popover.Portal>
    </Popover.Root>
  );
}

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
          
          <SystemStatusIndicator />
          
          <button className="p-2 text-muted-foreground hover:text-foreground rounded-full hover:bg-muted transition-colors relative">
            <Bell className="w-5 h-5" />
            <span className="absolute top-1.5 right-2 w-2 h-2 bg-primary rounded-full"></span>
          </button>
        </div>
      </div>
    </header>
  );
}
