# -*- coding: utf-8 -*-
from __future__ import print_function
import unittest

from signature_probe_worker import (
    parse_typeerror_signature, python_signature_details)


def sample_function(alpha, beta=2, *args, **kwargs):
    return alpha


class SignatureProbeTests(unittest.TestCase):
    def test_python_signature_metadata(self):
        result = python_signature_details(sample_function)
        self.assertEqual(result['argument_names'][:2], ['alpha', 'beta'])
        self.assertEqual(result['arg_count'], 2)
        self.assertTrue(result['varargs'])
        self.assertTrue(result['varkw'])

    def test_boost_python_overload_error(self):
        result = parse_typeerror_signature(
            'BigWorld.example', 'TypeError',
            'Python argument types in\\n    example(str)\\ndid not match C++ signature:\\n    example(int value)')
        self.assertEqual(result['classification'], 'BOOST_PYTHON_OVERLOAD_MISMATCH')
        self.assertTrue(result['signature_candidates'])

    def test_unclassified_typeerror_is_not_a_signature(self):
        result = parse_typeerror_signature(
            'module.function', 'TypeError', 'unsupported operand type')
        self.assertEqual(result['classification'], 'UNCLASSIFIED_TYPEERROR')
        self.assertEqual(result['evidence_confidence'], 'LOW')

    def test_argument_count_hint(self):
        result = parse_typeerror_signature(
            'module.function', 'TypeError', 'expected 2 arguments, got 0')
        self.assertEqual(result['required_argument_count'], 2)


if __name__ == '__main__':
    unittest.main()
