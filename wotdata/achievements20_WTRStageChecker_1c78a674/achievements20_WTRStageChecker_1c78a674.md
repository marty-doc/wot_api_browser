# achievements20.WTRStageChecker runtime API

- Module: achievements20.WTRStageChecker
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:40Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### achievements20.WTRStageChecker

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "WTRStageChecker", 
    "absolute_import", 
    "bisect_right"
  ]
}

### achievements20.WTRStageChecker.WTRStageChecker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_flatStages", 
    "_stagesRatingsCache", 
    "getStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### achievements20.WTRStageChecker.WTRStageChecker.getStage

- Kind: method
- Signature: (self, wtr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "achievements20.WTRStageChecker.WTRStageChecker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wtr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/achievements20/WTRStageChecker.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### achievements20.WTRStageChecker.bisect_right

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

bisect(a, x[, lo[, hi]]) -> index
bisect_right(a, x[, lo[, hi]]) -> index

Return the index where to insert item x in list a, assuming a is sorted.

The return value i is such that all e in a[:i] have e <= x, and all e in
a[i:] have e > x.  So if x already appears in the list, i points just
beyond the rightmost x already there

Optional args lo (default 0) and hi (default len(a)) bound the
slice of a to be searched.


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "bisect(a, x[, lo[, hi]]) -> index\nbisect_right(a, x[, lo[, hi]]) -> index\n\nReturn the index where to insert item x in list a, assuming a is sorted.\n\nThe return value i is such that all e in a[:i] have e <= x, and all e in\na[i:] have e > x.  So if x already appears in the list, i points just\nbeyond the rightmost x already there\n\nOptional args lo (default 0) and hi (default len(a)) bound the\nslice of a to be searched.\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- achievements20.WTRStageChecker.WTRStageChecker — DECLARES_METHOD → achievements20.WTRStageChecker.WTRStageChecker.getStage (Runtime class dictionary)
- achievements20.WTRStageChecker.WTRStageChecker — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:40Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
