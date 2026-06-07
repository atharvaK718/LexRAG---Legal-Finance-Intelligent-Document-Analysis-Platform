export interface SourceDocument {
  id?: string;
  document_id: string;
  section_path?: string;
  text_excerpt: string;
  relevance_score: number;
  chunk_type?: 'text' | 'table' | 'definition' | 'recital';
  metadata?: any;
}

export interface InlineCitation {
  id: string;
  number: number;
  source: SourceDocument;
}
