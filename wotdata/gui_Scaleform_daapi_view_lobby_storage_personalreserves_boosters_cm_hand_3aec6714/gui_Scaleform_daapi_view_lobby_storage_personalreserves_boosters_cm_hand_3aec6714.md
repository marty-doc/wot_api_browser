# gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:57Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CMLabel", 
    "CM_BUY_COLOR", 
    "ContextMenu", 
    "IGoodiesCache", 
    "PersonalReservesCMHandler", 
    "SequenceIDGenerator", 
    "_ORIGIN", 
    "_SOURCE", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "option", 
    "shared_events", 
    "shop"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.CMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.CM_BUY_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._makeOption

- Kind: method
- Signature: (self, label, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PersonalReservesCMHandler__goodiesCache", 
    "_PersonalReservesCMHandler__sqGen", 
    "_getOptionCustomData", 
    "activate", 
    "buy", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.buy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers._ORIGIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers._SOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.option

- Kind: function
- Signature: (order, label)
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

- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.CMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.activate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler — INHERITS → gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers — IMPORTS → gui.shop (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:57Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 36 relationships.
