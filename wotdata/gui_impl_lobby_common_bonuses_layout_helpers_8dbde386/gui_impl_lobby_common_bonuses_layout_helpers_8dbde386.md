# gui.impl.lobby.common.bonuses_layout_helpers runtime API

- Module: gui.impl.lobby.common.bonuses_layout_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:24Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.bonuses_layout_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BaseSubTypeGetter", 
    "BaseValueGetter", 
    "BlueprintValueGetter", 
    "BonusesLayoutAttrs", 
    "BonusesLayoutHelper", 
    "CurrenciesSubTypeGetter", 
    "CustomizationSubTypeGetter", 
    "CustomizationValueGetter", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "GoodiesSubTypeGetter", 
    "IntCDValueGetter", 
    "IntelligenceBlueprintBonus", 
    "ItemsSubTypeGetter", 
    "LootBoxValueGetter", 
    "NationalBlueprintBonus", 
    "TYPE_CHECKING", 
    "TankmanSubTypeGetter", 
    "TankmanValueGetter", 
    "TokenValueGetter", 
    "VehiclesSubTypeGetter", 
    "VehiclesValueGetter", 
    "_HelperTypes", 
    "_logger", 
    "absolute_import", 
    "first", 
    "getDefaultSubTypeGetter", 
    "getDefaultValueGetter", 
    "getRecruitInfo", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "logging"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter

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

### gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter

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

### gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter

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
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter._BlueprintValueGetter__transformKey

- Kind: method
- Signature: (key, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BONUSES", 
    "DEFAULT", 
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

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BonusesLayoutHelper__getSubType", 
    "_BonusesLayoutHelper__getValue", 
    "_BonusesLayoutHelper__selectGetter", 
    "getParameter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__getSubType

- Kind: method
- Signature: (cls, bonus, subTypeGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper"
}

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__getValue

- Kind: method
- Signature: (cls, bonus, source, valueGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper"
}

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__selectGetter

- Kind: method
- Signature: (bonus, getters, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper"
}

### gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper.getParameter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper"
}

### gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.Enum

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

### gui.impl.lobby.common.bonuses_layout_helpers.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.Enum"
}

### gui.impl.lobby.common.bonuses_layout_helpers.GUI_ITEM_TYPE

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

### gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus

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

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus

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

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._localizedNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus"
}

### gui.impl.lobby.common.bonuses_layout_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter"
  ]
}

### gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter"
}

### gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "CONSUMABLE", 
    "CREW_BATTLE_BOOSTER", 
    "DEMOUNT_KIT", 
    "DEVICE_BATTLE_BOOSTER", 
    "IMPROVED_DEVICE", 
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

### gui.impl.lobby.common.bonuses_layout_helpers._logger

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

### gui.impl.lobby.common.bonuses_layout_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.bonuses_layout_helpers.getDefaultSubTypeGetter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.bonuses_layout_helpers.getDefaultValueGetter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.bonuses_layout_helpers.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.bonuses_layout_helpers.getVehicleCDForIntelligence

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.bonuses_layout_helpers.getVehicleCDForNational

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

- gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter._BlueprintValueGetter__transformKey (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BlueprintValueGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutAttrs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper._BonusesLayoutHelper__selectGetter (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper.getParameter (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.BonusesLayoutHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.CurrenciesSubTypeGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.CustomizationSubTypeGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.CustomizationValueGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.Enum — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.GoodiesSubTypeGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntCDValueGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.IntelligenceBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.ItemsSubTypeGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.LootBoxValueGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.NationalBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.TankmanSubTypeGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.TankmanValueGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.TokenValueGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter.getSubType (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.VehiclesSubTypeGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseSubTypeGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter — DECLARES_METHOD → gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter.getValue (Runtime class dictionary)
- gui.impl.lobby.common.bonuses_layout_helpers.VehiclesValueGetter — INHERITS → gui.impl.lobby.common.bonuses_layout_helpers.BaseValueGetter (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers._HelperTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.common.bonuses_layout_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.bonuses_layout_helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:07Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 74 relationships.
- 2026-12-13T12:23:24Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 74 relationships.
