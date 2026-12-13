# Static script analysis

- Source: scripts/common/site-packages/future-1.0.0/future/backports/email/encoders.py
- Source type: loose
- Package: 
- SHA-1: 523139a13dbf5e343f40256a0dd0471f2346db99
- Status: **SOURCE_PARSED**
- Module: encoders

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 6)
- _qencode — function (line 17)
  - Arguments: s
- _qencode.enc — assignment (line 18)
- encode_base64 — function (line 22)
  - Arguments: msg
- encode_base64.orig — assignment (line 23)
- encode_base64.encdata — assignment (line 24)
- encode_quopri — function (line 29)
  - Arguments: msg
- encode_quopri.orig — assignment (line 30)
- encode_quopri.encdata — assignment (line 31)
- encode_7or8bit — function (line 36)
  - Arguments: msg
- encode_7or8bit.orig — assignment (line 37)
- encode_7or8bit.charset — assignment (line 48)
- encode_7or8bit.output_cset — assignment (line 49)
- encode_noop — function (line 62)
  - Arguments: msg
- encode_noop.orig — assignment (line 63)

## Imports and inheritance

- encoders -> __future__ (IMPORTS, line 2)
- encoders -> __future__ (IMPORTS, line 3)
- encoders -> __future__ (IMPORTS, line 4)
- encoders -> future.builtins (IMPORTS, line 5)
- encoders -> base64 (IMPORTS, line 11)
- encoders -> base64 (IMPORTS, line 13)
- encoders -> quopri (IMPORTS, line 15)

## Function and method calls

- _qencode -> _encodestring (line 18)
- _qencode -> enc.replace (line 19)
- encode_base64 -> msg.get_payload (line 23)
- encode_base64 -> str (line 24)
- encode_base64 -> _bencode (line 24)
- encode_base64 -> msg.set_payload (line 25)
- encode_quopri -> msg.get_payload (line 30)
- encode_quopri -> _qencode (line 31)
- encode_quopri -> msg.set_payload (line 32)
- encode_7or8bit -> msg.get_payload (line 37)
- encode_7or8bit -> isinstance (line 43)
- encode_7or8bit -> orig.encode (line 44)
- encode_7or8bit -> orig.decode (line 46)
- encode_7or8bit -> msg.get_charset (line 48)
- encode_7or8bit -> output_cset.lower().startswith (line 50)
- encode_7or8bit -> output_cset.lower (line 50)
- encode_7or8bit -> isinstance (line 57)
- encode_7or8bit -> msg.set_payload (line 58)
- encode_7or8bit -> orig.decode (line 58)
- encode_noop -> msg.get_payload (line 63)
- encode_noop -> isinstance (line 64)
- encode_noop -> msg.set_payload (line 65)
- encode_noop -> orig.decode (line 65)

## Attribute access

- enc.replace [LOAD] (line 19)
- msg.get_payload [LOAD] (line 23)
- msg.set_payload [LOAD] (line 25)
- msg.get_payload [LOAD] (line 30)
- msg.set_payload [LOAD] (line 32)
- msg.get_payload [LOAD] (line 37)
- orig.encode [LOAD] (line 44)
- orig.decode [LOAD] (line 46)
- msg.get_charset [LOAD] (line 48)
- charset.output_charset [LOAD] (line 49)
- output_cset.lower().startswith [LOAD] (line 50)
- output_cset.lower [LOAD] (line 50)
- msg.set_payload [LOAD] (line 58)
- orig.decode [LOAD] (line 58)
- msg.get_payload [LOAD] (line 63)
- msg.set_payload [LOAD] (line 65)
- orig.decode [LOAD] (line 65)

## Control flow and exception handling

- TRY_EXCEPT in encoders (line 10)
- EXCEPT in encoders (line 12)
- RETURN in _qencode (line 19)
- IF in encode_7or8bit (line 38)
- RETURN in encode_7or8bit (line 40)
- TRY_EXCEPT in encode_7or8bit (line 42)
- IF in encode_7or8bit (line 43)
- EXCEPT in encode_7or8bit (line 47)
- IF in encode_7or8bit (line 50)
- IF in encode_7or8bit (line 57)
- RETURN in encode_7or8bit (line 59)
- IF in encode_noop (line 64)

## Name references

- ImportError in encoders (line 12)
- _encodestring in _qencode (line 18)
- s in _qencode (line 18)
- True in _qencode (line 18)
- enc in _qencode (line 19)
- msg in encode_base64 (line 23)
- str in encode_base64 (line 24)
- _bencode in encode_base64 (line 24)
- orig in encode_base64 (line 24)
- msg in encode_base64 (line 25)
- encdata in encode_base64 (line 25)
- msg in encode_base64 (line 26)
- msg in encode_quopri (line 30)
- _qencode in encode_quopri (line 31)
- orig in encode_quopri (line 31)
- msg in encode_quopri (line 32)
- encdata in encode_quopri (line 32)
- msg in encode_quopri (line 33)
- msg in encode_7or8bit (line 37)
- orig in encode_7or8bit (line 38)
- None in encode_7or8bit (line 38)
- msg in encode_7or8bit (line 39)
- isinstance in encode_7or8bit (line 43)
- orig in encode_7or8bit (line 43)
- str in encode_7or8bit (line 43)
- orig in encode_7or8bit (line 44)
- orig in encode_7or8bit (line 46)
- UnicodeError in encode_7or8bit (line 47)
- msg in encode_7or8bit (line 48)
- charset in encode_7or8bit (line 49)
- charset in encode_7or8bit (line 49)
- output_cset in encode_7or8bit (line 50)
- output_cset in encode_7or8bit (line 50)
- msg in encode_7or8bit (line 51)
- msg in encode_7or8bit (line 53)
- msg in encode_7or8bit (line 55)
- isinstance in encode_7or8bit (line 57)
- orig in encode_7or8bit (line 57)
- str in encode_7or8bit (line 57)
- msg in encode_7or8bit (line 58)
- orig in encode_7or8bit (line 58)
- msg in encode_noop (line 63)
- isinstance in encode_noop (line 64)
- orig in encode_noop (line 64)
- str in encode_noop (line 64)
- msg in encode_noop (line 65)
- orig in encode_noop (line 65)
