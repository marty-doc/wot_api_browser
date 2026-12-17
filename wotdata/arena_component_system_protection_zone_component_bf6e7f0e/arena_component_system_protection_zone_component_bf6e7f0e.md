# arena_component_system.protection_zone_component runtime API

- Module: arena_component_system.protection_zone_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:25Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### arena_component_system.protection_zone_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ClientArenaComponent", 
    "Event", 
    "ProtectionZoneComponent", 
    "absolute_import"
  ]
}

### arena_component_system.protection_zone_component.ClientArenaComponent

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

### arena_component_system.protection_zone_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent", 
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

### arena_component_system.protection_zone_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent", 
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

### arena_component_system.protection_zone_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent", 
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

### arena_component_system.protection_zone_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent", 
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

### arena_component_system.protection_zone_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent", 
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

### arena_component_system.protection_zone_component.ProtectionZoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addProtectionZone", 
    "getOwningTeamForZone", 
    "getProtectionZoneById", 
    "isPlayerInProtectedZone", 
    "isProtectionZoneActive", 
    "playerInProtectedZone", 
    "protectionZones", 
    "removeProtectionZone", 
    "setProtectionZoneActive"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.addProtectionZone

- Kind: method
- Signature: (self, protZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "protZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.getOwningTeamForZone

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.getProtectionZoneById

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.isPlayerInProtectedZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.isProtectionZoneActive

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.playerInProtectedZone

- Kind: method
- Signature: (self, zoneID, hasPlayerEntered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneID", 
      "hasPlayerEntered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.protectionZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.removeProtectionZone

- Kind: method
- Signature: (self, protZone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "protZone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.setProtectionZoneActive

- Kind: method
- Signature: (self, zoneID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "zoneID", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/arena_component_system/protection_zone_component.py", 
    "first_line": 37, 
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

- arena_component_system.protection_zone_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.protection_zone_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ProtectionZoneComponent.addProtectionZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ProtectionZoneComponent.getOwningTeamForZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ProtectionZoneComponent.getProtectionZoneById (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ProtectionZoneComponent.isPlayerInProtectedZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ProtectionZoneComponent.isProtectionZoneActive (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ProtectionZoneComponent.playerInProtectedZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ProtectionZoneComponent.removeProtectionZone (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_METHOD → arena_component_system.protection_zone_component.ProtectionZoneComponent.setProtectionZoneActive (Runtime class dictionary)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — DECLARES_PROPERTY → arena_component_system.protection_zone_component.ProtectionZoneComponent.protectionZones (Runtime property descriptor)
- arena_component_system.protection_zone_component.ProtectionZoneComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.protection_zone_component — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:25Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
