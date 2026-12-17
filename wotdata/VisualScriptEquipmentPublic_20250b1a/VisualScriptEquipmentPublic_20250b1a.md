# VisualScriptEquipmentPublic runtime API

- Module: VisualScriptEquipmentPublic
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:17Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### VisualScriptEquipmentPublic

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STAGES", 
    "VisualScriptEquipment", 
    "VisualScriptEquipmentPublic", 
    "absolute_import", 
    "getVisualScriptEquipmentPublicState"
  ]
}

### VisualScriptEquipmentPublic.STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### VisualScriptEquipmentPublic.STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VisualScriptEquipment__sessionProvider", 
    "_VisualScriptEquipment__update", 
    "_onAvatarReady", 
    "canActivate", 
    "onDestroy", 
    "set_equipmentState", 
    "set_errorState", 
    "update"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### VisualScriptEquipmentPublic.VisualScriptEquipment._VisualScriptEquipment__update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipment._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipment.canActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipment.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipment.set_equipmentState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipment.set_errorState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipment.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipment.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipmentPublic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onAvatarReady", 
    "set_equipmentStatePublic"
  ], 
  "bases": [
    "VisualScriptEquipment.VisualScriptEquipment"
  ]
}

### VisualScriptEquipmentPublic.VisualScriptEquipmentPublic._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipmentPublic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VisualScriptEquipmentPublic.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.VisualScriptEquipmentPublic.set_equipmentStatePublic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VisualScriptEquipmentPublic.VisualScriptEquipmentPublic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/VisualScriptEquipmentPublic.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VisualScriptEquipmentPublic.getVisualScriptEquipmentPublicState

- Kind: function
- Signature: (fixedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fixedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 82, 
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

- VisualScriptEquipmentPublic.STAGES — DECLARES_METHOD → VisualScriptEquipmentPublic.STAGES.toString (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipmentPublic — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipmentPublic._onAvatarReady (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipmentPublic — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipmentPublic.set_equipmentStatePublic (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipmentPublic — INHERITS → VisualScriptEquipment.VisualScriptEquipment (Runtime class __bases__)
- VisualScriptEquipmentPublic.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipment._VisualScriptEquipment__update (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipment._onAvatarReady (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipment.canActivate (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipment.onDestroy (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipment.set_equipmentState (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipment.set_errorState (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment — DECLARES_METHOD → VisualScriptEquipmentPublic.VisualScriptEquipment.update (Runtime class dictionary)
- VisualScriptEquipmentPublic.VisualScriptEquipment — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:17Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 12 relationships.
