import React, { useState } from 'react';
import { Search, Filter, History, Copy, Check, ExternalLink, RefreshCw } from 'lucide-react';

export default function TxHistoryTable({ records, onRefresh }) {
  const [searchTerm, setSearchTerm] = useState('');
  const [statusFilter, setStatusFilter] = useState('ALL');
  const [copiedHash, setCopiedHash] = useState(null);

  const handleCopy = (hash) => {
    navigator.clipboard.writeText(hash);
    setCopiedHash(hash);
    setTimeout(() => setCopiedHash(null), 2000);
  };

  const filteredRecords = records.filter((r) => {
    const matchesSearch =
      r.deviceId.toLowerCase().includes(searchTerm.toLowerCase()) ||
      r.txHash.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesStatus = statusFilter === 'ALL' || r.status === statusFilter;
    return matchesSearch && matchesStatus;
  });

  return (
    <div className="glass-panel p-6 rounded-2xl border border-slate-800">
      <div className="flex flex-wrap items-center justify-between gap-4 mb-6">
        <div className="flex items-center space-x-2">
          <History className="w-5 h-5 text-indigo-400" />
          <h3 className="text-base font-bold text-white">NBF Lite Blockchain Ledger History</h3>
        </div>

        {/* Controls: Search & Filter */}
        <div className="flex flex-wrap items-center gap-3 w-full sm:w-auto">
          {/* Search Box */}
          <div className="relative flex-1 sm:w-64">
            <Search className="w-4 h-4 text-slate-500 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              placeholder="Search Device or Tx Hash..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-9 pr-4 py-1.5 rounded-xl bg-slate-900 border border-slate-800 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-sky-500 transition"
            />
          </div>

          {/* Status Filter */}
          <div className="relative">
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="appearance-none bg-slate-900 border border-slate-800 rounded-xl px-3 py-1.5 pr-8 text-xs text-slate-300 focus:outline-none focus:border-sky-500 cursor-pointer font-mono"
            >
              <option value="ALL">All Statuses</option>
              <option value="NORMAL">NORMAL</option>
              <option value="WARNING">WARNING</option>
              <option value="CRITICAL">CRITICAL</option>
            </select>
            <Filter className="w-3.5 h-3.5 text-slate-500 absolute right-2.5 top-1/2 -translate-y-1/2 pointer-events-none" />
          </div>

          <button
            onClick={onRefresh}
            className="p-2 bg-slate-900 border border-slate-800 hover:bg-slate-800 rounded-xl text-slate-400 hover:text-white transition"
            title="Refresh List"
          >
            <RefreshCw className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Table */}
      <div className="overflow-x-auto">
        <table className="w-full text-left text-xs border-collapse">
          <thead>
            <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-semibold">
              <th className="py-3 px-4">Block #</th>
              <th className="py-3 px-4">Transaction Hash</th>
              <th className="py-3 px-4">Device ID</th>
              <th className="py-3 px-4">Sensor Values</th>
              <th className="py-3 px-4">Status</th>
              <th className="py-3 px-4">Timestamp</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/60">
            {filteredRecords.length > 0 ? (
              filteredRecords.map((r, idx) => (
                <tr key={idx} className="hover:bg-slate-800/30 transition group">
                  <td className="py-3.5 px-4 font-mono font-bold text-sky-400">
                    #{r.blockNumber}
                  </td>
                  <td className="py-3.5 px-4 font-mono text-slate-300">
                    <div className="flex items-center space-x-2">
                      <span className="truncate max-w-[180px] sm:max-w-[240px]" title={r.txHash}>
                        {r.txHash}
                      </span>
                      <button
                        onClick={() => handleCopy(r.txHash)}
                        className="opacity-0 group-hover:opacity-100 p-1 hover:bg-slate-700 rounded text-slate-400 hover:text-white transition"
                        title="Copy Tx Hash"
                      >
                        {copiedHash === r.txHash ? (
                          <Check className="w-3.5 h-3.5 text-emerald-400" />
                        ) : (
                          <Copy className="w-3.5 h-3.5" />
                        )}
                      </button>
                    </div>
                  </td>
                  <td className="py-3.5 px-4 font-mono font-semibold text-slate-200">
                    {r.deviceId}
                  </td>
                  <td className="py-3.5 px-4 font-mono">
                    <span className="text-amber-400">{r.temperature}°C</span> |{' '}
                    <span className="text-teal-400">{r.humidity}%</span> |{' '}
                    <span className="text-purple-400">{r.airQuality} AQI</span>
                  </td>
                  <td className="py-3.5 px-4">
                    <span
                      className={`inline-block px-2 py-0.5 rounded text-[11px] font-bold font-mono ${
                        r.status === 'CRITICAL'
                          ? 'bg-rose-950/80 text-rose-400 border border-rose-800/60'
                          : r.status === 'WARNING'
                          ? 'bg-amber-950/80 text-amber-400 border border-amber-800/60'
                          : 'bg-emerald-950/80 text-emerald-400 border border-emerald-800/60'
                      }`}
                    >
                      {r.status}
                    </span>
                  </td>
                  <td className="py-3.5 px-4 text-slate-400 font-mono">
                    {r.timestamp ? r.timestamp.replace('T', ' ').replace('Z', '') : ''}
                  </td>
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan="6" className="py-8 text-center text-slate-500 font-mono">
                  No transaction records found matching search filters.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
