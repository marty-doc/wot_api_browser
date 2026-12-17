# arena_component_system.step_repair_point_component runtime API

- Module: arena_component_system.step_repair_point_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:26Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### arena_component_system.step_repair_point_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ClientArenaComponent", 
    "Event", 
    "StepRepairPointComponent", 
    "absolute_import"
  ]
}

### arena_component_system.step_repair_point_component.ClientArenaComponent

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

### arena_component_system.step_repair_point_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent", 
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

### arena_component_system.step_repair_point_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent", 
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

### arena_component_system.step_repair_point_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent", 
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

### arena_component_system.step_repair_point_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent", 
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

### arena_component_system.step_repair_point_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.ClientArenaComponent", 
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

### arena_component_system.step_repair_point_component.StepRepairPointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addStepRepairPoint", 
    "destroy", 
    "getClosestRepairPoint", 
    "getRepairPointPlayerAction", 
    "removeStepRepairPoint", 
    "repairPointPlayerActions", 
    "stepRepairPointActiveStateChanged", 
    "stepRepairPointPlayerAction", 
    "stepRepairPoints"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.addStepRepairPoint

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepRepairPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.getClosestRepairPoint

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.getRepairPointPlayerAction

- Kind: method
- Signature: (self, repairPointIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "repairPointIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.removeStepRepairPoint

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepRepairPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.repairPointPlayerActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPointActiveStateChanged

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepRepairPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPointPlayerAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime, pointsHealed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime", 
      "pointsHealed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/step_repair_point_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.step_repair_point_component.StepRepairPointComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.step_repair_point_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.step_repair_point_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.StepRepairPointComponent.addStepRepairPoint (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.StepRepairPointComponent.destroy (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.StepRepairPointComponent.getClosestRepairPoint (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.StepRepairPointComponent.getRepairPointPlayerAction (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.StepRepairPointComponent.removeStepRepairPoint (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPointActiveStateChanged (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_METHOD → arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPointPlayerAction (Runtime class dictionary)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_PROPERTY → arena_component_system.step_repair_point_component.StepRepairPointComponent.repairPointPlayerActions (Runtime property descriptor)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — DECLARES_PROPERTY → arena_component_system.step_repair_point_component.StepRepairPointComponent.stepRepairPoints (Runtime property descriptor)
- arena_component_system.step_repair_point_component.StepRepairPointComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.step_repair_point_component — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:26Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
