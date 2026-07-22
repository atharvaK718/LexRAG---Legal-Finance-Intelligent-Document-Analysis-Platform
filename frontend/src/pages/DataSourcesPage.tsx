import React, { useState, useCallback } from 'react';
import { UploadCloud, File, X, CheckCircle2, ShieldCheck, Database, Cloud, Link as LinkIcon, HardDrive } from 'lucide-react';
import { useDropzone } from 'react-dropzone';
import { Button } from '@/components/ui/Button';

export function DataSourcesPage() {
  const [activeTab, setActiveTab] = useState<'connectors' | 'upload'>('connectors');
  const [files, setFiles] = useState<File[]>([]);
  const [isUploading, setIsUploading] = useState(false);

  const onDrop = useCallback((acceptedFiles: File[]) => {
    setFiles(prev => [...prev, ...acceptedFiles]);
  }, []);

  const handleUpload = async () => {
    setIsUploading(true);
    // Simulate API upload and indexing
    await new Promise(resolve => setTimeout(resolve, 2000));
    setIsUploading(false);
    setFiles([]);
    alert("Documents indexed successfully! Raw files have been securely purged from memory.");
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({ 
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
      'text/csv': ['.csv'],
      'text/plain': ['.txt']
    }
  });

  const removeFile = (name: string) => {
    setFiles(files.filter(f => f.name !== name));
  };

  const connectors = [
    { name: 'Amazon S3', icon: <Cloud className="w-8 h-8 text-blue-500" />, desc: 'Connect to an AWS S3 bucket', status: 'Available' },
    { name: 'Google Drive', icon: <HardDrive className="w-8 h-8 text-green-500" />, desc: 'Sync with Google Workspace', status: 'Available' },
    { name: 'PostgreSQL', icon: <Database className="w-8 h-8 text-indigo-500" />, desc: 'Connect to Postgres database', status: 'Available' },
    { name: 'Snowflake', icon: <Database className="w-8 h-8 text-cyan-500" />, desc: 'Data warehouse connection', status: 'Coming Soon' },
    { name: 'Notion', icon: <File className="w-8 h-8 text-gray-500" />, desc: 'Sync Notion workspaces', status: 'Available' },
    { name: 'Custom API', icon: <LinkIcon className="w-8 h-8 text-purple-500" />, desc: 'Connect via REST/GraphQL', status: 'Beta' },
  ];

  return (
    <div className="flex flex-col h-full bg-background overflow-hidden">
      <div className="p-8 border-b border-border bg-card/30">
        <div className="flex items-center gap-3 mb-2">
          <h1 className="text-3xl font-bold tracking-tight">Data Sources</h1>
          <div className="flex items-center gap-1.5 px-3 py-1 bg-green-500/10 text-green-500 text-xs font-semibold rounded-full border border-green-500/20">
            <ShieldCheck className="w-3.5 h-3.5" />
            Zero-Retention Active
          </div>
        </div>
        <p className="text-muted-foreground">Connect your enterprise data securely. Raw documents are never stored permanently.</p>
        
        {/* Tabs */}
        <div className="flex gap-6 mt-8 border-b border-border">
          <button 
            className={`pb-3 text-sm font-medium transition-colors relative ${activeTab === 'connectors' ? 'text-primary' : 'text-muted-foreground hover:text-foreground'}`}
            onClick={() => setActiveTab('connectors')}
          >
            Cloud Connectors
            {activeTab === 'connectors' && <div className="absolute bottom-[-1px] left-0 right-0 h-0.5 bg-primary rounded-t-full" />}
          </button>
          <button 
            className={`pb-3 text-sm font-medium transition-colors relative ${activeTab === 'upload' ? 'text-primary' : 'text-muted-foreground hover:text-foreground'}`}
            onClick={() => setActiveTab('upload')}
          >
            Ephemeral Upload
            {activeTab === 'upload' && <div className="absolute bottom-[-1px] left-0 right-0 h-0.5 bg-primary rounded-t-full" />}
          </button>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto p-8 max-w-5xl mx-auto w-full">
        
        {activeTab === 'connectors' && (
          <div className="space-y-6">
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {connectors.map((connector) => (
                <div key={connector.name} className="flex flex-col p-6 bg-card border border-border rounded-xl hover:border-primary/50 hover:shadow-lg transition-all cursor-pointer group">
                  <div className="flex justify-between items-start mb-4">
                    <div className="p-3 bg-background rounded-lg border border-border group-hover:scale-110 transition-transform">
                      {connector.icon}
                    </div>
                    <span className={`text-[10px] uppercase font-bold tracking-wider px-2 py-1 rounded-md ${
                      connector.status === 'Available' ? 'bg-primary/10 text-primary' : 
                      connector.status === 'Beta' ? 'bg-orange-500/10 text-orange-500' : 'bg-muted text-muted-foreground'
                    }`}>
                      {connector.status}
                    </span>
                  </div>
                  <h3 className="text-lg font-semibold mb-1">{connector.name}</h3>
                  <p className="text-sm text-muted-foreground flex-1">{connector.desc}</p>
                  <Button variant="outline" className="w-full mt-6 bg-transparent hover:bg-primary/5" disabled={connector.status === 'Coming Soon'}>
                    Configure
                  </Button>
                </div>
              ))}
            </div>
          </div>
        )}

        {activeTab === 'upload' && (
          <div className="space-y-6">
            <div className="p-4 bg-blue-500/10 border border-blue-500/20 rounded-lg flex gap-3">
              <ShieldCheck className="w-5 h-5 text-blue-500 shrink-0" />
              <div>
                <h4 className="text-sm font-medium text-blue-500">Zero-Retention Policy</h4>
                <p className="text-xs text-blue-500/80 mt-1">Files dropped here are processed entirely in-memory for vector embedding and knowledge graph extraction. The raw files are immediately purged and never stored on disk.</p>
              </div>
            </div>

            {/* Dropzone */}
            <div 
              {...getRootProps()} 
              className={`border-2 border-dashed rounded-xl p-12 text-center cursor-pointer transition-all duration-200 ease-in-out
                ${isDragActive ? 'border-primary bg-primary/5 scale-[1.02]' : 'border-border bg-card/30 hover:bg-card hover:border-primary/50'}
              `}
            >
              <input {...getInputProps()} />
              <div className="w-16 h-16 bg-muted rounded-full flex items-center justify-center mx-auto mb-6">
                <UploadCloud className={`w-8 h-8 ${isDragActive ? 'text-primary' : 'text-muted-foreground'}`} />
              </div>
              <h3 className="text-xl font-semibold mb-2 text-foreground">
                {isDragActive ? 'Drop files to index...' : 'Drag & drop files here'}
              </h3>
              <p className="text-muted-foreground mb-6">
                Supported formats: PDF, DOCX, XLSX, CSV, TXT (Max 50MB per file)
              </p>
              <Button variant="outline" className="mx-auto pointer-events-none">
                Browse Files
              </Button>
            </div>

            {/* File List */}
            {files.length > 0 && (
              <div className="mt-8">
                <div className="flex justify-between items-center mb-4">
                  <h4 className="font-semibold text-sm uppercase tracking-wider text-muted-foreground">
                    Queued for Indexing ({files.length})
                  </h4>
                  <Button 
                    onClick={handleUpload}
                    disabled={isUploading}
                    className="bg-primary text-primary-foreground shadow-lg shadow-primary/25"
                  >
                    {isUploading ? 'Extracting & Indexing...' : 'Extract & Index All'}
                  </Button>
                </div>
                
                <div className="space-y-3">
                  {files.map((file) => (
                    <div key={file.name} className="flex items-center justify-between p-4 bg-card border border-border rounded-lg shadow-sm">
                      <div className="flex items-center gap-4">
                        <div className="w-10 h-10 rounded bg-primary/10 flex items-center justify-center text-primary">
                          <File className="w-5 h-5" />
                        </div>
                        <div>
                          <p className="font-medium text-sm text-foreground truncate max-w-[300px]">{file.name}</p>
                          <p className="text-xs text-muted-foreground mt-0.5">{(file.size / 1024 / 1024).toFixed(2)} MB</p>
                        </div>
                      </div>
                      
                      <div className="flex items-center gap-4">
                        {isUploading ? (
                          <div className="flex items-center gap-2 text-sm text-muted-foreground">
                            <div className="w-4 h-4 border-2 border-primary border-t-transparent rounded-full animate-spin" />
                            Processing...
                          </div>
                        ) : (
                          <Button variant="ghost" size="icon" onClick={(e) => { e.stopPropagation(); removeFile(file.name); }}>
                            <X className="w-4 h-4 text-muted-foreground hover:text-destructive" />
                          </Button>
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
