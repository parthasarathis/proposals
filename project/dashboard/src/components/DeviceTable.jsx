import React from 'react';
import { Cpu, Thermometer, Droplets, Wind, Clock, AlertTriangle, CheckCircle, XCircle } from 'lucide-react';

export default function DeviceTable({ devices }) {
  const getStatusBadge = (status) => {
    switch (status) {
      case 'CRITICAL':
        return (
          <span className="inline-flex items-center px-2.5 py-1 rounded-md text-xs font-semibold bg-rose-950/80 text-rose-400 border border-rose-800/60">
            <XCircle className="w-3.5 h-3.5 mr-1" />
            CRITICAL
          </span>
        );
      case 'WARNING':
        return (
          <span className="inline-flex items-center px-2.5 py-1 rounded-md text-xs font-semibold bg-amber-950/80 text-amber-400 border border-amber-800/60">
            <AlertTriangle className="w-3.5 h-3.5 mr-1" />
            WARNING
          </span>
        );
      default:
        return (
          <span className="inline-flex items-center px-2.5 py-1 rounded-md text-xs font-semibold bg-emerald-950/80 text-emerald-400 border border-emerald-800/60">
            <CheckCircle className="w-3.5 h-3.5 mr-1" />
            NORMAL
          </span>
        );
    }
  };

  return (
    <div className="glass-panel p-6 rounded-2xl border border-slate-800">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-x-2">
          <Cpu className="w-5 h-5 text-sky-400" />
          <h3 className="text-base font-bold text-white">Raspberry Pi Pico 2 W Fleet</h3>
        </div>
        <span className="text-xs font-mono text-slate-400 bg-slate-900 px-3 py-1 rounded-lg border border-slate-800">
          Total Devices: {devices.length}
        </span>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full text-left text-xs border-collapse">
          <thead>
            <tr className="border-b border-slate-800 text-slate-400 uppercase tracking-wider font-semibold">
              <th className="py-3 px-4">Device ID</th>
              <th className="py-3 px-4">Status</th>
              <th className="py-3 px-4">Current Temp</th>
              <th className="py-3 px-4">Humidity</th>
              <th className="py-3 px-4">Air Quality</th>
              <th className="py-3 px-4">Total Tx</th>
              <th className="py-3 px-4">Last Telemetry</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/60">
            {devices.length > 0 ? (
              devices.map((device) => (
                <tr key={device.deviceId} className="hover:bg-slate-800/40 transition">
                  <td className="py-3.5 px-4 font-mono font-bold text-sky-300 flex items-center space-x-2">
                    <span className="w-2 h-2 rounded-full bg-sky-400"></span>
                    <span>{device.deviceId}</span>
                  </td>
                  <td className="py-3.5 px-4">{getStatusBadge(device.status)}</td>
                  <td className="py-3.5 px-4 font-mono font-medium text-slate-200">
                    <span className="text-amber-400 font-bold">{device.temperature}</span> °C
                  </td>
                  <td className="py-3.5 px-4 font-mono font-medium text-slate-200">
                    <span className="text-teal-400 font-bold">{device.humidity}</span> %
                  </td>
                  <td className="py-3.5 px-4 font-mono font-medium text-slate-200">
                    <span className="text-purple-400 font-bold">{device.airQuality}</span> AQI
                  </td>
                  <td className="py-3.5 px-4 font-mono text-slate-300">
                    {device.totalRecords || 1}
                  </td>
                  <td className="py-3.5 px-4 text-slate-400 font-mono">
                    {device.lastSeen ? device.lastSeen.replace('T', ' ').replace('Z', '') : 'Just now'}
                  </td>
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan="7" className="py-8 text-center text-slate-500 font-mono">
                  No active Pico 2 W devices detected yet. Start the simulator script.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
