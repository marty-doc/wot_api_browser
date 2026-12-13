# last_stand.last_stand_module runtime API

- Module: last_stand.last_stand_module
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:42Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### last_stand.last_stand_module

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "LSShowEventComponent", 
    "LSShowEventSystem", 
    "LastStandModeModule", 
    "absolute_import", 
    "registerModule"
  ]
}

### last_stand.last_stand_module.LSShowEventComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "lsCtrl", 
    "lsSoundCtrl", 
    "showEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.last_stand_module.LSShowEventComponent.showEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventComponent"
}

### last_stand.last_stand_module.LSShowEventSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "Reactions", 
    "SelectionAccess", 
    "SelectionActivated", 
    "SelectionDeactivated", 
    "ShowEventActivated", 
    "ShowEventIterate", 
    "ShowEventModelsActivated", 
    "ShowEventRewardActivated", 
    "_onSettingsUpdate", 
    "_updateGameObjectComponent", 
    "_updateVisibility", 
    "hangarLoadingController", 
    "lsCtrl", 
    "onAddedRewardComponent", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onPrbEntitySwitched", 
    "onSelectionAdded", 
    "onSelectionRemoved", 
    "onShowEventAdded", 
    "update"
  ], 
  "bases": [
    "CGF.System", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.last_stand_module.LSShowEventSystem._onSettingsUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem._updateGameObjectComponent

- Kind: method
- Signature: (self, eventGameObject, queue, selectionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem._updateVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem.onAddedRewardComponent

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem.onSelectionAdded

- Kind: method
- Signature: (self, showEventComponent, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem.onSelectionRemoved

- Kind: method
- Signature: (self, showEventComponent, selectionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem.onShowEventAdded

- Kind: method
- Signature: (self, go, q, selectionAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LSShowEventSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.last_stand_module.LSShowEventSystem"
}

### last_stand.last_stand_module.LastStandModeModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.last_stand_module.registerModule

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.last_stand_module.LSShowEventComponent — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventComponent.showEvent (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem._onSettingsUpdate (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem._updateGameObjectComponent (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem._updateVisibility (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem.onAddedRewardComponent (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem.onMappingLoaded (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem.onMappingUnloaded (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem.onSelectionAdded (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem.onSelectionRemoved (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem.onShowEventAdded (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — DECLARES_METHOD → last_stand.last_stand_module.LSShowEventSystem.update (Runtime class dictionary)
- last_stand.last_stand_module.LSShowEventSystem — INHERITS → CGF.System (Runtime class __bases__)
- last_stand.last_stand_module.LSShowEventSystem — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.last_stand_module.LastStandModeModule — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.last_stand_module — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:42Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
