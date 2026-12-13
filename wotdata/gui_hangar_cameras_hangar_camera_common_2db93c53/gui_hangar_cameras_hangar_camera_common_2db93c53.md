# gui.hangar_cameras.hangar_camera_common runtime API

- Module: gui.hangar_cameras.hangar_camera_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:25Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.hangar_camera_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CameraDistanceModes", 
    "CameraMovementStates", 
    "CameraRelatedEvents", 
    "Enum", 
    "HasCtxEvent"
  ]
}

### gui.hangar_cameras.hangar_camera_common.CameraDistanceModes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CUSTOM", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.hangar_cameras.hangar_camera_common.CameraMovementStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FROM_OBJECT", 
    "MOVING_TO_OBJECT", 
    "ON_OBJECT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_common.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.hangar_cameras.hangar_camera_common.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_common.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_common.Enum"
}

### gui.hangar_cameras.hangar_camera_common.HasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_cameras.hangar_camera_common.CameraDistanceModes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_common.CameraMovementStates — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_common.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_common.Enum — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_common.Enum._convert (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_common.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_common.HasCtxEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:07Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
