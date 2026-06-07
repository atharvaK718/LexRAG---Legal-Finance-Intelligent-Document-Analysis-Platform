export type ConflictType = 'INTER_DOCUMENT' | 'INTRA_DOCUMENT' | 'AMENDMENT' | 'DEFINITION_MISMATCH';

export interface ConflictDetail {
  id: string;
  type: ConflictType;
  description: string;
  sourceA: ConflictSource;
  sourceB: ConflictSource;
  severity: 'high' | 'medium' | 'low';
}

export interface ConflictSource {
  document_id: string;
  section_path: string;
  text: string;
  effective_date?: string;
}
