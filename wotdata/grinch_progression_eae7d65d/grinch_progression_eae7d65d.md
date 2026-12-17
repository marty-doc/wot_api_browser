# grinch_progression runtime API

- Module: grinch_progression
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:02Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### grinch_progression

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "absolute_import", 
    "account_helpers", 
    "gui", 
    "initProgression", 
    "skeletons", 
    "visual_script_client"
  ]
}

### grinch_progression.initProgression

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
    "filename": "grinch_progression/scripts/client/grinch_progression/__init__.py", 
    "first_line": 4, 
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

- grinch_progression — IMPORTS → grinch_progression.account_helpers (Runtime module namespace reference)
- grinch_progression — IMPORTS → grinch_progression.gui (Runtime module namespace reference)
- grinch_progression — IMPORTS → grinch_progression.skeletons (Runtime module namespace reference)
- grinch_progression — IMPORTS → grinch_progression.visual_script_client (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:02Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 4 relationships.
