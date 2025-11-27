"use client";

import { useState } from "react";
import Link from "next/link";
import { Location, QuickOption, IssueResponse } from "@/types";
import { createIssue } from "@/lib/api";
import { getSessionId, formatTimeAgo } from "@/lib/session";

interface Props {
  location: Location;
}

type Step = "select" | "other-input" | "confirming" | "done";

export function ReportInterface({ location }: Props) {
  const [step, setStep] = useState<Step>("select");
  const [otherText, setOtherText] = useState("");
  const [result, setResult] = useState<IssueResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleOptionSelect = async (option: QuickOption) => {
    if (option.id === "something_else") {
      setStep("other-input");
      return;
    }

    await submitIssue(option.id, null);
  };

  const handleOtherSubmit = async () => {
    if (!otherText.trim()) return;
    await submitIssue("other", otherText.trim());
  };

  const submitIssue = async (issueType: string, description: string | null) => {
    setStep("confirming");
    setError(null);

    try {
      const response = await createIssue({
        location_id: location.id,
        issue_type: issueType,
        description,
        session_id: getSessionId(),
      });

      setResult(response);
      setStep("done");
    } catch (err) {
      console.error("Failed to submit issue:", err);
      setError("Something went wrong. Please try again.");
      setStep("select");
    }
  };

  const reset = () => {
    setStep("select");
    setOtherText("");
    setResult(null);
    setError(null);
  };

  return (
    <div className="max-w-md mx-auto">
      {/* Header */}
      <div className="text-center mb-6">
        <h1 className="text-xl font-semibold text-gray-900">
          {location.venue.name}
        </h1>
        <p className="text-gray-600 flex items-center justify-center gap-1">
          <span>📍</span>
          <span>
            {location.name}
            {location.sub_location && ` - ${location.sub_location}`}
          </span>
        </p>
      </div>

      {/* Error message */}
      {error && (
        <div className="mb-4 p-3 bg-red-50 border border-red-200 rounded-lg text-red-700 text-sm">
          {error}
        </div>
      )}

      {/* Step: Select Option */}
      {step === "select" && (
        <div>
          <p className="text-center text-gray-700 mb-4 text-lg">
            What&apos;s wrong?
          </p>
          <div className="grid grid-cols-2 gap-3">
            {location.quick_options.map((option) => (
              <button
                key={option.id}
                onClick={() => handleOptionSelect(option)}
                className="p-4 bg-white rounded-xl border-2 border-gray-200
                         hover:border-blue-500 hover:bg-blue-50 transition-all
                         active:scale-95 text-left shadow-sm"
              >
                <span className="text-2xl block mb-1">{option.icon}</span>
                <span className="text-sm font-medium text-gray-800">
                  {option.label}
                </span>
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Step: Other Input */}
      {step === "other-input" && (
        <div>
          <button
            onClick={() => setStep("select")}
            className="mb-4 text-gray-500 hover:text-gray-700 text-sm flex items-center gap-1"
          >
            ← Back
          </button>
          <p className="text-gray-700 mb-3">Briefly describe the issue:</p>
          <textarea
            value={otherText}
            onChange={(e) => setOtherText(e.target.value)}
            className="w-full p-3 border-2 border-gray-200 rounded-xl mb-3
                     focus:border-blue-500 focus:outline-none resize-none"
            rows={3}
            placeholder="e.g., Door lock is stuck"
            maxLength={500}
            autoFocus
          />
          <button
            onClick={handleOtherSubmit}
            disabled={!otherText.trim()}
            className="w-full py-3 bg-blue-600 text-white rounded-xl font-medium
                     hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed
                     transition-colors active:scale-98"
          >
            Submit
          </button>
        </div>
      )}

      {/* Step: Confirming */}
      {step === "confirming" && (
        <div className="text-center py-12">
          <div
            className="w-10 h-10 border-4 border-blue-600 border-t-transparent
                      rounded-full animate-spin mx-auto mb-4"
          />
          <p className="text-gray-600">Submitting...</p>
        </div>
      )}

      {/* Step: Done */}
      {step === "done" && result && (
        <div className="text-center py-8">
          {result.was_duplicate ? (
            <>
              <div className="text-5xl mb-4">👍</div>
              <h2 className="text-xl font-semibold mb-2 text-gray-900">
                We&apos;re on it!
              </h2>
              <p className="text-gray-600 mb-6">
                This issue was reported{" "}
                {result.existing_issue
                  ? formatTimeAgo(result.existing_issue.first_reported_at)
                  : "recently"}{" "}
                and staff are aware.
              </p>
            </>
          ) : (
            <>
              <div className="text-5xl mb-4">✅</div>
              <h2 className="text-xl font-semibold mb-2 text-gray-900">
                Got it!
              </h2>
              <p className="text-gray-600 mb-6">
                Staff have been notified. Thanks for letting us know!
              </p>
            </>
          )}
          <button
            onClick={reset}
            className="text-blue-600 hover:text-blue-800 font-medium
                     hover:underline transition-colors"
          >
            Report another issue
          </button>
        </div>
      )}

      {/* Footer */}
      <div className="mt-8 pt-4 border-t border-gray-100 text-center">
        <Link
          href="/"
          className="text-xs text-gray-400 hover:text-gray-600 transition-colors"
        >
          ← Back to Demo Home
        </Link>
      </div>
    </div>
  );
}
