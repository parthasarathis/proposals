import React, { useState } from 'react';
import { ShieldCheck, Box, Hash, Clock, CheckCircle2, Copy, Check } from 'lucide-react';

export default function BlockchainPanel({ latestBlock }) {
  const [copied, setCopied] = useState(false);

  const handleCopy = (text) => {
    if (!text) return;
    navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="glass-panel p-6 rounded-2xl border border-sky-900/40 relative overflow-hidden bg-gradient-to-br from-slate-900/90 via-slate-900/60 to-sky-950/40">
      {/* Visual background glow */}
      <div className="absolute top-0 right-0 w-80 h-80 bg-sky-500/10 rounded-full blur-3xl pointer-events-none"></div>

      <div className="flex flex-wrap items-center justify-between gap-4 mb-6 border-b border-slate-800/80 pb-4">
        <div className="flex items-center space-x-3">
          <div className="p-2.5 bg-sky-500/10 border border-sky-500/30 rounded-xl text-sky-400">
            <ShieldCheck className="w-6 h-6" />
          </div>
          <div>
            <h2 className="text-base font-bold text-white flex items-center gap-2">
              NBF Lite Blockchain Explorer
              <span className="text-[10px] px-2 py-0.5 rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 font-mono">
                Vishvasya Fabric Consensus
              </span>
            </h2>
            <p className="text-xs text-slate-400">
              Channel: <span className="font-mono text-sky-300">iot-academia-channel</span> | Chaincode: <span className="font-mono text-sky-300">pico2w_sensor_cc</span>
            </p>
          </div>
        </div>

        <div className="flex items-center space-x-3">
          <div className="px-3 py-1 rounded-lg bg-slate-900 border border-slate-800 text-xs font-mono text-slate-300 flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
            <span>Block Height: #{latestBlock?.blockNumber || 1042}</span>
          </div>
        </div>
      </div>

      {/* Latest Transaction Highlight Card */}
      {latestBlock ? (
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 bg-slate-950/80 p-4 rounded-xl border border-slate-800/90">
          {/* Block Number */}
          <div className="flex items-center space-x-3 p-3 rounded-lg bg-slate-900/60 border border-slate-800">
            <Box className="w-5 h-5 text-sky-400" />
            <div>
              <span className="text-[10px] font-semibold text-slate-500 uppercase tracking-wider block">Block Number</span>
              <span className="text-sm font-bold font-mono text-white">#{latestBlock.blockNumber}</span>
            </div>
          </div>

          {/* Tx Hash */}
          <div className="flex items-center space-x-3 p-3 rounded-lg bg-slate-900/60 border border-slate-800 md:col-span-2">
            <Hash className="w-5 h-5 text-purple-400 flex-shrink-0" />
            <div className="overflow-hidden w-full">
              <span className="text-[10px] font-semibold text-slate-500 uppercase tracking-wider block">Latest Tx Hash</span>
              <div className="flex items-center justify-between">
                <span className="text-xs font-mono text-sky-300 truncate" title={latestBlock.txHash}>
                  {latestBlock.txHash}
                </span>
                <button
                  onClick={() => handleCopy(latestBlock.txHash)}
                  className="ml-2 p-1 hover:bg-slate-800 rounded text-slate-400 hover:text-white transition"
                  title="Copy Hash"
                >
                  {copied ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
                </button>
              </div>
            </div>
          </div>

          {/* Transaction Status */}
          <div className="flex items-center space-x-3 p-3 rounded-lg bg-emerald-950/30 border border-emerald-800/40">
            <CheckCircle2 className="w-5 h-5 text-emerald-400" />
            <div>
              <span className="text-[10px] font-semibold text-slate-500 uppercase tracking-wider block">Status</span>
              <span className="text-xs font-bold text-emerald-400 tracking-wide font-mono">
                {latestBlock.status || 'COMMITTED'}
              </span>
            </div>
          </div>
        </div>
      ) : (
        <div className="p-6 text-center text-slate-500 text-sm font-mono bg-slate-950/40 rounded-xl border border-slate-800">
          Waiting for first IoT transaction block from Pico 2 W simulator...
        </div>
      )}
    </div>
  );
}
