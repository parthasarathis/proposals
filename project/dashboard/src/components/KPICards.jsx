import React from 'react';
import { Cpu, Hash, Thermometer, Droplets, Wind, Waves, TestTube, Activity } from 'lucide-react';

export default function KPICards({ stats }) {
  const isWater = stats.domain === 'water_quality';

  const cards = isWater ? [
    {
      title: 'Active Nodes',
      value: stats.activeDevices || 0,
      unit: 'Sensors',
      icon: Cpu,
      color: 'from-blue-600 to-cyan-600',
      iconColor: 'text-cyan-400',
      borderColor: 'border-cyan-500/20',
      badge: 'Pico 2 W Water Fleet'
    },
    {
      title: 'Ledger Records',
      value: stats.totalTransactions || 0,
      unit: 'Blocks',
      icon: Hash,
      color: 'from-indigo-600 to-purple-600',
      iconColor: 'text-purple-400',
      borderColor: 'border-purple-500/20',
      badge: 'NBF Verified'
    },
    {
      title: 'Avg pH Level',
      value: stats.avgM1 !== undefined ? `${stats.avgM1}` : '7.2',
      unit: 'pH',
      icon: TestTube,
      color: 'from-teal-600 to-emerald-600',
      iconColor: 'text-teal-400',
      borderColor: 'border-teal-500/20',
      badge: 'Water Acidity'
    },
    {
      title: 'Avg Turbidity',
      value: stats.avgM2 !== undefined ? `${stats.avgM2}` : '4.5',
      unit: 'NTU',
      icon: Waves,
      color: 'from-amber-600 to-yellow-600',
      iconColor: 'text-amber-400',
      borderColor: 'border-amber-500/20',
      badge: 'Clarity Index'
    },
    {
      title: 'Dissolved Oxygen',
      value: stats.avgM3 !== undefined ? `${stats.avgM3}` : '7.8',
      unit: 'mg/L',
      icon: Activity,
      color: 'from-sky-600 to-blue-600',
      iconColor: 'text-sky-400',
      borderColor: 'border-sky-500/20',
      badge: 'Aquatic Health'
    }
  ] : [
    {
      title: 'Active Devices',
      value: stats.activeDevices || 0,
      unit: 'Nodes',
      icon: Cpu,
      color: 'from-blue-600 to-cyan-600',
      iconColor: 'text-cyan-400',
      borderColor: 'border-cyan-500/20',
      badge: 'Pico 2 W Fleet'
    },
    {
      title: 'Total Transactions',
      value: stats.totalTransactions || 0,
      unit: 'Blocks',
      icon: Hash,
      color: 'from-indigo-600 to-purple-600',
      iconColor: 'text-purple-400',
      borderColor: 'border-purple-500/20',
      badge: 'NBF Ledger'
    },
    {
      title: 'Avg Temperature',
      value: stats.avgTemperature ? `${stats.avgTemperature}` : '0.0',
      unit: '°C',
      icon: Thermometer,
      color: 'from-amber-600 to-rose-600',
      iconColor: 'text-amber-400',
      borderColor: 'border-amber-500/20',
      badge: 'Live Sensor'
    },
    {
      title: 'Avg Humidity',
      value: stats.avgHumidity ? `${stats.avgHumidity}` : '0.0',
      unit: '%',
      icon: Droplets,
      color: 'from-teal-600 to-emerald-600',
      iconColor: 'text-teal-400',
      borderColor: 'border-teal-500/20',
      badge: 'Ambient'
    },
    {
      title: 'Avg Air Quality',
      value: stats.avgAirQuality || 0,
      unit: 'AQI',
      icon: Wind,
      color: 'from-emerald-600 to-green-600',
      iconColor: 'text-emerald-400',
      borderColor: 'border-emerald-500/20',
      badge: 'Environmental'
    }
  ];

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-4">
      {cards.map((card, idx) => {
        const Icon = card.icon;
        return (
          <div
            key={idx}
            className={`glass-card p-5 rounded-2xl border ${card.borderColor} flex flex-col justify-between relative overflow-hidden group`}
          >
            {/* Background Glow */}
            <div className={`absolute -right-6 -bottom-6 w-24 h-24 bg-gradient-to-br ${card.color} opacity-10 blur-xl group-hover:opacity-25 transition duration-300`}></div>

            <div className="flex items-center justify-between">
              <span className="text-xs font-semibold text-slate-400 tracking-wider uppercase">
                {card.title}
              </span>
              <div className={`p-2 rounded-xl bg-slate-900/90 border border-slate-800 ${card.iconColor}`}>
                <Icon className="w-5 h-5" />
              </div>
            </div>

            <div className="mt-4 flex items-baseline justify-between">
              <div>
                <span className="text-3xl font-extrabold text-white tracking-tight">
                  {card.value}
                </span>
                <span className="ml-1.5 text-xs text-slate-400 font-medium">
                  {card.unit}
                </span>
              </div>
              <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full bg-slate-800/80 text-slate-300 border border-slate-700">
                {card.badge}
              </span>
            </div>
          </div>
        );
      })}
    </div>
  );
}
