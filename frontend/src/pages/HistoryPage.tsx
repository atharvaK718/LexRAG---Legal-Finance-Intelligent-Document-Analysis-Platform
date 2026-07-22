import React from 'react';
import { History, MessageSquare, Clock, Search, ChevronRight, Loader2 } from 'lucide-react';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';
import { useQuery } from '@tanstack/react-query';
import { fetchHistory } from '@/api/client';

export function HistoryPage() {
  const { data: history = [], isLoading, isError } = useQuery({
    queryKey: ['history'],
    queryFn: fetchHistory,
    retry: false
  });
  return (
    <div className="flex flex-col h-full bg-background overflow-hidden">
      <div className="p-6 border-b border-border bg-card/30 flex justify-between items-end">
        <div>
          <h1 className="text-2xl font-bold tracking-tight">Query History</h1>
          <p className="text-sm text-muted-foreground mt-1">Review your past conversations and generated insights.</p>
        </div>
        <div className="relative">
          <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" />
          <Input className="h-9 w-[300px] pl-9 bg-background" placeholder="Search past queries..." />
        </div>
      </div>

      <div className="flex-1 overflow-auto p-6">
        <div className="max-w-4xl mx-auto space-y-4">
          {isLoading ? (
            <div className="flex flex-col items-center justify-center py-20 text-muted-foreground">
              <Loader2 className="w-8 h-8 animate-spin mb-4 text-primary" />
              <p>Loading history...</p>
            </div>
          ) : isError || history.length === 0 ? (
            <div className="flex flex-col items-center justify-center py-20 text-muted-foreground">
              <MessageSquare className="w-12 h-12 mb-4 opacity-20" />
              <p>No query history found.</p>
            </div>
          ) : (
            history.map((item: any) => (
              <div key={item.id} className="p-4 bg-card border border-border rounded-xl hover:border-primary/50 transition-colors cursor-pointer group flex items-start gap-4">
                <div className="mt-1 p-2 bg-primary/10 text-primary rounded-lg">
                  <MessageSquare className="w-5 h-5" />
                </div>
                <div className="flex-1">
                  <h3 className="text-foreground font-medium mb-1 group-hover:text-primary transition-colors">{item.query}</h3>
                  <div className="flex items-center gap-4 text-xs text-muted-foreground">
                    <span className="flex items-center gap-1"><Clock className="w-3 h-3" /> {item.date}</span>
                    <span>{item.docs} sources cited</span>
                    <span>{item.tokens} tokens</span>
                  </div>
                </div>
                <div className="self-center opacity-0 group-hover:opacity-100 transition-opacity">
                  <ChevronRight className="w-5 h-5 text-muted-foreground" />
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}
