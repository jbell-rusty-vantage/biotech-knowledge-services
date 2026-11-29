import assert from "node:assert/strict";
import test from "node:test";
import { hasRecordedOwnerApproval } from "./owner-batch-approval.mjs";

const at = "2026-11-24T00:23:33.836737+00:00";

test("accepts the documented owner and historical annotated owner format", () => {
  for (const approvedBy of ["John", "John (AskUserQuestion: 'Approve and apply', 2026-11-24)"]) {
    assert.ok(hasRecordedOwnerApproval({ approvedBy, approvedAt: at }));
  }
});

test("rejects an unapproved draft, other owners and incomplete records", () => {
  for (const approvedBy of [null, "", "  ", "<pending: John>", "agent", "Johnny"]) {
    assert.equal(hasRecordedOwnerApproval({ approvedBy, approvedAt: at }), false);
  }
  for (const approvedAt of [null, "", "<pending>", "2026-11-24", "2026-11-24T00:23:33", "2026-02-30T00:00:00Z"]) {
    assert.equal(hasRecordedOwnerApproval({ approvedBy: "John", approvedAt }), false);
  }
});
