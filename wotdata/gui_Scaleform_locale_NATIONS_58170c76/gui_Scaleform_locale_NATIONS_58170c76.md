# gui.Scaleform.locale.NATIONS runtime API

- Module: gui.Scaleform.locale.NATIONS
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:13Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.locale.NATIONS

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LOG_WARNING", 
    "NATIONS"
  ]
}

### gui.Scaleform.locale.NATIONS.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.locale.NATIONS.NATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ALL_ENUM", 
    "ALL_GENETIVECASE_ENUM", 
    "CHINA", 
    "CHINA_GENETIVECASE", 
    "CZECH", 
    "CZECH_GENETIVECASE", 
    "FRANCE", 
    "FRANCE_GENETIVECASE", 
    "GERMANY", 
    "GERMANY_GENETIVECASE", 
    "ITALY", 
    "ITALY_GENETIVECASE", 
    "JAPAN", 
    "JAPAN_GENETIVECASE", 
    "POLAND", 
    "POLAND_GENETIVECASE", 
    "SWEDEN", 
    "SWEDEN_GENETIVECASE", 
    "UK", 
    "UK_GENETIVECASE", 
    "USA", 
    "USA_GENETIVECASE", 
    "USSR", 
    "USSR_GENETIVECASE", 
    "all", 
    "genetiveCase"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.locale.NATIONS.NATIONS.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.locale.NATIONS.NATIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/NATIONS.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.locale.NATIONS.NATIONS.genetiveCase

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.locale.NATIONS.NATIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/NATIONS.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.locale.NATIONS.NATIONS — DECLARES_METHOD → gui.Scaleform.locale.NATIONS.NATIONS.all (Runtime class dictionary)
- gui.Scaleform.locale.NATIONS.NATIONS — DECLARES_METHOD → gui.Scaleform.locale.NATIONS.NATIONS.genetiveCase (Runtime class dictionary)
- gui.Scaleform.locale.NATIONS.NATIONS — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:13Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 3 relationships.
