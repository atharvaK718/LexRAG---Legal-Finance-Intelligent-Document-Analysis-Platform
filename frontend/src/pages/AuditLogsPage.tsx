import React from 'react';
import { ShieldCheck, Activity, Search, Download, Filter, Loader2 } from 'lucide-react';
import { Button } from '@/components/ui/Button';
import { Input } from '@/components/ui/Input';
import { Badge } from '@/components/ui/Badge';
import { useQuery } from '@tanstack/react-query';
import { fetchAuditLogs } from '@/api/client';

export function AuditLogsPage() {
  const { data: logs = [], isLoading, isError } = useQuery({
    queryKey: ['audit'],
    queryFn: fetchAuditLogs,
    retry: false
  });
  return (
    <div className="flex flex-col h-full bg-background overflow-hidden">
      <div className="p-6 border-b border-border bg-card/30 flex justify-between items-end">
        <div>
          <h1 className="text-2xl font-bold tracking-tight">Audit Logs</h1>
          <p className="text-sm text-muted-foreground mt-1 flex items-center gap-2">
            <ShieldCheck className="w-4 h-4 text-success" /> Compliance and security event tracking.
          </p>
        </div>
        <div className="flex gap-3">
          <div className="relative">
            <Search className="w-4 h-4 absolute left-3 top-1/2 -translate-y-1/2 text-muted-foreground" />
            <Input className="h-9 w-[250px] pl-9 bg-background" placeholder="Search events..." />
          </div>
          <Button variant="outline" size="icon" className="h-9 w-9"><Filter className="w-4 h-4" /></Button>
          <Button variant="outline" size="sm" className="h-9 gap-2"><Download className="w-4 h-4" /> Export CSV</Button>
        </div>
      </div>

      <div className="flex-1 overflow-auto p-6">
        <div className="border border-border rounded-xl bg-card overflow-hidden">
          <table className="w-full text-sm text-left">
            <thead className="bg-muted/50 text-muted-foreground border-b border-border">
              <tr>
                <th className="px-6 py-4 font-medium uppercase tracking-wider text-xs">Timestamp</th>
                <th className="px-6 py-4 font-medium uppercase tracking-wider text-xs">Event Type</th>
                <th className="px-6 py-4 font-medium uppercase tracking-wider text-xs">User / Actor</th>
                <th className="px-6 py-4 font-medium uppercase tracking-wider text-xs">IP Address</th>
                <th className="px-6 py-4 font-medium uppercase tracking-wider text-xs text-right">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-border/50 font-mono">
              {isLoading ? (
                <tr>
                  <td colSpan={5} className="text-center py-20 text-muted-foreground">
                    <Loader2 className="w-8 h-8 animate-spin mx-auto mb-4 text-primary" />
                    Loading audit logs...
                  </td>
                </tr>
              ) : isError || logs.length === 0 ? (
                <tr>
                  <td colSpan={5} className="text-center py-20 text-muted-foreground">
                    No audit logs found.
                  </td>
                </tr>
              ) : (
                logs.map((log: any) => (
                  <tr key={log.id} className="hover:bg-muted/30 transition-colors">
                    <td className="px-6 py-4 text-muted-foreground">{log.date}</td>
                    <td className="px-6 py-4">
                      <span className="text-primary font-medium">{log.event}</span>
                    </td>
                    <td className="px-6 py-4 text-foreground">{log.user}</td>
                    <td className="px-6 py-4 text-muted-foreground">{log.ip}</td>
                    <td className="px-6 py-4 text-right">
                      {log.status === 'SUCCESS' ? (
                        <Badge className="bg-success/10 text-success hover:bg-success/20 border-success/20">SUCCESS</Badge>
                      ) : (
                        <Badge className="bg-destructive/10 text-destructive hover:bg-destructive/20 border-destructive/20">FAILED</Badge>
                      )}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
