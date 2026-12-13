# frontline.gui.battle_control.controllers.equipment_items runtime API

- Module: frontline.gui.battle_control.controllers.equipment_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:23Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### frontline.gui.battle_control.controllers.equipment_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EQUIPMENT_STAGES", 
    "ResMgr", 
    "_ActivationError", 
    "_EQUIPMENT_CONFIG_PATH", 
    "_FLInspireItem", 
    "_FLRegenerationKit", 
    "_FLStealthRadarItem", 
    "_InspireItem", 
    "_RegenerationKitItem", 
    "_ReplayItem", 
    "_StealthRadarItem", 
    "absolute_import", 
    "getEquipmentWorkingResult", 
    "registerEquipmentItem", 
    "registerFLEquipmentsItems"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES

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

### frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES"
}

### frontline.gui.battle_control.controllers.equipment_items._ActivationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActivationError(key, ctx)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items._ActivationError._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

### frontline.gui.battle_control.controllers.equipment_items._ActivationError._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActivationError object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

### frontline.gui.battle_control.controllers.equipment_items._ActivationError._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActivationError object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

### frontline.gui.battle_control.controllers.equipment_items._ActivationError.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

### frontline.gui.battle_control.controllers.equipment_items._ActivationError.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ActivationError"
}

### frontline.gui.battle_control.controllers.equipment_items._EQUIPMENT_CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.battle_control.controllers.equipment_items._FLInspireItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._InspireItem"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items._FLInspireItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._FLInspireItem"
}

### frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit"
}

### frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._StealthRadarItem"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem"
}

### frontline.gui.battle_control.controllers.equipment_items._InspireItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "canActivate", 
    "getActivationCode", 
    "getAnimationType"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem"
}

### frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem"
}

### frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem"
}

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ReplayItem__cooldownTime", 
    "canActivate", 
    "getCooldownPercents", 
    "getEntitiesIterator", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getCooldownPercents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getReplayTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### frontline.gui.battle_control.controllers.equipment_items._ReplayItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_control.controllers.equipment_items._ReplayItem"
}

### frontline.gui.battle_control.controllers.equipment_items._StealthRadarItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### frontline.gui.battle_control.controllers.equipment_items.getEquipmentWorkingResult

- Kind: function
- Signature: (item, result, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.battle_control.controllers.equipment_items.registerEquipmentItem

- Kind: function
- Signature: (equipmentName, itemCls, replayItemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.battle_control.controllers.equipment_items.registerFLEquipmentsItems

- Kind: function
- Signature: ()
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

- frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._ActivationError._asdict (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._ActivationError._make (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._ActivationError._replace (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.equipment_items._ActivationError.ctx (Runtime property descriptor)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError — DECLARES_PROPERTY → frontline.gui.battle_control.controllers.equipment_items._ActivationError.key (Runtime property descriptor)
- frontline.gui.battle_control.controllers.equipment_items._ActivationError — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._FLInspireItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._FLInspireItem.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._FLInspireItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._InspireItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._FLRegenerationKit — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._FLStealthRadarItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._StealthRadarItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._InspireItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.getActivationCode (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem.getAnimationType (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._RegenerationKitItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._ReplayItem.canActivate (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getCooldownPercents (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem — DECLARES_METHOD → frontline.gui.battle_control.controllers.equipment_items._ReplayItem.update (Runtime class dictionary)
- frontline.gui.battle_control.controllers.equipment_items._ReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items._StealthRadarItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- frontline.gui.battle_control.controllers.equipment_items — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:35Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 26 relationships.
