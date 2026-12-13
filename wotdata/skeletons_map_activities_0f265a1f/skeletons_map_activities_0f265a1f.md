# skeletons.map_activities runtime API

- Module: skeletons.map_activities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:06Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### skeletons.map_activities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IMapActivities"
  ]
}

### skeletons.map_activities.IMapActivities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.map_activities.IMapActivities.generateOfflineActivities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.map_activities.IMapActivities"
}

### skeletons.map_activities.IMapActivities.setPauseVisuals

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.map_activities.IMapActivities"
}

### skeletons.map_activities.IMapActivities.start

- Kind: method
- Signature: (self, name, targetTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.map_activities.IMapActivities"
}

### skeletons.map_activities.IMapActivities.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.map_activities.IMapActivities"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.map_activities.IMapActivities — DECLARES_METHOD → skeletons.map_activities.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- skeletons.map_activities.IMapActivities — DECLARES_METHOD → skeletons.map_activities.IMapActivities.setPauseVisuals (Runtime class dictionary)
- skeletons.map_activities.IMapActivities — DECLARES_METHOD → skeletons.map_activities.IMapActivities.start (Runtime class dictionary)
- skeletons.map_activities.IMapActivities — DECLARES_METHOD → skeletons.map_activities.IMapActivities.stop (Runtime class dictionary)
- skeletons.map_activities.IMapActivities — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:06Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
