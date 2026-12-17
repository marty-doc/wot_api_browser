# TeamInfoLivesComponent runtime API

- Module: TeamInfoLivesComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:36Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### TeamInfoLivesComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BigWorld", 
    "DynamicScriptComponent", 
    "Event", 
    "TeamInfoLivesComponent", 
    "absolute_import", 
    "isPlayerAvatar"
  ]
}

### TeamInfoLivesComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### TeamInfoLivesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoLivesComponent.DynamicScriptComponent"
}

### TeamInfoLivesComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoLivesComponent.DynamicScriptComponent"
}

### TeamInfoLivesComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoLivesComponent.DynamicScriptComponent"
}

### TeamInfoLivesComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "TeamInfoLivesComponent.DynamicScriptComponent"
}

### TeamInfoLivesComponent.TeamInfoLivesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onAvatarReady", 
    "getInstance", 
    "getLives", 
    "getLockedLives", 
    "getUsedLives", 
    "getVehicleLives", 
    "onDestroy", 
    "set_teamLives"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### TeamInfoLivesComponent.TeamInfoLivesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.TeamInfoLivesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoLivesComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.TeamInfoLivesComponent.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.TeamInfoLivesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoLivesComponent.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.TeamInfoLivesComponent.getLives

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.TeamInfoLivesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoLivesComponent.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.TeamInfoLivesComponent.getLockedLives

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.TeamInfoLivesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoLivesComponent.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.TeamInfoLivesComponent.getUsedLives

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.TeamInfoLivesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoLivesComponent.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.TeamInfoLivesComponent.getVehicleLives

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.TeamInfoLivesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoLivesComponent.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.TeamInfoLivesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.TeamInfoLivesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoLivesComponent.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.TeamInfoLivesComponent.set_teamLives

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "TeamInfoLivesComponent.TeamInfoLivesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/TeamInfoLivesComponent.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### TeamInfoLivesComponent.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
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

- TeamInfoLivesComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoLivesComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- TeamInfoLivesComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoLivesComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoLivesComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoLivesComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- TeamInfoLivesComponent.DynamicScriptComponent — DECLARES_METHOD → TeamInfoLivesComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- TeamInfoLivesComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoLivesComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- TeamInfoLivesComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoLivesComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- TeamInfoLivesComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoLivesComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- TeamInfoLivesComponent.DynamicScriptComponent — DECLARES_PROPERTY → TeamInfoLivesComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- TeamInfoLivesComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoLivesComponent.TeamInfoLivesComponent — DECLARES_METHOD → TeamInfoLivesComponent.TeamInfoLivesComponent._onAvatarReady (Runtime class dictionary)
- TeamInfoLivesComponent.TeamInfoLivesComponent — DECLARES_METHOD → TeamInfoLivesComponent.TeamInfoLivesComponent.getInstance (Runtime class dictionary)
- TeamInfoLivesComponent.TeamInfoLivesComponent — DECLARES_METHOD → TeamInfoLivesComponent.TeamInfoLivesComponent.getLives (Runtime class dictionary)
- TeamInfoLivesComponent.TeamInfoLivesComponent — DECLARES_METHOD → TeamInfoLivesComponent.TeamInfoLivesComponent.getLockedLives (Runtime class dictionary)
- TeamInfoLivesComponent.TeamInfoLivesComponent — DECLARES_METHOD → TeamInfoLivesComponent.TeamInfoLivesComponent.getUsedLives (Runtime class dictionary)
- TeamInfoLivesComponent.TeamInfoLivesComponent — DECLARES_METHOD → TeamInfoLivesComponent.TeamInfoLivesComponent.getVehicleLives (Runtime class dictionary)
- TeamInfoLivesComponent.TeamInfoLivesComponent — DECLARES_METHOD → TeamInfoLivesComponent.TeamInfoLivesComponent.onDestroy (Runtime class dictionary)
- TeamInfoLivesComponent.TeamInfoLivesComponent — DECLARES_METHOD → TeamInfoLivesComponent.TeamInfoLivesComponent.set_teamLives (Runtime class dictionary)
- TeamInfoLivesComponent.TeamInfoLivesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- TeamInfoLivesComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- TeamInfoLivesComponent — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:36Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
