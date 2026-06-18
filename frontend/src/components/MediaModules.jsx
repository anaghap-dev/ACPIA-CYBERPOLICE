import { FileImage, Mic2, Video } from "lucide-react";

export function MediaModules({ evidence, analysis }) {
  const media = evidence.filter((item) => item.metadata?.media_type || ["image", "audio", "video"].includes(item.content_type));
  const mediaFindings = (analysis?.findings || []).filter((finding) =>
    ["Image OCR Placeholder Agent", "Audio/Video Transcript Placeholder Agent", "Synthetic Media Detection Module"].includes(finding.agent)
  );
  const cards = [
    ["Image OCR", FileImage, media.filter((item) => item.metadata?.media_type === "image" || item.content_type === "image").length, "Queued image text extraction architecture"],
    ["Audio transcript", Mic2, media.filter((item) => item.metadata?.media_type === "audio" || item.content_type === "audio").length, "Queued speech-to-text and diarization architecture"],
    ["Video transcript", Video, media.filter((item) => item.metadata?.media_type === "video" || item.content_type === "video").length, "Queued video transcript and scene-note architecture"],
  ];

  return (
    <div className="cyber-panel p-5">
      <h2 className="text-base font-semibold text-white">Media Analysis Modules</h2>
      <div className="mt-4 grid gap-3 md:grid-cols-3">
        {cards.map(([label, Icon, count, detail]) => (
          <div key={label} className="rounded-md border border-line bg-[#0a121a] p-4 hover:border-signal/30">
            <div className="flex items-center justify-between gap-3">
              <span className="text-sm font-semibold text-white">{label}</span>
              <Icon className="h-4 w-4 text-signal" />
            </div>
            <div className="mt-2 text-2xl font-semibold text-white">{count}</div>
            <p className="mt-1 text-xs text-slate-500">{detail}</p>
          </div>
        ))}
      </div>
      <div className="mt-4 grid gap-2">
        {mediaFindings.slice(0, 6).map((finding, index) => (
          <div key={`${finding.agent}-${index}`} className="rounded-md border border-line bg-white/[0.02] px-3 py-2">
            <div className="text-sm font-semibold text-white">{finding.title}</div>
            <div className="text-xs text-slate-500">{finding.agent}</div>
            <p className="mt-1 text-sm text-slate-400">{finding.detail}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
