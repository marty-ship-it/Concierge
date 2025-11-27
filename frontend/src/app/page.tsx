import Link from "next/link";

export default function Home() {
  // Demo QR codes from seed data
  const demoLocations = [
    { code: "HTN-MB-F1-C3", name: "Men's Bathroom - Cubicle 3" },
    { code: "HTN-GYM-T4", name: "Gym - Treadmill #4" },
    { code: "HTN-LOBBY", name: "Lobby" },
    { code: "HTN-RM-101", name: "Room 101" },
  ];

  return (
    <main className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          Concierge
        </h1>
        <p className="text-gray-600 mb-8">
          Virtual Concierge & Maintenance Reporter MVP
        </p>

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6 mb-8">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">
            Demo QR Codes
          </h2>
          <p className="text-sm text-gray-600 mb-4">
            In production, guests scan QR codes placed around the venue.
            For testing, click any link below to simulate a scan:
          </p>
          <div className="space-y-2">
            {demoLocations.map((loc) => (
              <Link
                key={loc.code}
                href={`/r/${loc.code}`}
                className="block p-3 bg-gray-50 rounded-lg hover:bg-blue-50
                         hover:border-blue-200 border border-gray-200
                         transition-colors"
              >
                <span className="font-mono text-sm text-blue-600">
                  /r/{loc.code}
                </span>
                <span className="text-gray-500 text-sm ml-2">
                  → {loc.name}
                </span>
              </Link>
            ))}
          </div>
        </div>

        <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">
            Quick Start
          </h2>
          <ol className="list-decimal list-inside space-y-2 text-gray-600">
            <li>Start the backend: <code className="bg-gray-100 px-2 py-0.5 rounded">cd backend && uvicorn app.main:app --reload</code></li>
            <li>Start the frontend: <code className="bg-gray-100 px-2 py-0.5 rounded">cd frontend && npm run dev</code></li>
            <li>Click a demo link above to test the reporting flow</li>
          </ol>
        </div>
      </div>
    </main>
  );
}
