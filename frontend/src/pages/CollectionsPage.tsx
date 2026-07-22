import React from 'react';
import { Folder, MoreVertical, Plus, Star, Clock, Loader2 } from 'lucide-react';
import { Button } from '@/components/ui/Button';
import { useQuery } from '@tanstack/react-query';
import { fetchCollections } from '@/api/client';

export function CollectionsPage() {
  const { data: collections = [], isLoading, isError } = useQuery({
    queryKey: ['collections'],
    queryFn: fetchCollections,
    retry: false
  });
  return (
    <div className="flex flex-col h-full bg-background overflow-hidden">
      {/* Header */}
      <div className="p-6 border-b border-border bg-card/30 flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold tracking-tight">Collections</h1>
          <p className="text-sm text-muted-foreground mt-1">Organize documents into dedicated workspaces.</p>
        </div>
        <Button className="gap-2">
          <Plus className="w-4 h-4" /> New Collection
        </Button>
      </div>

      <div className="flex-1 overflow-auto p-6 custom-scrollbar">
        {isLoading ? (
          <div className="flex flex-col items-center justify-center h-full text-muted-foreground">
            <Loader2 className="w-10 h-10 animate-spin mb-4 text-primary" />
            <p>Loading collections...</p>
          </div>
        ) : isError || collections.length === 0 ? (
          <div className="flex flex-col items-center justify-center h-full text-muted-foreground">
            <Folder className="w-12 h-12 mb-4 opacity-20" />
            <p>No collections found.</p>
          </div>
        ) : (
          <>
            {/* Starred / Favorites */}
            <div className="mb-8">
              <h2 className="text-sm font-semibold text-muted-foreground uppercase tracking-wider mb-4 flex items-center gap-2">
                <Star className="w-4 h-4 text-warning" /> Starred
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {collections.filter((c: any) => c.isStarred).map((collection: any) => (
                  <CollectionCard key={collection.id} collection={collection} />
                ))}
              </div>
            </div>

            {/* All Collections */}
            <div>
              <h2 className="text-sm font-semibold text-muted-foreground uppercase tracking-wider mb-4 flex items-center gap-2">
                <Folder className="w-4 h-4" /> All Collections
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {collections.filter((c: any) => !c.isStarred).map((collection: any) => (
                  <CollectionCard key={collection.id} collection={collection} />
                ))}
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
}

function CollectionCard({ collection }: { collection: any }) {
  return (
    <div className="group border border-border rounded-xl p-5 bg-card/50 hover:bg-card hover:border-primary/50 transition-all cursor-pointer flex flex-col shadow-sm hover:shadow-md">
      <div className="flex justify-between items-start mb-4">
        <div className={`w-10 h-10 rounded-lg flex items-center justify-center bg-muted`}>
          <Folder className={`w-5 h-5 text-muted-foreground`} />
        </div>
        <Button variant="ghost" size="icon" className="opacity-0 group-hover:opacity-100 transition-opacity -mr-2 -mt-2">
          <MoreVertical className="w-4 h-4 text-muted-foreground" />
        </Button>
      </div>
      
      <h3 className="font-semibold text-lg text-foreground mb-1 group-hover:text-primary transition-colors">{collection.name}</h3>
      
      <div className="flex items-center gap-4 mt-auto pt-4 text-xs text-muted-foreground">
        <div className="flex items-center gap-1.5">
          <div className={`w-2 h-2 rounded-full ${collection.color}`} />
          {collection.docs} Documents
        </div>
        <div className="flex items-center gap-1.5">
          <Clock className="w-3 h-3" />
          {collection.updated}
        </div>
      </div>
    </div>
  );
}
