// Mock Data API to simulate backend network requests
export const fetchDocuments = async () => {
  await new Promise(resolve => setTimeout(resolve, 800)); // Simulate network latency
  return [
    { id: '1', name: 'Master_Service_Agreement_Acme.pdf', type: 'PDF', size: '2.4 MB', uploaded: '2026-07-15', status: 'Indexed', tags: ['Legal', 'MSA'] },
    { id: '2', name: 'Q3_Financial_Report_2025.xlsx', type: 'XLSX', size: '1.1 MB', uploaded: '2026-07-14', status: 'Indexed', tags: ['Finance', 'Q3'] },
    { id: '3', name: 'Employment_Contract_Template.docx', type: 'DOCX', size: '45 KB', uploaded: '2026-07-10', status: 'Indexed', tags: ['HR', 'Template'] },
    { id: '4', name: 'Non_Disclosure_Agreement_Globex.pdf', type: 'PDF', size: '1.2 MB', uploaded: '2026-07-09', status: 'Processing', tags: ['Legal', 'NDA'] },
    { id: '5', name: 'Merger_Acquisition_Term_Sheet.pdf', type: 'PDF', size: '3.8 MB', uploaded: '2026-07-08', status: 'Failed', tags: ['M&A', 'Urgent'] },
    { id: '6', name: 'Q4_Projections_Draft.xlsx', type: 'XLSX', size: '890 KB', uploaded: '2026-07-05', status: 'Indexed', tags: ['Finance', 'Draft'] },
  ];
};

export const fetchCollections = async () => {
  await new Promise(resolve => setTimeout(resolve, 600)); // Simulate network latency
  return [
    { id: '1', name: 'Acme Merger 2026', docs: 45, updated: '2 hours ago', color: 'bg-blue-500', isStarred: true },
    { id: '2', name: 'Q3 Financial Audits', docs: 12, updated: '1 day ago', color: 'bg-green-500', isStarred: true },
    { id: '3', name: 'Employee NDAs', docs: 85, updated: '3 days ago', color: 'bg-indigo-500', isStarred: false },
    { id: '4', name: 'Tax Returns 2025', docs: 4, updated: '1 week ago', color: 'bg-orange-500', isStarred: false },
    { id: '5', name: 'Litigation Hold - Smith', docs: 18, updated: '2 weeks ago', color: 'bg-red-500', isStarred: false },
    { id: '6', name: 'Standard Templates', docs: 6, updated: '1 month ago', color: 'bg-gray-500', isStarred: false },
  ];
};
