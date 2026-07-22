import React, { useState } from 'react';
import { FileText, Search, Filter, MoreHorizontal, Download, Trash2, Tag, ChevronDown, CheckSquare, Square, FileUp, Loader2 } from 'lucide-react';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';
import { Badge } from '@/components/ui/Badge';
import { useQuery } from '@tanstack/react-query';
import { fetchDocuments } from '@/api/client';

export function AllDocumentsPage() {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedDocs, setSelectedDocs] = useState<string[]>([]);

  const { data: documents = [], isLoading, isError } = useQuery({
    queryKey: ['documents'],
    queryFn: fetchDocuments,
    retry: false
  });

  const toggleSelectAll = () => {
    if (selectedDocs.length === documents.length) {
      setSelectedDocs([]);
    } else {
      setSelectedDocs(documents.map((d: any) => d.id));
    }
  };

  const toggleSelect = (id: string) => {
    if (selectedDocs.includes(id)) {
      setSelectedDocs(selectedDocs.filter(d => d !== id));
    } else {
      setSelectedDocs([...selectedDocs, id]);
    }
  };

  const getStatusBadge = (status: string) => {
    switch(status) {
      case 'Indexed': return <Badge className="bg-success/20 text-success border-success/30">Indexed</Badge>;
      case 'Processing': return <Badge className="bg-warning/20 text-warning border-warning/30 animate-pulse">Processing</Badge>;
      case 'Failed': return <Badge className="bg-destructive/20 text-destructive border-destructive/30">Failed</Badge>;
      default: return <Badge variant="outline">{status}</Badge>;
    }
  };

  const getTypeIcon = (type: string) => {
    switch(type) {
      case 'PDF': return <div className="w-8 h-8 rounded bg-red-500/20 text-red-500 flex items-center justify-center font-bold text-xs">PDF</div>;
      case 'XLSX': return <div className="w-8 h-8 rounded bg-green-500/20 text-green-500 flex items-center justify-center font-bold text-xs">XLS</div>;
      case 'DOCX': return <div className="w-8 h-8 rounded bg-blue-500/20 text-blue-500 flex items-center justify-center font-bold text-xs">DOC</div>;
      default: return <div className="w-8 h-8 rounded bg-muted text-muted-foreground flex items-center justify-center"><FileText className="w-4 h-4" /></div>;
    }
  };

  return (
    <div className="flex flex-col h-full bg-background relative overflow-hidden">
      {/* Header Area */}
      <div className="p-6 border-b border-border bg-card/30">
        <div className="flex items-center justify-between mb-6">
          <div>
            <h1 className="text-2xl font-bold tracking-tight">All Documents</h1>
            <p className="text-sm text-muted-foreground mt-1">Manage, search, and organize your knowledge base.</p>
          </div>
          <div className="flex items-center gap-3">
            <Button variant="outline" className="gap-2">
              <Download className="w-4 h-4" /> Export
            </Button>
            <Button className="gap-2">
              <FileUp className="w-4 h-4" /> Upload Files
            </Button>
          </div>
        </div>

        {/* Toolbar */}
        <div className="flex items-center justify-between gap-4">
          <div className="relative w-full max-w-md">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
            <Input 
              placeholder="Search documents by name, content, or metadata..." 
              className="pl-9 bg-background"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>
          <div className="flex items-center gap-2">
            <Button variant="outline" size="icon">
              <Filter className="w-4 h-4" />
            </Button>
            <div className="h-8 w-[1px] bg-border mx-1"></div>
            <Button variant="outline" className="gap-2" disabled={selectedDocs.length === 0}>
              <Tag className="w-4 h-4" /> Tags
            </Button>
            <Button variant="outline" className="gap-2 text-destructive hover:bg-destructive/10 hover:text-destructive hover:border-destructive/30" disabled={selectedDocs.length === 0}>
              <Trash2 className="w-4 h-4" /> Delete
            </Button>
          </div>
        </div>
      </div>

      {/* Table Area */}
      <div className="flex-1 overflow-auto p-6 custom-scrollbar">
        <div className="border border-border rounded-lg bg-card/30 overflow-hidden shadow-sm">
          <table className="w-full text-sm text-left">
            <thead className="bg-muted/50 text-muted-foreground text-xs uppercase font-medium">
              <tr>
                <th className="px-4 py-3 w-10">
                  <button onClick={toggleSelectAll} className="text-muted-foreground hover:text-foreground">
                    {selectedDocs.length === MOCK_DOCS.length ? <CheckSquare className="w-4 h-4 text-primary" /> : <Square className="w-4 h-4" />}
                  </button>
                </th>
                <th className="px-4 py-3">Document Name</th>
                <th className="px-4 py-3">Status</th>
                <th className="px-4 py-3">Size</th>
                <th className="px-4 py-3">Date Added</th>
                <th className="px-4 py-3">Tags</th>
                <th className="px-4 py-3 text-right">Actions</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-border">
              {isLoading ? (
                <tr>
                  <td colSpan={7} className="text-center py-20 text-muted-foreground">
                    <Loader2 className="w-8 h-8 animate-spin mx-auto mb-4 text-primary" />
                    Loading documents...
                  </td>
                </tr>
              ) : isError || documents.length === 0 ? (
                <tr>
                  <td colSpan={7} className="text-center py-20 text-muted-foreground">
                    <FileText className="w-12 h-12 mx-auto mb-4 opacity-20" />
                    <p className="text-lg font-medium mb-1">No documents found</p>
                    <p className="text-sm">Upload some files to get started.</p>
                  </td>
                </tr>
              ) : (
                documents.map((doc: any) => (
                  <tr 
                    key={doc.id} 
                    className={`border-b border-border/50 hover:bg-card/50 transition-colors group cursor-pointer ${
                      selectedDocs.includes(doc.id) ? 'bg-primary/5' : ''
                    }`}
                  >
                    <td className="px-4 py-4 w-12" onClick={(e) => e.stopPropagation()}>
                      <button 
                        onClick={() => toggleSelect(doc.id)}
                        className="text-muted-foreground hover:text-foreground transition-colors"
                      >
                        {selectedDocs.includes(doc.id) ? <CheckSquare className="w-5 h-5 text-primary" /> : <Square className="w-5 h-5" />}
                      </button>
                    </td>
                    <td className="px-4 py-4">
                      <div className="flex items-center gap-3">
                        {getTypeIcon(doc.type)}
                        <span className="font-medium text-foreground group-hover:text-primary transition-colors">{doc.name}</span>
                      </div>
                    </td>
                    <td className="px-4 py-4">{getStatusBadge(doc.status)}</td>
                    <td className="px-4 py-4 text-muted-foreground">{doc.size}</td>
                    <td className="px-4 py-4 text-muted-foreground">{doc.uploaded}</td>
                    <td className="px-4 py-4">
                      <div className="flex gap-2">
                        {doc.tags.map((tag: string) => (
                          <Badge key={tag} variant="secondary" className="bg-secondary/50 font-normal text-xs">
                            {tag}
                          </Badge>
                        ))}
                      </div>
                    </td>
                    <td className="px-4 py-4 text-right">
                      <div className="flex items-center justify-end gap-2 opacity-0 group-hover:opacity-100 transition-opacity" onClick={e => e.stopPropagation()}>
                        <Button variant="ghost" size="icon" className="h-8 w-8 hover:bg-primary/10 hover:text-primary">
                          <Download className="w-4 h-4" />
                        </Button>
                        <Button variant="ghost" size="icon" className="h-8 w-8 hover:bg-destructive/10 hover:text-destructive">
                          <Trash2 className="w-4 h-4" />
                        </Button>
                        <Button variant="ghost" size="icon" className="h-8 w-8">
                          <MoreHorizontal className="w-4 h-4" />
                        </Button>
                      </div>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
        
        {/* Pagination Mock */}
        <div className="flex items-center justify-between mt-4 text-sm text-muted-foreground">
          <div>Showing 1 to 6 of 142 documents</div>
          <div className="flex items-center gap-2">
            <Button variant="outline" size="sm" disabled>Previous</Button>
            <Button variant="outline" size="sm" className="bg-primary/10 text-primary border-primary/30">1</Button>
            <Button variant="outline" size="sm">2</Button>
            <Button variant="outline" size="sm">3</Button>
            <span>...</span>
            <Button variant="outline" size="sm">Next</Button>
          </div>
        </div>
      </div>
    </div>
  );
}
