# gui.shared.tutorial_helper runtime API

- Module: gui.shared.tutorial_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:06Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.shared.tutorial_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LOG_ERROR", 
    "absolute_import", 
    "getTutorialGlobalStorage"
  ]
}

### gui.shared.tutorial_helper.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tutorial_helper.getTutorialGlobalStorage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tutorial_helper.py", 
    "first_line": 6, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:06Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
