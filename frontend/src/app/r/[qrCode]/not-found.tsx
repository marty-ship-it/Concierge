export default function NotFound() {
  return (
    <main className="min-h-screen bg-gray-50 p-4 pt-8">
      <div className="max-w-md mx-auto text-center">
        <div className="text-5xl mb-4">🔍</div>
        <h1 className="text-xl font-semibold text-gray-900 mb-2">
          QR Code Not Found
        </h1>
        <p className="text-gray-600 mb-6">
          This QR code doesn&apos;t seem to be registered. Please check that
          you scanned the correct code.
        </p>
        <p className="text-sm text-gray-400">
          If you believe this is an error, please contact venue staff.
        </p>
      </div>
    </main>
  );
}
