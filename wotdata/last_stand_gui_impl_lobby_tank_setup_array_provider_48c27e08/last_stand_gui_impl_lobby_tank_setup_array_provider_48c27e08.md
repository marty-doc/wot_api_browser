# last_stand.gui.impl.lobby.tank_setup.array_provider runtime API

- Module: last_stand.gui.impl.lobby.tank_setup.array_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:16Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tank_setup.array_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ConsumableDeviceProvider", 
    "LSConsumableProvider", 
    "R", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "backport"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ConsumableDeviceProvider__fillDescription", 
    "_fillHighlights", 
    "_getEquipment", 
    "_getItemCriteria", 
    "_getItemTypeID", 
    "_mayInstall", 
    "createSlot", 
    "getItemViewModel", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._fillHighlights

- Kind: method
- Signature: (self, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getItemTypeID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.getItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXCLUDE_TAGS", 
    "INCLUDE_TAGS", 
    "_getItemCriteria", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._ConsumableDeviceProvider__fillDescription (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._fillHighlights (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getEquipment (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getItemCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._getItemTypeID (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider._mayInstall (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.createSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.getItemViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider.updateSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.ConsumableDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider._getItemCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider.createSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.LSConsumableProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.impl.lobby.tank_setup.array_provider.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.array_provider — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:16Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 22 relationships.
