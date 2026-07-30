import React, { useState, useEffect } from 'react';
import { io } from 'socket.io-client';
import Header from './components/Header';
import KPICards from './components/KPICards';
import BlockchainPanel from './components/BlockchainPanel';
import ChartsPanel from './components/ChartsPanel';
import DeviceTable from './components/DeviceTable';
import TxHistoryTable from './components/TxHistoryTable';

const BACKEND_URL = 'http://localhost:5055';

export default function App() {
  const [isConnected, setIsConnected] = useState(false);
  const [stats, setStats] = useState({
    activeDevices: 0,
    totalTransactions: 0,
    avgTemperature: 0.0,
    avgHumidity: 0.0,
    avgAirQuality: 0
  });
  const [devices, setDevices] = useState([]);
  const [records, setRecords] = useState([]);
  const [latestBlock, setLatestBlock] = useState(null);

  const [activeDomain, setActiveDomain] = useState('environment');

  const handleToggleDomain = async () => {
    const nextDomain = activeDomain === 'environment' ? 'water_quality' : 'environment';
    try {
      await fetch(`${BACKEND_URL}/domain`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ domain: nextDomain })
      });
      setActiveDomain(nextDomain);
      fetchData();
    } catch (err) {
      console.error('Failed to toggle domain:', err);
    }
  };

  const fetchData = async () => {
    try {
      const [resStats, resDevices, resRecords, resDomain] = await Promise.all([
        fetch(`${BACKEND_URL}/stats`).then(res => res.json()).catch(() => null),
        fetch(`${BACKEND_URL}/devices`).then(res => res.json()).catch(() => []),
        fetch(`${BACKEND_URL}/records?limit=50`).then(res => res.json()).catch(() => ({ records: [] })),
        fetch(`${BACKEND_URL}/domain`).then(res => res.json()).catch(() => null)
      ]);

      if (resStats) setStats(resStats);
      if (Array.isArray(resDevices)) setDevices(resDevices);
      if (resDomain && resDomain.domain) setActiveDomain(resDomain.domain);
      if (resRecords && Array.isArray(resRecords.records)) {
        setRecords(resRecords.records);
        if (resRecords.records.length > 0 && !latestBlock) {
          setLatestBlock(resRecords.records[0]);
        }
      }
    } catch (err) {
      console.error('Error fetching initial backend data:', err);
    }
  };

  useEffect(() => {
    fetchData();

    // Setup Socket.IO connection
    const socket = io(BACKEND_URL, {
      transports: ['websocket', 'polling'],
      reconnectionAttempts: 10,
      reconnectionDelay: 2000
    });

    socket.on('connect', () => {
      console.log('⚡ Connected to NBF Backend WebSockets');
      setIsConnected(true);
    });

    socket.on('disconnect', () => {
      console.log('⚠️ Disconnected from NBF Backend WebSockets');
      setIsConnected(false);
    });

    socket.on('sensor_update', (data) => {
      if (data.stats) setStats(data.stats);

      if (data.device) {
        setDevices(prev => {
          const index = prev.findIndex(d => d.deviceId === data.device.deviceId);
          if (index >= 0) {
            const updated = [...prev];
            updated[index] = data.device;
            return updated;
          }
          return [...prev, data.device];
        });
      }

      if (data.record) {
        setRecords(prev => [data.record, ...prev.slice(0, 49)]);
        setLatestBlock(data.record);
      }
    });

    socket.on('new_block', (blockData) => {
      setLatestBlock(prev => ({
        ...prev,
        ...blockData
      }));
    });

    return () => {
      socket.disconnect();
    };
  }, []);

  return (
    <div className="min-h-screen bg-[#0B0F19] text-slate-100 font-sans pb-12">
      {/* Background radial gradient glow */}
      <div className="fixed inset-0 bg-[radial-gradient(ellipse_80%_80%_at_50%_-20%,rgba(14,165,233,0.15),rgba(255,255,255,0))] pointer-events-none"></div>

      <Header
        isConnected={isConnected}
        stats={stats}
        onRefresh={fetchData}
        activeDomain={activeDomain}
        onToggleDomain={handleToggleDomain}
      />

      <main className="max-w-7xl mx-auto px-4 sm:px-6 py-6 space-y-6 relative z-10">
        {/* KPI Section */}
        <KPICards stats={stats} />

        {/* Blockchain Explorer Card */}
        <BlockchainPanel latestBlock={latestBlock} />

        {/* Real-time Trend Charts */}
        <ChartsPanel records={records} activeDomain={activeDomain} />

        {/* Device Status Table */}
        <DeviceTable devices={devices} />

        {/* Transaction History Ledger */}
        <TxHistoryTable records={records} onRefresh={fetchData} />
      </main>
    </div>
  );
}
