"""Offline regression coverage for the ClinicalTrials.gov page contract."""
import json
import unittest
from unittest.mock import patch

import trial_sources


class RegistryPaginationTest(unittest.TestCase):
    def test_continuations_preserve_records_and_token_without_repeating_total(self):
        study = {"protocolSection": {"identificationModule": {
            "nctId": "NCT06505967", "briefTitle": "Example study"}}}
        for count_field in ({}, {"totalCount": None}, {"totalCount": 130}):
            with self.subTest(count_field=count_field):
                page = {"studies": [study], "nextPageToken": "outgoing", **count_field}
                receipt = {"url": "test", "sha256": "test-hash"}
                with patch.object(trial_sources, "fetch", return_value=(json.dumps(page).encode(), receipt)) as fetch:
                    result = trial_sources.trials_find("example", 1, "incoming", field="intervention")
                self.assertEqual(fetch.call_args.args[1]["pageToken"], "incoming")
                self.assertEqual(fetch.call_args.args[1]["query.intr"], "example")
                self.assertEqual(result["count"], count_field.get("totalCount"))
                self.assertEqual(result["records"], [{"nct": "NCT06505967", "title": "Example study"}])
                self.assertEqual(result["nextToken"], "outgoing")
                self.assertEqual(result["source"], receipt)

    def test_zero_count_terminal_page(self):
        with patch.object(trial_sources, "fetch", return_value=(b'{"studies":[],"totalCount":0}', {})):
            result = trial_sources.trials_find("example")
        self.assertEqual(result["count"], 0)
        self.assertIsNone(result["nextToken"])


if __name__ == "__main__":
    unittest.main()
