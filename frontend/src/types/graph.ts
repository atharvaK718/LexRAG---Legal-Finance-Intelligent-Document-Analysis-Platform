export type NodeType = 'Document' | 'Chunk' | 'DefinedTerm' | 'Party' | 'Date';
export type EdgeType = 'CONTAINS' | 'REFERENCES' | 'DEFINES' | 'IS_PARTY_TO' | 'CONFLICTS_WITH' | 'AMENDS';

export interface GraphNode {
  id: string;
  type: NodeType;
  label: string;
  properties?: Record<string, any>;
}

export interface GraphEdge {
  id: string;
  source: string;
  target: string;
  type: EdgeType;
  properties?: Record<string, any>;
}

export interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}
