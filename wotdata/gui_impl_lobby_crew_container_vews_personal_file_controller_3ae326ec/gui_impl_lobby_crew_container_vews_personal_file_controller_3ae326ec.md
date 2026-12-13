# gui.impl.lobby.crew.container_vews.personal_file.controller runtime API

- Module: gui.impl.lobby.crew.container_vews.personal_file.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:55:46Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.personal_file.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BasePersonalCaseController", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "IGuiLoader", 
    "NO_VEHICLE_ID", 
    "PersonalFileComponentViewEvents", 
    "PersonalFileInteractionController", 
    "R", 
    "dependency", 
    "showCrewPostProgressionView", 
    "showPerksDropDialog", 
    "showQuickTraining", 
    "showSkillsTraining", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getEvents", 
    "_getEventsProvider", 
    "_onChangeVehicleClick", 
    "_onRetrainClick"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.controllers.InteractionController"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._onChangeVehicleClick

- Kind: method
- Signature: (self, tankmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._onRetrainClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.Event"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileComponentViewEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_PersonalFileInteractionController__guiLoader", 
    "_PersonalFileInteractionController__isPerksResetDialogLoading", 
    "_getEvents", 
    "_getEventsProvider", 
    "_onCacheResync", 
    "_onIncreaseClick", 
    "_onResetClick", 
    "_onSetAnimationInProgress", 
    "_onSkillClick", 
    "_onSkillsTrained", 
    "_onWidgetClick", 
    "getCrewAssistSortSelection", 
    "onChangeTankman", 
    "onStopAnimations", 
    "setCrewAssistSortSelection"
  ], 
  "bases": [
    "gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController"
  ]
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._getEventsProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onCacheResync

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onIncreaseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onResetClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSetAnimationInProgress

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSkillClick

- Kind: method
- Signature: (self, tankmanInvID, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSkillsTrained

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onWidgetClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.getCrewAssistSortSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.onChangeTankman

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.onStopAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.setCrewAssistSortSelection

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController"
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.showCrewPostProgressionView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.showPerksDropDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.showQuickTraining

- Kind: function
- Signature: (tankmanInvID=-1, vehicleInvID=-1, previousViewID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.showSkillsTraining

- Kind: function
- Signature: (tankmanInvID, role, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.container_vews.personal_file.controller.wg_await

- Kind: function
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

- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._onChangeVehicleClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController._onRetrainClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.BasePersonalCaseController — INHERITS → gui.impl.lobby.container_views.base.controllers.InteractionController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.Event — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.Event.clear (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.personal_file.controller.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileComponentViewEvents — INHERITS → gui.impl.lobby.crew.container_vews.common.base_personal_case_events.BasePersonalCaseComponentViewEvents (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._getEventsProvider (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onIncreaseClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onResetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSetAnimationInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSkillClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onSkillsTrained (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController._onWidgetClick (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.getCrewAssistSortSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.onChangeTankman (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController.setCrewAssistSortSelection (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.personal_file.controller.PersonalFileInteractionController — INHERITS → gui.impl.lobby.crew.container_vews.common.base_personal_case_controller.BasePersonalCaseController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.personal_file.controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.personal_file.controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:46Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 37 relationships.
