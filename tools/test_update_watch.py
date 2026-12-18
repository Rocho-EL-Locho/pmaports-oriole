#!/usr/bin/env python3
"""Tests for the version handling of update-watch.py: python3 tools/test_update_watch.py"""
import importlib.util
import os
import unittest

_spec = importlib.util.spec_from_file_location("uw", os.path.join(os.path.dirname(__file__), "update-watch.py"))
uw = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(uw)


class Versions(unittest.TestCase):
    def test_numbers_compare_as_numbers(self):
        self.assertTrue(uw.newer("7.3.10", "7.3.9"))
        self.assertTrue(uw.newer("26.3.2", "26.2.4"))
        self.assertTrue(uw.newer("7.4", "7.3"))
        self.assertFalse(uw.newer("7.3.9", "7.3.9"))

    def test_release_candidate_is_older(self):
        self.assertTrue(uw.newer("7.4", "7.4_rc7"))
        self.assertTrue(uw.newer("7.4_rc7", "7.4_rc6"))

    def test_postmarketos_prefix(self):
        self.assertEqual(uw.strip_prefix("99991.58.0"), "1.58.0")
        self.assertEqual(uw.strip_prefix("1.58.1"), "1.58.1")
        # apk compares the prefixed version: the postmarketOS fork wins over a newer Alpine version
        self.assertTrue(uw.newer("99991.58.0", "1.58.1"))

    def test_split_rel(self):
        self.assertEqual(uw.split_rel("26.3.2-r0"), ("26.3.2", 0))
        self.assertEqual(uw.split_rel("99991.58.0-r2"), ("99991.58.0", 2))


if __name__ == "__main__":
    unittest.main()
