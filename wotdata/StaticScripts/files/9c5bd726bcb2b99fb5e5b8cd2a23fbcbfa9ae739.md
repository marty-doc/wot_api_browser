# Static script analysis

- Source: scripts/common/Lib/json/tests/test_encode_basestring_ascii.py
- Source type: loose
- Package: 
- SHA-1: cb02927c91fb07760c0ae26baa0f96d1437e5586
- Status: **SOURCE_PARSED**
- Module: test_encode_basestring_ascii

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- CASES — assignment (line 4)
- TestEncodeBasestringAscii — class (line 21)
  - Bases: object
- TestEncodeBasestringAscii.test_encode_basestring_ascii — method (line 23)
  - Arguments: self
- TestEncodeBasestringAscii.test_encode_basestring_ascii.fname — assignment (line 24)
- TestEncodeBasestringAscii.test_encode_basestring_ascii.result — assignment (line 26)
- TestEncodeBasestringAscii.test_ordered_dict — method (line 29)
  - Arguments: self
- TestEncodeBasestringAscii.test_ordered_dict.items — assignment (line 30)
- TestEncodeBasestringAscii.test_ordered_dict.s — assignment (line 35)
- TestPyEncodeBasestringAscii — class (line 39)
  - Bases: TestEncodeBasestringAscii; PyTest
- TestCEncodeBasestringAscii — class (line 43)
  - Bases: TestEncodeBasestringAscii; CTest

## Imports and inheritance

- test_encode_basestring_ascii -> collections (IMPORTS, line 2)
- test_encode_basestring_ascii -> json.tests (IMPORTS, line 3)
- test_encode_basestring_ascii.TestEncodeBasestringAscii -> object (INHERITS, line 21)
- test_encode_basestring_ascii.TestPyEncodeBasestringAscii -> TestEncodeBasestringAscii (INHERITS, line 39)
- test_encode_basestring_ascii.TestPyEncodeBasestringAscii -> PyTest (INHERITS, line 39)
- test_encode_basestring_ascii.TestCEncodeBasestringAscii -> TestEncodeBasestringAscii (INHERITS, line 43)
- test_encode_basestring_ascii.TestCEncodeBasestringAscii -> CTest (INHERITS, line 43)

## Function and method calls

- TestEncodeBasestringAscii.test_encode_basestring_ascii -> self.json.encoder.encode_basestring_ascii (line 26)
- TestEncodeBasestringAscii.test_encode_basestring_ascii -> self.assertEqual (line 27)
- TestEncodeBasestringAscii.test_encode_basestring_ascii -> format (line 27)
- TestEncodeBasestringAscii.test_ordered_dict -> self.dumps (line 35)
- TestEncodeBasestringAscii.test_ordered_dict -> OrderedDict (line 35)
- TestEncodeBasestringAscii.test_ordered_dict -> self.assertEqual (line 36)

## Attribute access

- self.json.encoder.encode_basestring_ascii.__name__ [LOAD] (line 24)
- self.json.encoder.encode_basestring_ascii [LOAD] (line 24)
- self.json.encoder [LOAD] (line 24)
- self.json [LOAD] (line 24)
- self.json.encoder.encode_basestring_ascii [LOAD] (line 26)
- self.json.encoder [LOAD] (line 26)
- self.json [LOAD] (line 26)
- self.assertEqual [LOAD] (line 27)
- format [LOAD] (line 27)
- self.dumps [LOAD] (line 35)
- self.assertEqual [LOAD] (line 36)

## Control flow and exception handling

- FOR in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 25)

## Name references

- self in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 24)
- CASES in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 25)
- self in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 26)
- input_string in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 26)
- self in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 27)
- result in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 27)
- expect in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 27)
- result in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 27)
- expect in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 27)
- fname in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 27)
- input_string in TestEncodeBasestringAscii.test_encode_basestring_ascii (line 27)
- self in TestEncodeBasestringAscii.test_ordered_dict (line 35)
- OrderedDict in TestEncodeBasestringAscii.test_ordered_dict (line 35)
- items in TestEncodeBasestringAscii.test_ordered_dict (line 35)
- self in TestEncodeBasestringAscii.test_ordered_dict (line 36)
- s in TestEncodeBasestringAscii.test_ordered_dict (line 36)
