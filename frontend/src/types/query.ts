import { SourceDocument } from './source';
import { ConflictDetail } from './conflict';

export type QueryType = 'FACTUAL_EXTRACTION' | 'COMPARISON' | 'SUMMARIZATION' | 'DEFINITION_LOOKUP' | 'LEGAL_REASONING' | 'TIMELINE' | 'UNKNOWN';

export interface VerificationData {
  is_passed: boolean;
  confidence_level: 'HIGH' | 'MEDIUM' | 'LOW';
  score: number;
  flags: string[];
  raw_results?: any;
}

export interface QueryResponse {
  answer: string;
  confidence: number;
  confidence_level: 'HIGH' | 'MEDIUM' | 'LOW';
  verification: VerificationData;
  sources: SourceDocument[];
  conflicts?: ConflictDetail[];
  structuredData?: any;
}

export interface QueryHistoryItem {
  id: string;
  query: string;
  timestamp: string;
  type: QueryType;
  confidence: number;
  documents_queried: string[];
}
