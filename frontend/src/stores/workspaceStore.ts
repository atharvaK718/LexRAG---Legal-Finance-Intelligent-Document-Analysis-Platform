import { create } from 'zustand';
import { QueryType, QueryResponse } from '@/types/query';
import { Document } from '@/types/document';
import { GraphData } from '@/types/graph';
import { ConflictDetail } from '@/types/conflict';

interface WorkspaceState {
  // Query Input State
  currentQuery: string;
  queryMode: 'Ask' | 'Compare' | 'Extract' | 'Analyze' | 'Timeline';
  selectedDocuments: Document[];
  selectedCollectionId: string | null;
  
  // Streaming & Pipeline State
  isStreaming: boolean;
  streamedText: string;
  pipelineStage: string | null;
  pipelineProgress: number;
  
  // Answer State
  currentAnswer: QueryResponse | null;
  conflicts: ConflictDetail[];
  graphData: GraphData | null;
  
  // UI State
  leftPanelSize: number;
  rightPanelSize: number;
  activeCenterTab: string;
  highlightedChunkIds: string[];
  
  // Actions
  setQuery: (query: string) => void;
  setQueryMode: (mode: WorkspaceState['queryMode']) => void;
  toggleDocumentSelection: (doc: Document) => void;
  clearDocumentSelection: () => void;
  
  startStreaming: () => void;
  appendStreamText: (text: string) => void;
  setPipelineStatus: (stage: string, progress: number) => void;
  finishStreaming: (response: QueryResponse) => void;
  cancelQuery: () => void;
  
  setPanelSizes: (left: number, right: number) => void;
  setActiveCenterTab: (tab: string) => void;
  setHighlightedChunks: (ids: string[]) => void;
  
  clearWorkspace: () => void;
}

export const useWorkspaceStore = create<WorkspaceState>((set) => ({
  // Initial State
  currentQuery: '',
  queryMode: 'Ask',
  selectedDocuments: [],
  selectedCollectionId: null,
  
  isStreaming: false,
  streamedText: '',
  pipelineStage: null,
  pipelineProgress: 0,
  
  currentAnswer: null,
  conflicts: [],
  graphData: null,
  
  leftPanelSize: 20, // percentage
  rightPanelSize: 25, // percentage
  activeCenterTab: 'answer',
  highlightedChunkIds: [],
  
  // Actions
  setQuery: (query) => set({ currentQuery: query }),
  setQueryMode: (mode) => set({ queryMode: mode }),
  
  toggleDocumentSelection: (doc) => set((state) => {
    const isSelected = state.selectedDocuments.some(d => d.id === doc.id);
    if (isSelected) {
      return { selectedDocuments: state.selectedDocuments.filter(d => d.id !== doc.id) };
    }
    return { selectedDocuments: [...state.selectedDocuments, doc] };
  }),
  clearDocumentSelection: () => set({ selectedDocuments: [] }),
  
  startStreaming: () => set({ 
    isStreaming: true, 
    streamedText: '', 
    currentAnswer: null,
    conflicts: [],
    graphData: null,
    pipelineStage: 'Initializing...',
    pipelineProgress: 0,
    activeCenterTab: 'answer'
  }),
  
  appendStreamText: (text) => set((state) => ({ 
    streamedText: state.streamedText + text 
  })),
  
  setPipelineStatus: (stage, progress) => set({ 
    pipelineStage: stage, 
    pipelineProgress: progress 
  }),
  
  finishStreaming: (response) => set({
    isStreaming: false,
    currentAnswer: response,
    streamedText: response.answer,
    conflicts: response.conflicts || [],
    pipelineStage: 'Complete',
    pipelineProgress: 100
  }),
  
  cancelQuery: () => set({
    isStreaming: false,
    pipelineStage: 'Cancelled',
  }),
  
  setPanelSizes: (left, right) => set({ leftPanelSize: left, rightPanelSize: right }),
  setActiveCenterTab: (tab) => set({ activeCenterTab: tab }),
  setHighlightedChunks: (ids) => set({ highlightedChunkIds: ids }),
  
  clearWorkspace: () => set({
    currentQuery: '',
    currentAnswer: null,
    streamedText: '',
    conflicts: [],
    graphData: null,
    highlightedChunkIds: []
  })
}));
