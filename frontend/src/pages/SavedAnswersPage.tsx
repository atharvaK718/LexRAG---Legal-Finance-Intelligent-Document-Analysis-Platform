import React from 'react';
import { Bookmark, Share2, Copy, Download, Tag } from 'lucide-react';
import { Button } from '@/components/ui/Button';

export function SavedAnswersPage() {
  const mockSaved: any[] = []; // Replaced by empty array until backend bookmarks table is built
  return (
    <div className="flex flex-col h-full bg-background overflow-hidden">
      <div className="p-6 border-b border-border bg-card/30">
        <h1 className="text-2xl font-bold tracking-tight">Saved Answers</h1>
        <p className="text-sm text-muted-foreground mt-1">Your bookmarked insights and generated summaries.</p>
      </div>

      <div className="flex-1 overflow-auto p-6">
        {mockSaved.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-32 text-muted-foreground">
            <Bookmark className="w-16 h-16 mb-6 opacity-20" />
            <h2 className="text-xl font-semibold mb-2 text-foreground">No saved answers yet</h2>
            <p className="max-w-md text-center">When you generate high-value insights or summaries from your documents, you can bookmark them here for quick access later.</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {/* Items will go here when implemented */}
          </div>
        )}
      </div>
    </div>
  );
}
