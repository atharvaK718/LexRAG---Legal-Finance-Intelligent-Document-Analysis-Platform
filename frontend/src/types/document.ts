export interface Document {
  id: string;
  filename: string;
  collection_id?: string;
  status: 'processing' | 'ready' | 'failed';
  file_size_bytes: number;
  created_at: string;
  metadata: DocumentMetadata;
}

export interface DocumentMetadata {
  document_type?: string;
  governing_law?: string;
  effective_date?: string;
  parties?: Party[];
  [key: string]: any;
}

export interface Party {
  name: string;
  role: string;
}

export interface Collection {
  id: string;
  name: string;
  description: string;
  document_count: number;
  created_at: string;
}
