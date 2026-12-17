# grinch_progression_common runtime API

- Module: grinch_progression_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:23Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### grinch_progression_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "absolute_import", 
    "getAvailableForClaimingSteps", 
    "grinch_progression_account_commands", 
    "grinch_progression_constants", 
    "isProgressionCompleted", 
    "typing"
  ]
}

### grinch_progression_common.getAvailableForClaimingSteps

- Kind: function
- Signature: (activeChaptersConfig, progression, tokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "activeChaptersConfig", 
      "progression", 
      "tokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/common/grinch_progression_common/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression_common.isProgressionCompleted

- Kind: function
- Signature: (activeChaptersConf, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "activeChaptersConf", 
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/common/grinch_progression_common/__init__.py", 
    "first_line": 29, 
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

- grinch_progression_common — IMPORTS → grinch_progression_common.grinch_progression_account_commands (Runtime module namespace reference)
- grinch_progression_common — IMPORTS → grinch_progression_common.grinch_progression_constants (Runtime module namespace reference)
- grinch_progression_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:23Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
