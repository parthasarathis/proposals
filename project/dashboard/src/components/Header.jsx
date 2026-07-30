import React from 'react';
import { Cpu, ShieldCheck, Activity, RefreshCw } from 'lucide-react';

export default function Header({ isConnected, stats, onRefresh, activeDomain, onToggleDomain }) {
  return (
    <header className="glass-panel sticky top-0 z-50 px-6 py-4 border-b border-slate-800 flex flex-wrap items-center justify-between gap-4">
      <div className="flex items-center space-x-3">
        <div className="p-2.5 bg-gradient-to-tr from-sky-600 to-indigo-600 rounded-xl shadow-lg shadow-sky-500/20">
          <Cpu className="w-7 h-7 text-white animate-pulse-slow" />
        </div>
        <div>
          <div className="flex items-center space-x-2">
            <h1 className="text-xl font-bold bg-gradient-to-r from-white via-slate-200 to-sky-400 bg-clip-text text-transparent">
              IoT Blockchain Dashboard
            </h1>
            <span className="px-2.5 py-0.5 text-xs font-semibold bg-sky-950 text-sky-400 border border-sky-800/60 rounded-full">
              Pico 2 W
            </span>
          </div>
          <p className="text-xs text-slate-400 flex items-center gap-1.5 mt-0.5">
            <span>Powered by Vishvasya NBF Lite</span>
            <span className="w-1 h-1 rounded-full bg-slate-600"></span>
            <span className="text-slate-500">Fabric/Sawtooth Core</span>
          </p>
        </div>
      </div>

      <div className="flex items-center space-x-3">
        {/* Domain Switcher */}
        <button
          onClick={onToggleDomain}
          className="flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-sky-950/60 hover:bg-sky-900/60 border border-sky-700/60 text-xs font-bold text-sky-300 transition shadow-sm"
        >
          <Activity className="w-4 h-4 text-cyan-400" />
          <span>Domain: {activeDomain === 'water_quality' ? '🌊 Water Quality' : '🌡️ Climate & Env'}</span>
        </button>

        {/* Connection Status Badge */}
        <div className="flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-slate-900/80 border border-slate-800 text-xs font-medium">
          <span className={`w-2.5 h-2.5 rounded-full ${isConnected ? 'bg-emerald-500 shadow-sm shadow-emerald-500/50 animate-pulse' : 'bg-rose-500'}`}></span>
          <span className={isConnected ? 'text-emerald-400' : 'text-rose-400'}>
            {isConnected ? 'WebSocket Live' : 'Disconnected'}
          </span>
        </div>

        {/* NBF Network Node Badge */}
        <div className="hidden sm:flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-emerald-950/40 border border-emerald-800/50 text-xs font-medium text-emerald-400">
          <ShieldCheck className="w-4 h-4 text-emerald-400" />
          <span>NBF Lite Node: Active</span>
        </div>

        {/* Manual Refresh Button */}
        <button
          onClick={onRefresh}
          className="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white border border-slate-700 transition"
          title="Refresh Data"
        >
          <RefreshCw className="w-4 h-4" />
        </button>
      </div>
    </header>
  );
}
