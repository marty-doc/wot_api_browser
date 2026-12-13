# gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers runtime API

- Module: gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:41Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BaseConfirmedItemWarning", 
    "ConfirmedItemWarningTypes", 
    "DependsOnDevicesWarning", 
    "GUI_ITEM_TYPE", 
    "IntEnum", 
    "ItemHighlightTypes", 
    "PairModificationsWillBeDemount", 
    "REQ_CRITERIA", 
    "_HIGHLIGHTS_TYPE_TO_CRITERIA", 
    "_OVERLAY_TYPE_TO_CRITERIA", 
    "_equipmentBuiltInCriteria", 
    "_equipmentPlusCriteria", 
    "_optionalDeviceModernizedWithLevelCriteria", 
    "_optionalDeviceSimpleCriteria", 
    "_optionalDeviceTrophyBasicCriteria", 
    "_optionalDeviceTrophyUpgradedCriteria", 
    "getHighlightsTypeByItem", 
    "getOverlayTypeByItem", 
    "typing"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ConfirmedItemWarningTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DEPENDS_ON_DEVICES", 
    "PAIR_MODIFICATIONS_WILL_BE_DEMOUNT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DependsOnDevicesWarning__devicesName", 
    "getDevicesName", 
    "getType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning.getDevicesName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA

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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._equipmentBuiltInCriteria

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._equipmentPlusCriteria

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._optionalDeviceModernizedWithLevelCriteria

- Kind: function
- Signature: (level=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._optionalDeviceSimpleCriteria

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._optionalDeviceTrophyBasicCriteria

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers._optionalDeviceTrophyUpgradedCriteria

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.getHighlightsTypeByItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.getOverlayTypeByItem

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

- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ConfirmedItemWarningTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning.getDevicesName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.DependsOnDevicesWarning — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.PairModificationsWillBeDemount — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:41Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 22 relationships.
