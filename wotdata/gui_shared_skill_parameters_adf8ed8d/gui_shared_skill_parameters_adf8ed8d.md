# gui.shared.skill_parameters runtime API

- Module: gui.shared.skill_parameters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:35Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.shared.skill_parameters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "SKILLS", 
    "absolute_import", 
    "formatters", 
    "skills_packers"
  ]
}

### gui.shared.skill_parameters.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.skill_parameters.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.skill_parameters.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.skill_parameters.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.skill_parameters.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.skill_parameters.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.skill_parameters.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.skill_parameters.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.skill_parameters.SKILLS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BROTHERHOOD", 
    "CAMOUFLAGE", 
    "COMMANDER_ENEMY_SHOT_PREDICTOR", 
    "COMMANDER_SIXTH_SENSE", 
    "COMMANDER_TUTOR", 
    "DRIVER_BAD_ROADS_KING", 
    "GUNNER_ARMORER", 
    "GUNNER_RANCOROUS", 
    "REPAIR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — DECLARES_METHOD → gui.shared.skill_parameters.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.skill_parameters.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.skill_parameters.SKILLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.skill_parameters — IMPORTS → gui.shared.skill_parameters.formatters (Runtime module namespace reference)
- gui.shared.skill_parameters — IMPORTS → gui.shared.skill_parameters.skills_packers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:35Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 10 relationships.
