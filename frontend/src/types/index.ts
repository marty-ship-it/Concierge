export interface QuickOption {
  id: string;
  label: string;
  icon: string;
}

export interface VenueInfo {
  id: string;
  name: string;
  type: string;
}

export interface Location {
  id: string;
  venue: VenueInfo;
  name: string;
  sub_location: string | null;
  location_type: string;
  quick_options: QuickOption[];
}

export interface ExistingIssue {
  id: string;
  first_reported_at: string;
  report_count: number;
}

export interface IssueResponse {
  id: string;
  status: string;
  was_duplicate: boolean;
  existing_issue: ExistingIssue | null;
  message: string;
}

export interface IssueCreate {
  location_id: string;
  issue_type: string;
  description: string | null;
  session_id: string;
}
