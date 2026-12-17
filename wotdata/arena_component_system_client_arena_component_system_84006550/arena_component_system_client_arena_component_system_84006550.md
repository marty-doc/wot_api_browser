# arena_component_system.client_arena_component_system runtime API

- Module: arena_component_system.client_arena_component_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:23Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### arena_component_system.client_arena_component_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_SYNC_OBJECT_NAMES", 
    "ARENA_UPDATE", 
    "ArenaSyncObject", 
    "ClientArenaComponent", 
    "ClientArenaComponentSystem", 
    "Component", 
    "ComponentController", 
    "Event", 
    "LOG_ERROR", 
    "absolute_import", 
    "pickle", 
    "viewitems", 
    "weakref"
  ]
}

### arena_component_system.client_arena_component_system.ARENA_UPDATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AVATAR_READY", 
    "BASE_CAPTURED", 
    "BASE_POINTS", 
    "COMBAT_EQUIPMENT_USED", 
    "FLAG_STATE_CHANGED", 
    "FLAG_TEAMS", 
    "FOG_OF_WAR", 
    "INTERACTIVE_STATS", 
    "OWN_VEHICLE_INSIDE_RP", 
    "OWN_VEHICLE_LOCKED_FOR_RP", 
    "PERIOD", 
    "RADAR_INFO_RECEIVED", 
    "RESOURCE_POINT_STATE_CHANGED", 
    "SETTINGS", 
    "STATISTICS", 
    "SYNC_OBJECTS", 
    "SYNC_OBJECTS_DIFF", 
    "TEAM_KILLER", 
    "VEHICLE_ADDED", 
    "VEHICLE_DESCR", 
    "VEHICLE_KILLED", 
    "VEHICLE_LIST", 
    "VEHICLE_RECOVERED", 
    "VEHICLE_STATISTICS", 
    "VEHICLE_UPDATED", 
    "VIEW_POINTS"
  ], 
  "bases": []
}

### arena_component_system.client_arena_component_system.ArenaSyncObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_TYPE_DELIMITER", 
    "_ArenaSyncObject__processChangeList", 
    "_ArenaSyncObject__processDiffPath", 
    "addCallback", 
    "getData", 
    "removeCallback", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.client_arena_component_system.ArenaSyncObject._ArenaSyncObject__processChangeList

- Kind: method
- Signature: (self, changeList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ArenaSyncObject._ArenaSyncObject__processDiffPath

- Kind: method
- Signature: (self, diffpath, changeList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diffpath", 
      "changeList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ArenaSyncObject.addCallback

- Kind: method
- Signature: (self, syncEntryID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncEntryID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ArenaSyncObject.getData

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ArenaSyncObject.removeCallback

- Kind: method
- Signature: (self, syncEntryID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "syncEntryID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ArenaSyncObject.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ArenaSyncObject", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/arena_sync_object.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ClientArenaComponent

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

### arena_component_system.client_arena_component_system.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent", 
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

### arena_component_system.client_arena_component_system.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent", 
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

### arena_component_system.client_arena_component_system.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent", 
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

### arena_component_system.client_arena_component_system.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent", 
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

### arena_component_system.client_arena_component_system.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponent", 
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

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ClientArenaComponentSystem__onFullSyncObjectReceived", 
    "_ClientArenaComponentSystem__onSyncObjectUpdateReceived", 
    "addSyncDataObjectCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataObjectCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem._ClientArenaComponentSystem__onFullSyncObjectReceived

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived

- Kind: method
- Signature: (self, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.addSyncDataObjectCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem", 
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
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/client_arena_component_system.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem", 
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
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.removeSyncDataObjectCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem", 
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
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ClientArenaComponentSystem.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ClientArenaComponentSystem", 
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
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.Component

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.client_arena_component_system.Component.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.Component.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.Component.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.Component", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ComponentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### arena_component_system.client_arena_component_system.ComponentController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ComponentController.addComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ComponentController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ComponentController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ComponentController.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ComponentController.removeComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ComponentController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.ComponentController.touchDescriptor

- Kind: method
- Signature: (self, descriptorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.client_arena_component_system.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptorName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.client_arena_component_system.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### arena_component_system.client_arena_component_system.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.client_arena_component_system.ArenaSyncObject — DECLARES_METHOD → arena_component_system.client_arena_component_system.ArenaSyncObject._ArenaSyncObject__processChangeList (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject — DECLARES_METHOD → arena_component_system.client_arena_component_system.ArenaSyncObject._ArenaSyncObject__processDiffPath (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject — DECLARES_METHOD → arena_component_system.client_arena_component_system.ArenaSyncObject.addCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject — DECLARES_METHOD → arena_component_system.client_arena_component_system.ArenaSyncObject.getData (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject — DECLARES_METHOD → arena_component_system.client_arena_component_system.ArenaSyncObject.removeCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject — DECLARES_METHOD → arena_component_system.client_arena_component_system.ArenaSyncObject.synchronize (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ArenaSyncObject — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponentSystem._ClientArenaComponentSystem__onFullSyncObjectReceived (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponentSystem.addSyncDataObjectCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponentSystem.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponentSystem.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponentSystem.removeSyncDataObjectCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponentSystem.update (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponentSystem — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- arena_component_system.client_arena_component_system.ClientArenaComponent — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent — DECLARES_METHOD → arena_component_system.client_arena_component_system.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.client_arena_component_system.ComponentController — DECLARES_METHOD → arena_component_system.client_arena_component_system.ComponentController.activate (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController — DECLARES_METHOD → arena_component_system.client_arena_component_system.ComponentController.addComponent (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController — DECLARES_METHOD → arena_component_system.client_arena_component_system.ComponentController.deactivate (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController — DECLARES_METHOD → arena_component_system.client_arena_component_system.ComponentController.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController — DECLARES_METHOD → arena_component_system.client_arena_component_system.ComponentController.registerComponent (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController — DECLARES_METHOD → arena_component_system.client_arena_component_system.ComponentController.removeComponent (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController — DECLARES_METHOD → arena_component_system.client_arena_component_system.ComponentController.reset (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController — DECLARES_METHOD → arena_component_system.client_arena_component_system.ComponentController.touchDescriptor (Runtime class dictionary)
- arena_component_system.client_arena_component_system.ComponentController — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.client_arena_component_system.Component — DECLARES_METHOD → arena_component_system.client_arena_component_system.Component.activate (Runtime class dictionary)
- arena_component_system.client_arena_component_system.Component — DECLARES_METHOD → arena_component_system.client_arena_component_system.Component.deactivate (Runtime class dictionary)
- arena_component_system.client_arena_component_system.Component — DECLARES_METHOD → arena_component_system.client_arena_component_system.Component.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_system.Component — INHERITS → __builtin__.object (Runtime class __bases__)
- arena_component_system.client_arena_component_system — IMPORTS → Event (Runtime module namespace reference)
- arena_component_system.client_arena_component_system — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- arena_component_system.client_arena_component_system — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:23Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 37 relationships.
