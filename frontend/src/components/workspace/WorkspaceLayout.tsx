'use client';

import React from 'react';
import { Panel, PanelGroup, PanelResizeHandle } from 'react-resizable-panels';
import { useWorkspaceStore } from '@/stores/workspaceStore';
import { QueryPanel } from './QueryPanel';
import { AnswerPanel } from './AnswerPanel';
import { ContextPanel } from './ContextPanel';

export function WorkspaceLayout() {
  const { leftPanelSize, rightPanelSize, setPanelSizes } = useWorkspaceStore();

  const handleLayout = (sizes: number[]) => {
    if (sizes.length === 3) {
      setPanelSizes(sizes[0], sizes[2]);
    }
  };

  return (
    <PanelGroup 
      direction="horizontal" 
      onLayout={handleLayout}
      className="h-full w-full"
    >
      {/* LEFT PANEL: Query Input & Settings */}
      <Panel defaultSize={leftPanelSize} minSize={15} maxSize={30}>
        <QueryPanel />
      </Panel>

      <PanelResizeHandle className="w-2 bg-transparent hover:bg-primary/20 transition-colors relative z-10 cursor-col-resize group flex items-center justify-center">
        <div className="h-8 w-1 bg-border group-hover:bg-primary rounded-full transition-colors" />
      </PanelResizeHandle>

      {/* CENTER PANEL: Answer & Main Content */}
      <Panel defaultSize={100 - leftPanelSize - rightPanelSize} minSize={40}>
        <AnswerPanel />
      </Panel>

      <PanelResizeHandle className="w-2 bg-transparent hover:bg-primary/20 transition-colors relative z-10 cursor-col-resize group flex items-center justify-center">
        <div className="h-8 w-1 bg-border group-hover:bg-primary rounded-full transition-colors" />
      </PanelResizeHandle>

      {/* RIGHT PANEL: Context, Sources & Confidence */}
      <Panel defaultSize={rightPanelSize} minSize={20} maxSize={35}>
        <ContextPanel />
      </Panel>
    </PanelGroup>
  );
}
