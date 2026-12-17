# grinch.visual_script_client.ability_context runtime API

- Module: grinch.visual_script_client.ability_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:51Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### grinch.visual_script_client.ability_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASPECT", 
    "AbilityContextClient", 
    "SLOT_TYPE", 
    "StackableAbilityContextClient", 
    "absolute_import", 
    "vse_get_property"
  ]
}

### grinch.visual_script_client.ability_context.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.visual_script_client.ability_context.AbilityContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "active", 
    "canActive", 
    "cleanup", 
    "cooldown", 
    "deploying", 
    "exhausted", 
    "getEquipmentName", 
    "interrupted", 
    "notrunning", 
    "onSetErrorState", 
    "preparing", 
    "ready", 
    "setCanActivate", 
    "setErrorKey", 
    "startupCooldown", 
    "unavailable"
  ], 
  "bases": [
    "visual_script_client.contexts.vehicle_context.VehicleContextClient"
  ]
}

### grinch.visual_script_client.ability_context.AbilityContextClient.active

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.canActive

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.cleanup

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.cooldown

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.deploying

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.exhausted

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.getEquipmentName

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.interrupted

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.notrunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/contexts/ability_context.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.onSetErrorState

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.preparing

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.ready

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.setCanActivate

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.setErrorKey

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.startupCooldown

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.AbilityContextClient.unavailable

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.AbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.visual_script_client.ability_context.StackableAbilityContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAbilityStacks", 
    "updateStacks"
  ], 
  "bases": [
    "visual_script_client.contexts.ability_context.AbilityContextClient"
  ]
}

### grinch.visual_script_client.ability_context.StackableAbilityContextClient.getAbilityStacks

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.StackableAbilityContextClient", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.visual_script_client.ability_context.StackableAbilityContextClient.updateStacks

- Kind: method
- Signature: (self, stacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.visual_script_client.ability_context.StackableAbilityContextClient", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stacks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/visual_script_client/ability_context.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.visual_script_client.ability_context.vse_get_property

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/context.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.visual_script_client.ability_context.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.active (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.canActive (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.cleanup (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.cooldown (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.deploying (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.exhausted (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.getEquipmentName (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.interrupted (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.notrunning (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.onSetErrorState (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.preparing (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.ready (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.setCanActivate (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.setErrorKey (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.startupCooldown (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.AbilityContextClient.unavailable (Runtime class dictionary)
- grinch.visual_script_client.ability_context.AbilityContextClient — INHERITS → visual_script_client.contexts.vehicle_context.VehicleContextClient (Runtime class __bases__)
- grinch.visual_script_client.ability_context.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.visual_script_client.ability_context.StackableAbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.StackableAbilityContextClient.getAbilityStacks (Runtime class dictionary)
- grinch.visual_script_client.ability_context.StackableAbilityContextClient — DECLARES_METHOD → grinch.visual_script_client.ability_context.StackableAbilityContextClient.updateStacks (Runtime class dictionary)
- grinch.visual_script_client.ability_context.StackableAbilityContextClient — INHERITS → visual_script_client.contexts.ability_context.AbilityContextClient (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:51Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 22 relationships.
