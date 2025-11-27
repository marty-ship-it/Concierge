import { Location, IssueCreate, IssueResponse } from "@/types";

// Determine API base URL
// - For client-side: use relative /api path
// - For server-side on Vercel: use VERCEL_URL (auto-provided by Vercel)
// - For local dev: use localhost
function getApiBase(): string {
  // Client-side: always use relative path
  if (typeof window !== "undefined") {
    return process.env.NEXT_PUBLIC_API_URL || "/api";
  }

  // Server-side: need full URL
  if (process.env.NEXT_PUBLIC_API_URL) {
    return process.env.NEXT_PUBLIC_API_URL;
  }

  // Vercel provides VERCEL_URL automatically
  if (process.env.VERCEL_URL) {
    return `https://${process.env.VERCEL_URL}/api`;
  }

  // Fallback for local dev
  return "http://localhost:8000";
}

const API_BASE = getApiBase();

export async function getLocation(qrCode: string): Promise<Location | null> {
  try {
    const res = await fetch(`${API_BASE}/v1/locations/${qrCode}`, {
      cache: "no-store",
    });

    if (!res.ok) {
      if (res.status === 404) return null;
      throw new Error("Failed to fetch location");
    }

    return res.json();
  } catch (error) {
    console.error("Error fetching location:", error);
    return null;
  }
}

export async function createIssue(issue: IssueCreate): Promise<IssueResponse> {
  const res = await fetch(`${API_BASE}/v1/issues`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(issue),
  });

  if (!res.ok) {
    const error = await res.json();
    throw new Error(error.detail?.message || "Failed to create issue");
  }

  return res.json();
}

export async function checkDuplicate(
  locationId: string,
  issueType: string
): Promise<{ exists: boolean; issue: any }> {
  const params = new URLSearchParams({
    location_id: locationId,
    issue_type: issueType,
  });

  const res = await fetch(`${API_BASE}/v1/issues/check-duplicate?${params}`);

  if (!res.ok) {
    throw new Error("Failed to check duplicate");
  }

  return res.json();
}
