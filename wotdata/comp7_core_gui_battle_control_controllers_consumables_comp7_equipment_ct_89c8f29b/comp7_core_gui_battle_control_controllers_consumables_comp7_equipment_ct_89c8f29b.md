# comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl runtime API

- Module: comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:21Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Comp7EquipmentController", 
    "Comp7ReplayEquipmentController", 
    "EQUIPMENT_STAGES", 
    "EQUIPMENT_TAG_TO_ITEM", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "PoiEquipmentNamesByPoiType", 
    "PoiStateUpdateSystem", 
    "REPLAY_EQUIPMENT_TAG_TO_ITEM", 
    "absolute_import", 
    "avatar_getter", 
    "equipment_ctrl", 
    "events", 
    "g_eventBus", 
    "typing", 
    "vehicles", 
    "viewvalues"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Comp7EquipmentController__addPoiByType", 
    "_Comp7EquipmentController__getPoiEquipment", 
    "_Comp7EquipmentController__onPoiAdded", 
    "_Comp7EquipmentController__onRoleEquipmentCounterChanged", 
    "_Comp7EquipmentController__onRoleEquipmentStateChanged", 
    "_Comp7EquipmentController__rediscoverPoi", 
    "_Comp7EquipmentController__rediscoverRoleSkill", 
    "clear", 
    "createItem", 
    "getRoleEquipmentCounter", 
    "getRoleEquipmentPreviousState", 
    "getRoleEquipmentState", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__addPoiByType

- Kind: method
- Signature: (self, poiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__getPoiEquipment

- Kind: method
- Signature: (poiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onPoiAdded

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentCounterChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentStateChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverPoi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverRoleSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentPreviousState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "createItem"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
    "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ListenersIterate", 
    "Reactions", 
    "StateAccess", 
    "StateIterate", 
    "getStateAccess", 
    "getStates", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStateAccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem"
}

### comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__addPoiByType (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__getPoiEquipment (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onPoiAdded (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentCounterChanged (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__onRoleEquipmentStateChanged (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverPoi (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController._Comp7EquipmentController__rediscoverRoleSkill (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.clear (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.createItem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentCounter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentPreviousState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.getRoleEquipmentState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController.createItem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController — INHERITS → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7EquipmentController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.Comp7ReplayEquipmentController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStateAccess (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.getStates (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem.periodUpdate (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl.PoiStateUpdateSystem — INHERITS → CGF.System (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → CGF (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → Event (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → gui.shared.events (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → items.vehicles (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.consumables.comp7_equipment_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:21Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 32 relationships.
