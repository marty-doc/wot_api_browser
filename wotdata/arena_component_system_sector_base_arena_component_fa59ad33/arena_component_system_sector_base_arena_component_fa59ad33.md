# arena_component_system.sector_base_arena_component runtime API

- Module: arena_component_system.sector_base_arena_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:29Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### arena_component_system.sector_base_arena_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ClientArenaComponent", 
    "Event", 
    "ID_TO_BASENAME", 
    "LOG_ERROR", 
    "SectorBaseArenaComponent", 
    "_MISSION_SECTOR_ID_MAPPING", 
    "absolute_import"
  ]
}

### arena_component_system.sector_base_arena_component.ClientArenaComponent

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

### arena_component_system.sector_base_arena_component.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

### arena_component_system.sector_base_arena_component.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

### arena_component_system.sector_base_arena_component.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

### arena_component_system.sector_base_arena_component.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

### arena_component_system.sector_base_arena_component.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.ClientArenaComponent"
}

### arena_component_system.sector_base_arena_component.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState", 
    "addSectorBase", 
    "destroy", 
    "getBaseBySectorId", 
    "getCapturedBaseIDs", 
    "getCapturedSectorBaseIdsByLane", 
    "getDistanceToSectorBase", 
    "getNonCapturedSectorBaseIdsByLane", 
    "getNumCapturedBasesByLane", 
    "getNumNonCapturedActiveBasesByLane", 
    "getNumNonCapturedBasesByLane", 
    "getSectorBaseById", 
    "getSectorBasePlayerAction", 
    "getSectorForSectorBase", 
    "removeSectorBase", 
    "sectorBaseActiveStateChanged", 
    "sectorBaseCaptured", 
    "sectorBasePlayerAction", 
    "sectorBasePointsUpdated", 
    "sectorBases", 
    "stepSectorBasePlayerAction"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent._SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState

- Kind: method
- Signature: (self, lane, isCaptured)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.addSectorBase

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getBaseBySectorId

- Kind: method
- Signature: (self, sectorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getCapturedBaseIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getCapturedSectorBaseIdsByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getDistanceToSectorBase

- Kind: method
- Signature: (self, sectorBaseId, playerPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNonCapturedSectorBaseIdsByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumCapturedBasesByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumNonCapturedActiveBasesByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumNonCapturedBasesByLane

- Kind: method
- Signature: (self, lane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorBaseById

- Kind: method
- Signature: (self, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorBasePlayerAction

- Kind: method
- Signature: (self, sectorBaseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorForSectorBase

- Kind: method
- Signature: (self, sectorBaseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.removeSectorBase

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBaseActiveStateChanged

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBaseCaptured

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBasePlayerAction

- Kind: method
- Signature: (self, sectorBaseId, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBasePointsUpdated

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

### arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.stepSectorBasePlayerAction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_component_system.sector_base_arena_component.SectorBaseArenaComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- arena_component_system.sector_base_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent._SectorBaseArenaComponent__getSectorBaseIdsByLaneAndCapturedState (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.addSectorBase (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.destroy (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getBaseBySectorId (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getCapturedBaseIDs (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getCapturedSectorBaseIdsByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getDistanceToSectorBase (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNonCapturedSectorBaseIdsByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumCapturedBasesByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumNonCapturedActiveBasesByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getNumNonCapturedBasesByLane (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorBaseById (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorBasePlayerAction (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.getSectorForSectorBase (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.removeSectorBase (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBaseActiveStateChanged (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBaseCaptured (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBasePlayerAction (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_METHOD → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBasePointsUpdated (Runtime class dictionary)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_PROPERTY → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.sectorBases (Runtime property descriptor)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — DECLARES_PROPERTY → arena_component_system.sector_base_arena_component.SectorBaseArenaComponent.stepSectorBasePlayerAction (Runtime property descriptor)
- arena_component_system.sector_base_arena_component.SectorBaseArenaComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_component_system.sector_base_arena_component — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:29Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 29 relationships.
