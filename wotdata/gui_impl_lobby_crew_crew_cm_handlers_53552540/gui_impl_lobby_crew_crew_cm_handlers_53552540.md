# gui.impl.lobby.crew.crew_cm_handlers runtime API

- Module: gui.impl.lobby.crew.crew_cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:34Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CREW", 
    "CrewContextMenuHandler", 
    "CrewTankmanContextMenuHandler", 
    "IItemsCache", 
    "VISIBLE_OPTIONS", 
    "dependency"
  ]
}

### gui.impl.lobby.crew.crew_cm_handlers.CREW

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CHANGE_CREW_MEMBER", 
    "CHANGE_SPECIALIZATION", 
    "DISMISS", 
    "PERSONAL_FILE", 
    "QUICK_TRAINING", 
    "RETRAIN", 
    "SEND_TO_BARRACKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_clearFlashValues", 
    "_generateOptions", 
    "_initFlashValues", 
    "changeCrewMember", 
    "changeSpecialization", 
    "dismiss", 
    "itemsCache", 
    "retrain", 
    "sendToToBarracks", 
    "showPersonalFile", 
    "showQuickTraining"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler", 
    "gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity"
  ]
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.changeCrewMember

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.changeSpecialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.dismiss

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.retrain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.sendToToBarracks

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.showPersonalFile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.showQuickTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_generateOptions", 
    "_initFlashValues", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.lobby.crew.widget.crew_widget_cm_handlers.CrewContextMenuHandler"
  ]
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler"
}

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

### gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_cm_handlers.IItemsCache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.crew_cm_handlers.CREW — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._clearFlashValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.changeCrewMember (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.changeSpecialization (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.dismiss (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.retrain (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.sendToToBarracks (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.showPersonalFile (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler.showQuickTraining (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — INHERITS → gui.Scaleform.framework.entities.EventSystemEntity.EventSystemEntity (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers.CrewContextMenuHandler — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler._generateOptions (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler._initFlashValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.CrewTankmanContextMenuHandler — INHERITS → gui.impl.lobby.crew.widget.crew_widget_cm_handlers.CrewContextMenuHandler (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_cm_handlers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_cm_handlers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_cm_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:14Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 25 relationships.
