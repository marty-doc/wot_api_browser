# arena_component_system.protection_zone_component runtime API

- Module: arena_component_system.protection_zone_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:08Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### arena_component_system.protection_zone_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 8, 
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
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

### arena_component_system.protection_zone_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

### arena_component_system.protection_zone_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

### arena_component_system.protection_zone_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

### arena_component_system.protection_zone_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ClientArenaComponent"
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.getOwningTeamForZone

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.getProtectionZoneById

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.isPlayerInProtectedZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.isProtectionZoneActive

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.playerInProtectedZone

- Kind: method
- Signature: (self, zoneID, hasPlayerEntered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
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
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
}

### arena_component_system.protection_zone_component.ProtectionZoneComponent.setProtectionZoneActive

- Kind: method
- Signature: (self, zoneID, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.protection_zone_component.ProtectionZoneComponent"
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

- 2026-12-12T22:37:29Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
