# gui.lootbox_system.base.bonuses_layout_helpers runtime API

- Module: gui.lootbox_system.base.bonuses_layout_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:24Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### gui.lootbox_system.base.bonuses_layout_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BonusesHelper", 
    "BonusesLayoutAttrs", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IntelligenceBlueprintBonus", 
    "NationalBlueprintBonus", 
    "TYPE_CHECKING", 
    "_BaseSubTypeGetter", 
    "_BaseValueGetter", 
    "_BlueprintValueGetter", 
    "_CurrenciesSubTypeGetter", 
    "_CustomizationSubTypeGetter", 
    "_CustomizationValueGetter", 
    "_GoodiesSubTypeGetter", 
    "_HelperTypes", 
    "_IntCDValueGetter", 
    "_ItemsSubTypeGetter", 
    "_LootBoxValueGetter", 
    "_SUBTYPE_GETTERS", 
    "_TankmanSubTypeGetter", 
    "_TankmanValueGetter", 
    "_TokenValueGetter", 
    "_VALUE_GETTERS", 
    "_VehiclesSubTypeGetter", 
    "_VehiclesValueGetter", 
    "_logger", 
    "first", 
    "getCustomizationItem", 
    "getRecruitInfo", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "logging"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__getSubType

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper"
}

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper"
}

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__selectGetter

- Kind: method
- Signature: (bonus, getters, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper"
}

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper.getParameter

- Kind: method
- Signature: (cls, bonus, source, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper"
}

### gui.lootbox_system.base.bonuses_layout_helpers.BonusesLayoutAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "RARITY", 
    "VISIBILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers.Enum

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

### gui.lootbox_system.base.bonuses_layout_helpers.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.Enum"
}

### gui.lootbox_system.base.bonuses_layout_helpers.GUI_ITEM_TYPE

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

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_NationalBlueprintBonus__getNationID", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "_localizedNationName", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory", 
    "getLabel", 
    "getLightViewModelData"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._localizedNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.lootbox_system.base.bonuses_layout_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BlueprintValueGetter__transformKey", 
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter._BlueprintValueGetter__transformKey

- Kind: method
- Signature: (key, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CONSUMABLE", 
    "CREW_BATTLE_BOOSTER", 
    "DEMOUNT_KIT", 
    "DEVICE_BATTLE_BOOSTER", 
    "IMPROVED_DEVICE", 
    "LOCKED_3D_STYLE", 
    "LOCKED_STYLE", 
    "MENTORING_LICENSE", 
    "MODERNIZED_DEVICE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RENT", 
    "STIMULATOR", 
    "STYLE_3D", 
    "TANKWOMAN", 
    "TROPHY_DEVICE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter"
  ]
}

### gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter"
}

### gui.lootbox_system.base.bonuses_layout_helpers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.lootbox_system.base.bonuses_layout_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.bonuses_layout_helpers.getCustomizationItem

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.bonuses_layout_helpers.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.bonuses_layout_helpers.getVehicleCDForIntelligence

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.lootbox_system.base.bonuses_layout_helpers.getVehicleCDForNational

- Kind: function
- Signature: (fragmentCD)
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

- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper.getParameter (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.BonusesLayoutAttrs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.Enum — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.Enum._convert (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.IntelligenceBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers.NationalBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter._BlueprintValueGetter__transformKey (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._BlueprintValueGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._CurrenciesSubTypeGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._CustomizationSubTypeGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._CustomizationValueGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._GoodiesSubTypeGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._HelperTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._IntCDValueGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._ItemsSubTypeGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._LootBoxValueGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._TankmanSubTypeGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._TankmanValueGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._TokenValueGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._VehiclesSubTypeGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseSubTypeGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter.getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout_helpers._VehiclesValueGetter — INHERITS → gui.lootbox_system.base.bonuses_layout_helpers._BaseValueGetter (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.bonuses_layout_helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:24Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 74 relationships.
