export function getSessionId(): string {
  if (typeof window === "undefined") {
    return `sess_${crypto.randomUUID()}`;
  }

  let sessionId = sessionStorage.getItem("concierge_session");
  if (!sessionId) {
    sessionId = `sess_${crypto.randomUUID()}`;
    sessionStorage.setItem("concierge_session", sessionId);
  }
  return sessionId;
}

export function formatTimeAgo(dateString: string): string {
  const date = new Date(dateString);
  const now = new Date();
  const diffMins = Math.floor((now.getTime() - date.getTime()) / 60000);

  if (diffMins < 1) return "just now";
  if (diffMins < 60) return `${diffMins} min${diffMins !== 1 ? "s" : ""} ago`;
  if (diffMins < 1440) {
    const hours = Math.floor(diffMins / 60);
    return `${hours} hour${hours !== 1 ? "s" : ""} ago`;
  }
  const days = Math.floor(diffMins / 1440);
  return `${days} day${days !== 1 ? "s" : ""} ago`;
}
