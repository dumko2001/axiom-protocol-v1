import React, { useState } from 'react';
import { LogInWithAnonAadhaar, useAnonAadhaar } from '@anon-aadhaar/react';
import { Wallet, ShieldCheck, Bot, LayoutDashboard } from 'lucide-react';
import { motion } from 'framer-motion';

// Mock Components for Pages
const Dashboard = () => (
  <div className="p-6 space-y-6">
    <h2 className="text-2xl font-bold">Wallet Overview</h2>
    <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
      <div className="glass-panel p-6">
        <div className="text-gray-400 text-sm">Balance</div>
        <div className="text-3xl font-bold text-axiom-accent">2,409 USDC</div>
      </div>
      <div className="glass-panel p-6">
        <div className="text-gray-400 text-sm">Staked Agents</div>
        <div className="text-3xl font-bold">2 Active</div>
      </div>
      <div className="glass-panel p-6">
        <div className="text-gray-400 text-sm">Identity Status</div>
        <div className="text-3xl font-bold text-green-400">Verified</div>
      </div>
    </div>
  </div>
);

const Marketplace = () => (
  <div className="p-6 space-y-6">
    <h2 className="text-2xl font-bold">Agent Marketplace</h2>
    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
      {/* Tatkal Bot Card */}
      <div className="glass-panel p-6 hover:border-axiom-accent transition-colors cursor-pointer">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-xl font-bold">Tatkal Bot</h3>
          <span className="bg-axiom-accent text-black px-2 py-1 rounded text-xs font-bold">POPULAR</span>
        </div>
        <p className="text-gray-400 mb-4">Time-critical execution for IRCTC bookings. 99.9% success rate in &lt; 100ms windows.</p>
        <button className="w-full bg-white text-black py-2 rounded font-bold hover:bg-gray-200">Hire Agent</button>
      </div>
      {/* Cricket Bot Card */}
      <div className="glass-panel p-6 hover:border-axiom-accent transition-colors cursor-pointer">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-xl font-bold">Cricket Oracle</h3>
          <span className="bg-blue-500 text-white px-2 py-1 rounded text-xs font-bold">BETA</span>
        </div>
        <p className="text-gray-400 mb-4">Real-time odds analysis and automated betting based on match state data.</p>
        <button className="w-full bg-white text-black py-2 rounded font-bold hover:bg-gray-200">Hire Agent</button>
      </div>
    </div>
  </div>
);

const VerifyPage = () => (
  <div className="p-6 space-y-6">
    <h2 className="text-2xl font-bold">Provenance Verification</h2>
    <div className="glass-panel p-12 border-dashed border-2 border-gray-600 flex flex-col items-center justify-center text-center">
      <ShieldCheck className="w-16 h-16 text-gray-500 mb-4" />
      <h3 className="text-xl font-semibold mb-2">Drag & Drop Video</h3>
      <p className="text-gray-400">Verify content integrity and source identity.</p>
    </div>
  </div>
);

function App() {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [anonAadhaar] = useAnonAadhaar();

  return (
    <div className="min-h-screen bg-axiom-dark text-white flex">
      {/* Sidebar */}
      <div className="w-64 border-r border-axiom-border p-6 flex flex-col">
        <div className="text-2xl font-bold mb-10 tracking-tighter">AXIOM<span className="text-axiom-accent">.L3</span></div>

        <nav className="space-y-2 flex-1">
          <NavItem icon={<LayoutDashboard />} label="Dashboard" active={activeTab === 'dashboard'} onClick={() => setActiveTab('dashboard')} />
          <NavItem icon={<Bot />} label="Marketplace" active={activeTab === 'marketplace'} onClick={() => setActiveTab('marketplace')} />
          <NavItem icon={<ShieldCheck />} label="Verify" active={activeTab === 'verify'} onClick={() => setActiveTab('verify')} />
        </nav>

        <div className="mt-auto pt-6 border-t border-axiom-border">
          <div className="text-xs text-gray-500 mb-2 uppercase font-bold tracking-wider">Identity</div>
          <LogInWithAnonAadhaar nullifierSeed={1234} />
          <div className="mt-2 text-xs text-gray-400">
            Status: {anonAadhaar?.status || "Not Connected"}
          </div>
        </div>
      </div>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto">
        <header className="h-16 border-b border-axiom-border flex items-center justify-between px-6">
          <h1 className="text-lg font-medium capitalize">{activeTab}</h1>
          <div className="flex items-center gap-2">
            <div className="w-2 h-2 rounded-full bg-axiom-accent animate-pulse"></div>
            <span className="text-sm text-gray-400">Amoy Testnet</span>
          </div>
        </header>

        <motion.div
          key={activeTab}
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.2 }}
        >
          {activeTab === 'dashboard' && <Dashboard />}
          {activeTab === 'marketplace' && <Marketplace />}
          {activeTab === 'verify' && <VerifyPage />}
        </motion.div>
      </main>
    </div>
  );
}

const NavItem = ({ icon, label, active, onClick }) => (
  <button
    onClick={onClick}
    className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg transition-all ${active ? 'bg-axiom-secondary text-white border border-axiom-border' : 'text-gray-400 hover:text-white hover:bg-white/5'}`}
  >
    {icon}
    <span className="font-medium">{label}</span>
  </button>
);

export default App;
