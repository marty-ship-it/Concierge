import { notFound } from "next/navigation";
import { ReportInterface } from "@/components/ReportInterface";
import { getLocation } from "@/lib/api";

interface PageProps {
  params: Promise<{ qrCode: string }>;
}

export default async function ReportPage({ params }: PageProps) {
  const { qrCode } = await params;
  const location = await getLocation(qrCode);

  if (!location) {
    notFound();
  }

  return (
    <main className="min-h-screen bg-gray-50 p-4 pt-8">
      <ReportInterface location={location} />
    </main>
  );
}
