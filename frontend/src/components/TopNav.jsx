import { NavLink } from "react-router-dom";
import { Activity, Clock3, FileSearch, FileText, GitFork, LayoutDashboard, Scale, Search, Shield, UploadCloud } from "lucide-react";

const navItems = [
  ["Dashboard", "/", LayoutDashboard],
  ["Evidence", "/evidence-upload", UploadCloud],
  ["Search", "/search", Search],
  ["Timeline", "/timeline", Clock3],
  ["Graph", "/relationship-graph", GitFork],
  ["Risk", "/risk-assessment", Activity],
  ["Review", "/review-queue", Scale],
  ["Audit", "/audit-log", FileSearch],
  ["Reports", "/reports", FileText],
];

export function TopNav() {
  return (
    <header className="fixed inset-x-0 top-0 z-50 border-b border-line bg-[#081119]/95 shadow-2xl backdrop-blur-xl">
      <div className="mx-auto flex max-w-[1480px] items-center gap-5 px-4 py-3 lg:px-7">
        <div className="flex shrink-0 items-center gap-3">
          <div className="relative flex h-10 w-10 items-center justify-center rounded-lg border border-signal/30 bg-signal/10 text-signal shadow-glow">
            <Shield className="h-5 w-5" />
            <span className="absolute -right-1 -top-1 h-2.5 w-2.5 rounded-full border-2 border-[#081119] bg-emerald-400" />
          </div>
          <div>
            <h1 className="text-base font-bold leading-5 text-white">ACPIA</h1>
            <p className="text-[10px] font-semibold uppercase tracking-widest text-signal">Command Center</p>
          </div>
        </div>
        <nav className="flex min-w-0 flex-1 items-center gap-1 overflow-x-auto py-1">
          {navItems.map(([label, to, Icon]) => (
            <NavLink key={to} to={to} end={to === "/"} className={({ isActive }) => [
              "inline-flex h-9 items-center gap-2 whitespace-nowrap rounded-md border px-3 text-xs font-semibold",
              isActive ? "border-signal/40 bg-signal/10 text-signal shadow-glow" : "border-transparent text-slate-400 hover:border-line hover:bg-white/5 hover:text-white",
            ].join(" ")}>
              <Icon className="h-3.5 w-3.5" /> {label}
            </NavLink>
          ))}
        </nav>
        <div className="hidden shrink-0 items-center gap-2 rounded-md border border-emerald-500/20 bg-emerald-500/5 px-3 py-2 text-[11px] font-semibold text-emerald-300 xl:flex">
          <span className="signal-dot" /> SYSTEM ONLINE
        </div>
      </div>
    </header>
  );
}
