# items.badges_common runtime API

- Module: items.badges_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:49Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### items.badges_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Any", 
    "BadgesCommon", 
    "BadgesInfo", 
    "ExtraInfo", 
    "List", 
    "TYPE_CHECKING", 
    "Tuple", 
    "absolute_import", 
    "struct"
  ]
}

### items.badges_common.BadgesCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BADGES_EXTRA_INFO", 
    "_BADGE_IDS", 
    "_BADGE_IDS_LEN_FORMAT", 
    "_getBadgeIDsFormat", 
    "_packLen", 
    "_unpackLen", 
    "getExtraInfo", 
    "packPlayerBadges", 
    "selectedBadgesEmpty", 
    "unpackPlayerBadges"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.badges_common.BadgesCommon._getBadgeIDsFormat

- Kind: method
- Signature: (badgesLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.badges_common.BadgesCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "badgesLen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/badges_common.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.badges_common.BadgesCommon._packLen

- Kind: method
- Signature: (lenValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.badges_common.BadgesCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "lenValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/badges_common.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.badges_common.BadgesCommon._unpackLen

- Kind: method
- Signature: (packedData, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.badges_common.BadgesCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "packedData", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/badges_common.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.badges_common.BadgesCommon.getExtraInfo

- Kind: method
- Signature: (account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.badges_common.BadgesCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/badges_common.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.badges_common.BadgesCommon.packPlayerBadges

- Kind: method
- Signature: (badgesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.badges_common.BadgesCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "badgesInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/badges_common.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.badges_common.BadgesCommon.selectedBadgesEmpty

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.badges_common.BadgesCommon", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/badges_common.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.badges_common.BadgesCommon.unpackPlayerBadges

- Kind: method
- Signature: (packedData, initialOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.badges_common.BadgesCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "packedData", 
      "initialOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/badges_common.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.badges_common.BadgesInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Tuple", 
    "__builtin__.tuple"
  ]
}

### items.badges_common.ExtraInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.List", 
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### items.badges_common.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### items.badges_common.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.badges_common.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.badges_common.BadgesCommon — DECLARES_METHOD → items.badges_common.BadgesCommon._getBadgeIDsFormat (Runtime class dictionary)
- items.badges_common.BadgesCommon — DECLARES_METHOD → items.badges_common.BadgesCommon._packLen (Runtime class dictionary)
- items.badges_common.BadgesCommon — DECLARES_METHOD → items.badges_common.BadgesCommon._unpackLen (Runtime class dictionary)
- items.badges_common.BadgesCommon — DECLARES_METHOD → items.badges_common.BadgesCommon.getExtraInfo (Runtime class dictionary)
- items.badges_common.BadgesCommon — DECLARES_METHOD → items.badges_common.BadgesCommon.packPlayerBadges (Runtime class dictionary)
- items.badges_common.BadgesCommon — DECLARES_METHOD → items.badges_common.BadgesCommon.selectedBadgesEmpty (Runtime class dictionary)
- items.badges_common.BadgesCommon — DECLARES_METHOD → items.badges_common.BadgesCommon.unpackPlayerBadges (Runtime class dictionary)
- items.badges_common.BadgesCommon — INHERITS → __builtin__.object (Runtime class __bases__)
- items.badges_common.BadgesInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.badges_common.BadgesInfo — INHERITS → typing.Tuple (Runtime class __bases__)
- items.badges_common.ExtraInfo — INHERITS → __builtin__.list (Runtime class __bases__)
- items.badges_common.ExtraInfo — INHERITS → typing.List (Runtime class __bases__)
- items.badges_common.ExtraInfo — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.badges_common.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.badges_common.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.badges_common.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.badges_common — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:49Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 17 relationships.
