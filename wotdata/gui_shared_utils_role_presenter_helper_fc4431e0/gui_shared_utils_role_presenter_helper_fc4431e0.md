# gui.shared.utils.role_presenter_helper runtime API

- Module: gui.shared.utils.role_presenter_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:51Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.shared.utils.role_presenter_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "R", 
    "absolute_import", 
    "backport", 
    "getRolePossessiveCaseUserName", 
    "getRoleUserName", 
    "getRoleWithFeminineUserName"
  ]
}

### gui.shared.utils.role_presenter_helper.getRolePossessiveCaseUserName

- Kind: function
- Signature: (role, isFemale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "role", 
      "isFemale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/role_presenter_helper.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.role_presenter_helper.getRoleUserName

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/role_presenter_helper.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.role_presenter_helper.getRoleWithFeminineUserName

- Kind: function
- Signature: (role, isFemale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "role", 
      "isFemale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/role_presenter_helper.py", 
    "first_line": 12, 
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

- gui.shared.utils.role_presenter_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:51Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
