import React from 'react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { Sidebar } from '@/components/layout/Sidebar';
import { Header } from '@/components/layout/Header';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { WorkspaceLayout } from '@/components/workspace/WorkspaceLayout';
import { AllDocumentsPage } from '@/pages/AllDocumentsPage';
import { CollectionsPage } from '@/pages/CollectionsPage';
import { DataSourcesPage } from '@/pages/DataSourcesPage';
import { LoginPage } from '@/pages/LoginPage';
import { CompareDocsPage } from '@/pages/CompareDocsPage';
import { KnowledgeGraphPage } from '@/pages/KnowledgeGraphPage';
import { HistoryPage } from '@/pages/HistoryPage';
import { SavedAnswersPage } from '@/pages/SavedAnswersPage';
import { AuditLogsPage } from '@/pages/AuditLogsPage';
import { SettingsPage } from '@/pages/SettingsPage';
import { useAuthStore } from '@/stores/authStore';

const queryClient = new QueryClient();

// Route Protection Wrapper
const ProtectedRoute = ({ children }: { children: React.ReactNode }) => {
  const isAuthenticated = useAuthStore(state => state.isAuthenticated);
  
  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }
  
  return <>{children}</>;
};

// Layout for authenticated users
const AuthenticatedLayout = ({ children }: { children: React.ReactNode }) => (
  <div className="h-screen w-screen flex overflow-hidden bg-background text-foreground">
    <Sidebar />
    <div className="flex-1 flex flex-col overflow-hidden">
      <Header />
      <main className="flex-1 overflow-hidden">
        {children}
      </main>
    </div>
  </div>
);

export default function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <Routes>
          {/* Public Routes */}
          <Route path="/login" element={<LoginPage />} />
          
          {/* Protected Routes (wrapped in AuthenticatedLayout) */}
          <Route path="/*" element={
            <ProtectedRoute>
              <AuthenticatedLayout>
                <Routes>
                  <Route path="/" element={<Navigate to="/workspace" replace />} />
                  <Route path="/workspace" element={<WorkspaceLayout />} />
                  <Route path="/documents" element={<AllDocumentsPage />} />
                  <Route path="/collections" element={<CollectionsPage />} />
                  <Route path="/datasources" element={<DataSourcesPage />} />
                  <Route path="/compare" element={<CompareDocsPage />} />
                  <Route path="/graph" element={<KnowledgeGraphPage />} />
                  <Route path="/history" element={<HistoryPage />} />
                  <Route path="/saved" element={<SavedAnswersPage />} />
                  <Route path="/audit" element={<AuditLogsPage />} />
                  <Route path="/settings" element={<SettingsPage />} />
                  <Route path="*" element={
                    <div className="flex items-center justify-center h-full text-muted-foreground bg-background">
                      <div className="text-center">
                        <h2 className="text-2xl font-bold text-foreground mb-2">404 - Not Found</h2>
                        <p>The requested page does not exist.</p>
                      </div>
                    </div>
                  } />
                </Routes>
              </AuthenticatedLayout>
            </ProtectedRoute>
          } />
        </Routes>
      </BrowserRouter>
    </QueryClientProvider>
  );
}
