// Validate the recorded owner and time before opening intent files or issuer credentials.
// The operator still has to obtain John's decision on the exact batch bytes.
export function hasRecordedOwnerApproval(approval) {
  if (typeof approval?.approvedBy !== "string" || !/^John(?: \([^()\r\n]+\))?$/u.test(approval.approvedBy)) return false;
  const at = approval.approvedAt;
  if (typeof at !== "string" || !/^\d{4}-\d{2}-\d{2}T(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$/u.test(at)) return false;
  if (!Number.isFinite(Date.parse(at))) return false;
  const day = at.slice(0, 10);
  return new Date(day + "T00:00:00Z").toISOString().slice(0, 10) === day;
}
