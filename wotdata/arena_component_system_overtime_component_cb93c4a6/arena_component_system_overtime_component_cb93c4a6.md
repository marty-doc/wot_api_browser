# arena_component_system.overtime_component runtime API

- Module: arena_component_system.overtime_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:25Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### arena_component_system.overtime_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARENA_SYNC_OBJECTS", 
    "BigWorld", 
    "CallbackDelayer", 
    "ClientArenaComponent", 
    "Event", 
    "OvertimeComponent", 
    "absolute_import"
  ]
}

### arena_component_system.overtime_component.ARENA_SYNC_OBJECTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BR_DEATH_ZONE", 
    "FRONT_LINE", 
    "OVERTIME", 
    "PLAYER_GROUP", 
    "PLAYER_RANK", 
    "RESPAWN", 
    "SECTOR", 
    "SMOKE"
  ], 
  "bases": []
}

### arena_component_system.overtime_component.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### arena_component_system.overtime_component.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.overtime_component.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.overtime_component.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### arena_component_system.overtime_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "syncDataObjectType", 
      "key", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.ClientArenaComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_OvertimeComponent__endOvertime", 
    "_OvertimeComponent__onDataChanged", 
    "_OvertimeComponent__onDurationUpdated", 
    "_OvertimeComponent__onEndTimeUpdated", 
    "_OvertimeComponent__startOvertime", 
    "activate", 
    "deactivate", 
    "destroy", 
    "duration", 
    "endTime", 
    "isActive"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__endOvertime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onDurationUpdated

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onEndTimeUpdated

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__startOvertime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/overtime_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.overtime_component.OvertimeComponent.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

### arena_component_system.overtime_component.OvertimeComponent.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

### arena_component_system.overtime_component.OvertimeComponent.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.overtime_component.OvertimeComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.overtime_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.overtime_component.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.overtime_component.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.overtime_component.CallbackDelayer.delayCallback (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.overtime_component.CallbackDelayer.destroy (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.overtime_component.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer — DECLARES_METHOD → arena_component_system.overtime_component.CallbackDelayer.stopCallback (Runtime class dictionary)
- arena_component_system.overtime_component.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- arena_component_system.overtime_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.overtime_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.overtime_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.overtime_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.overtime_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.overtime_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.overtime_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_METHOD → arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__endOvertime (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_METHOD → arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onDataChanged (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_METHOD → arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onDurationUpdated (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_METHOD → arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__onEndTimeUpdated (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_METHOD → arena_component_system.overtime_component.OvertimeComponent._OvertimeComponent__startOvertime (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_METHOD → arena_component_system.overtime_component.OvertimeComponent.activate (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_METHOD → arena_component_system.overtime_component.OvertimeComponent.deactivate (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_METHOD → arena_component_system.overtime_component.OvertimeComponent.destroy (Runtime class dictionary)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_PROPERTY → arena_component_system.overtime_component.OvertimeComponent.duration (Runtime property descriptor)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_PROPERTY → arena_component_system.overtime_component.OvertimeComponent.endTime (Runtime property descriptor)
- arena_component_system.overtime_component.OvertimeComponent — DECLARES_PROPERTY → arena_component_system.overtime_component.OvertimeComponent.isActive (Runtime property descriptor)
- arena_component_system.overtime_component.OvertimeComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.overtime_component.OvertimeComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_component_system.overtime_component — IMPORTS → BigWorld (Runtime module namespace reference)
- arena_component_system.overtime_component — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:25Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
