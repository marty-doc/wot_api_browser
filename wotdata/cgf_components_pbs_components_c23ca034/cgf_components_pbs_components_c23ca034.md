# cgf_components.pbs_components runtime API

- Module: cgf_components.pbs_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:44Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### cgf_components.pbs_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CGF", 
    "GenericComponents", 
    "PostBattleBoardComponent", 
    "PostBattleSystem", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components.pbs_components.PostBattleBoardComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "serialName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.pbs_components.PostBattleSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PostBattleActivated", 
    "PostBattleIterate", 
    "Reactions", 
    "applyArenaImage", 
    "onAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.pbs_components.PostBattleSystem.applyArenaImage

- Kind: method
- Signature: (self, mapImageName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pbs_components.PostBattleSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapImageName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pbs_components.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pbs_components.PostBattleSystem.onAdded

- Kind: method
- Signature: (self, dynamicComp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pbs_components.PostBattleSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dynamicComp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pbs_components.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pbs_components.PostBattleSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.pbs_components.PostBattleSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/pbs_components.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.pbs_components.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- cgf_components.pbs_components.PostBattleBoardComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.pbs_components.PostBattleSystem — DECLARES_METHOD → cgf_components.pbs_components.PostBattleSystem.applyArenaImage (Runtime class dictionary)
- cgf_components.pbs_components.PostBattleSystem — DECLARES_METHOD → cgf_components.pbs_components.PostBattleSystem.onAdded (Runtime class dictionary)
- cgf_components.pbs_components.PostBattleSystem — DECLARES_METHOD → cgf_components.pbs_components.PostBattleSystem.update (Runtime class dictionary)
- cgf_components.pbs_components.PostBattleSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.pbs_components — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.pbs_components — IMPORTS → GenericComponents (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:44Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
