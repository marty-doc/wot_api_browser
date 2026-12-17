# gui.veh_post_progression.vo_builders.cmp_page_vos runtime API

- Module: gui.veh_post_progression.vo_builders.cmp_page_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:44Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.vo_builders.cmp_page_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "R", 
    "_getButtonsVO", 
    "backport", 
    "getBaseButtonsVO", 
    "getBaseDataVO", 
    "getBaseTitleVO", 
    "getDataVO", 
    "getTitleVO", 
    "text_styles", 
    "typing"
  ]
}

### gui.veh_post_progression.vo_builders.cmp_page_vos._getButtonsVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/vo_builders/cmp_page_vos.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.vo_builders.cmp_page_vos.getBaseButtonsVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/vo_builders/base_page_vos.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.vo_builders.cmp_page_vos.getBaseDataVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/vo_builders/base_page_vos.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.vo_builders.cmp_page_vos.getBaseTitleVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/vo_builders/base_page_vos.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.vo_builders.cmp_page_vos.getDataVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/vo_builders/cmp_page_vos.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.vo_builders.cmp_page_vos.getTitleVO

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/vo_builders/cmp_page_vos.py", 
    "first_line": 26, 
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

- gui.veh_post_progression.vo_builders.cmp_page_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.cmp_page_vos — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.cmp_page_vos — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:44Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.
