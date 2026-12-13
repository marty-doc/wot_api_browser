# gui.shared.gui_items.artefacts runtime API

- Module: gui.shared.gui_items.artefacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:04Z
- Symbols: 519
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.artefacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "ARTEFACTS", 
    "BattleAbility", 
    "BattleBooster", 
    "Currency", 
    "Equipment", 
    "FittingItem", 
    "GUI_ITEM_ECONOMY_CODE", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IEpicBattleMetaGameController", 
    "ILobbyContext", 
    "ITEM_OPERATION", 
    "ITEM_PRICE_EMPTY", 
    "ITEM_TYPES", 
    "ItemPrice", 
    "KPI", 
    "LOG_CURRENT_EXCEPTION", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "MONEY_UNDEFINED", 
    "Money", 
    "OptionalDevice", 
    "R", 
    "RES_ICONS", 
    "RemovableDevice", 
    "SLOT_HIGHLIGHT_TYPES", 
    "STORE_CONSTANTS", 
    "SoftException", 
    "TAG_BUILTIN_PERK_BOOSTER", 
    "TAG_CREW_BATTLE_BOOSTER", 
    "TAG_EQUEPMENT_BUILTIN", 
    "TAG_NOT_FOR_SALE", 
    "TAG_OPT_DEVICE_DELUXE", 
    "TAG_OPT_DEVICE_HIDE_IF_NOT_IN_SHOP", 
    "TAG_OPT_DEVICE_TROPHY_BASIC", 
    "TAG_OPT_DEVICE_TROPHY_UPGRADED", 
    "TAG_TRIGGER", 
    "TOKEN_CREW_PERK_BOOST", 
    "TOKEN_CREW_PERK_REPLACE", 
    "TOKEN_OPT_DEVICE_DELUXE", 
    "TOKEN_OPT_DEVICE_SIMPLE", 
    "VehicleArtefact", 
    "absolute_import", 
    "artefacts", 
    "backport", 
    "collectKpi", 
    "dependency", 
    "getKpiFormatDescription", 
    "getSkillUserName", 
    "i18n", 
    "isSkillLearnt", 
    "replaceHyphenToUnderscore", 
    "stripColorTagDescrTags", 
    "tankmen", 
    "typing"
  ]
}

### gui.shared.gui_items.artefacts.ARTEFACTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 903, 
  "attribute_names": [
    "ACTIONSTUB_NAME", 
    "ADAPTATIONHEALTHRESTORE_BATTLEDESCR", 
    "ADAPTATIONHEALTHRESTORE_DESCR", 
    "ADAPTATIONHEALTHRESTORE_LONGDESCR", 
    "ADAPTATIONHEALTHRESTORE_NAME", 
    "ADAPTATIONHEALTHRESTORE_SHORTDESCR", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_DESCR", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_GAIN_DELUXE", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_GAIN_SIMPLE", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_LONG_SPECIAL", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_NAME", 
    "ADDITINVISIBILITYDEVICEBATTLEBOOSTER_SHORT_SPECIAL", 
    "ADDITIONALINVISIBILITYDEVICE_LONG_SPECIAL", 
    "ADDITIONALINVISIBILITYDEVICE_NAME", 
    "ADDITIONALINVISIBILITYDEVICE_SHORT_SPECIAL", 
    "ADDITIONALINVISIBILITYDEVICE_TIER1_NAME", 
    "ADDITIONALINVISIBILITYDEVICE_TIER2_NAME", 
    "ADDITIONALINVISIBILITYDEVICE_TIER3_NAME", 
    "ADDITIONAL_ARMOR_PLATES_1_NAME", 
    "ADDITIONAL_ARMOR_PLATES_2_NAME", 
    "AFTERBURNING_DESCR", 
    "AFTERBURNING_NAME", 
    "AIMINGSTABILIZERBATTLEBOOSTER_DESCR", 
    "AIMINGSTABILIZERBATTLEBOOSTER_GAIN_DELUXE", 
    "AIMINGSTABILIZERBATTLEBOOSTER_GAIN_SIMPLE", 
    "AIMINGSTABILIZERBATTLEBOOSTER_LONG_SPECIAL", 
    "AIMINGSTABILIZERBATTLEBOOSTER_NAME", 
    "AIMINGSTABILIZERBATTLEBOOSTER_SHORT_SPECIAL", 
    "AIMINGSTABILIZER_LONG_SPECIAL", 
    "AIMINGSTABILIZER_MK1_NAME", 
    "AIMINGSTABILIZER_MK2_NAME", 
    "AIMINGSTABILIZER_NAME", 
    "AIMINGSTABILIZER_TIER1_NAME", 
    "AIMINGSTABILIZER_TIER2_NAME", 
    "ALL_ACTION_ENUM", 
    "ALL_DESCRIPTION_ENUM", 
    "ALL_GAIN_ENUM", 
    "ANTIFRAGMENTATIONLINING_LONG_SPECIAL", 
    "ANTIFRAGMENTATIONLINING_NAME", 
    "ANTIFRAGMENTATIONLINING_SHORT_SPECIAL", 
    "ANTIFRAGMENTATIONLINING_TIER1_NAME", 
    "ANTIFRAGMENTATIONLINING_TIER2_NAME", 
    "ANTIFRAGMENTATIONLINING_TIER3_NAME", 
    "ANTIFRAGMENTATIONLINING_TIER4_NAME", 
    "ARCHETYPE_ADDITIONALINVISIBILITYDEVICE_NAME", 
    "ARCHETYPE_AIMINGSTABILIZER_NAME", 
    "ARCHETYPE_ANTIFRAGMENTATIONLINING_NAME", 
    "ARCHETYPE_CAMOUFLAGENET_NAME", 
    "ARCHETYPE_COATEDOPTICS_NAME", 
    "ARCHETYPE_COMMANDERSVIEW_NAME", 
    "ARCHETYPE_ENHANCEDAIMDRIVES_NAME", 
    "ARCHETYPE_EXTRAHEALTHRESERVE_NAME", 
    "ARCHETYPE_GROUSERS_NAME", 
    "ARCHETYPE_IMPROVEDCONFIGURATION_NAME", 
    "ARCHETYPE_IMPROVEDRADIOCOMMUNICATION_NAME", 
    "ARCHETYPE_IMPROVEDROTATIONMECHANISM_NAME", 
    "ARCHETYPE_IMPROVEDSIGHTS_NAME", 
    "ARCHETYPE_IMPROVEDVENTILATION_NAME", 
    "ARCHETYPE_MODERNIZEDAIMDRIVESAIMINGSTABILIZER_NAME_NOTEMPLATE", 
    "ARCHETYPE_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING_NAME_NOTEMPLATE", 
    "ARCHETYPE_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES_NAME_NOTEMPLATE", 
    "ARCHETYPE_MODERNIZEDTURBOCHARGERROTATIONMECHANISM_NAME_NOTEMPLATE", 
    "ARCHETYPE_STEREOSCOPE_NAME", 
    "ARCHETYPE_TANKRAMMER_NAME", 
    "ARCHETYPE_TEMPLATE", 
    "ARCHETYPE_TURBOCHARGER_NAME", 
    "ARTILLERY_LONGDESCR", 
    "ARTILLERY_NAME", 
    "ARTILLERY_SHORTDESCR", 
    "AUTOEXTINGUISHERS_ALWAYS", 
    "AUTOEXTINGUISHERS_DESCR", 
    "AUTOEXTINGUISHERS_LONG_SPECIAL", 
    "AUTOEXTINGUISHERS_NAME", 
    "AUTOEXTINGUISHERS_ONUSE", 
    "AUTOEXTINGUISHERS_RESTRICTION", 
    "AUTOEXTINGUISHERS_SHORT_SPECIAL", 
    "BERSERKER_BATTLEDESCR", 
    "BERSERKER_DESCR", 
    "BERSERKER_LONGDESCR", 
    "BERSERKER_NAME", 
    "BERSERKER_SHORTDESCR", 
    "BLACKOUT_HEADLIGHTS_1_NAME", 
    "BOMBER_LONGDESCR", 
    "BOMBER_NAME", 
    "BOMBER_SHORTDESCR", 
    "BRREGENERATIONKIT_BATTLEDESCR", 
    "BRREGENERATIONKIT_DESCR", 
    "BRREGENERATIONKIT_LONG_SPECIAL", 
    "BRREGENERATIONKIT_NAME", 
    "BRREGENERATIONKIT_SHORT_SPECIAL", 
    "BRREPAIRKIT_DESCR", 
    "BRREPAIRKIT_LONG_SPECIAL", 
    "BRREPAIRKIT_NAME", 
    "BRREPAIRKIT_SHORT_SPECIAL", 
    "BR_BOMBER_BATTLEDESCR", 
    "BR_BOMBER_DESCR", 
    "BR_BOMBER_LONGDESCR", 
    "BR_BOMBER_NAME", 
    "BR_BOMBER_SHORTDESCR", 
    "BR_MINEFIELD_BATTLEDESCR", 
    "BR_MINEFIELD_DESCR", 
    "BR_MINEFIELD_LONGDESCR", 
    "BR_MINEFIELD_NAME", 
    "BR_MINEFIELD_SHORTDESCR", 
    "BR_RESPAWN_NAME", 
    "BR_RESPAWN_PLATOON_DESCR", 
    "BR_RESPAWN_SOLO_DESCR", 
    "BR_SMOKE_BATTLEDESCR", 
    "BR_SMOKE_DESCR", 
    "BR_SMOKE_LONGDESCR", 
    "BR_SMOKE_NAME", 
    "BR_SMOKE_SHORTDESCR", 
    "BR_SMOKE_WITH_DAMAGE_BATTLEDESCR", 
    "BR_SMOKE_WITH_DAMAGE_DESCR", 
    "BR_SMOKE_WITH_DAMAGE_LONGDESCR", 
    "BR_SMOKE_WITH_DAMAGE_NAME", 
    "BR_SMOKE_WITH_DAMAGE_SHORTDESCR", 
    "BUILTINREPAIRKIT_ALWAYS", 
    "BUILTINREPAIRKIT_LONG_SPECIAL", 
    "BUILTINREPAIRKIT_NAME", 
    "BUILTINREPAIRKIT_ONUSE", 
    "BUILTINREPAIRKIT_RESTRICTION", 
    "CAMOUFLAGEBATTLEBOOSTER_ACTION_BOOST", 
    "CAMOUFLAGEBATTLEBOOSTER_ACTION_PERK", 
    "CAMOUFLAGEBATTLEBOOSTER_LONG_SPECIAL", 
    "CAMOUFLAGEBATTLEBOOSTER_NAME", 
    "CAMOUFLAGEBATTLEBOOSTER_SHORT_SPECIAL", 
    "CAMOUFLAGENET_BATTLEDESCR", 
    "CAMOUFLAGENET_LONG_SPECIAL", 
    "CAMOUFLAGENET_NAME", 
    "CAMOUFLAGENET_SHORT_SPECIAL", 
    "CAMOUFLAGENET_TIER2_NAME", 
    "CAMOUFLAGENET_TIER3_NAME", 
    "CHOCOLATE_ALWAYS", 
    "CHOCOLATE_DESCR", 
    "CHOCOLATE_LONG_SPECIAL", 
    "CHOCOLATE_NAME", 
    "CHOCOLATE_ONUSE", 
    "CHOCOLATE_RESTRICTION", 
    "CHOCOLATE_SHORT_SPECIAL", 
    "CLINGBRANDER_BATTLEDESCR", 
    "CLINGBRANDER_DESCR", 
    "CLINGBRANDER_LONGDESCR", 
    "CLINGBRANDER_NAME", 
    "CLINGBRANDER_SHORTDESCR", 
    "CLUTCHES_REPLACE_1_NAME", 
    "CLUTCHES_REPLACE_2_NAME", 
    "COATEDOPTICSBATTLEBOOSTER_DESCR", 
    "COATEDOPTICSBATTLEBOOSTER_GAIN_DELUXE", 
    "COATEDOPTICSBATTLEBOOSTER_GAIN_SIMPLE", 
    "COATEDOPTICSBATTLEBOOSTER_LONG_SPECIAL", 
    "COATEDOPTICSBATTLEBOOSTER_NAME", 
    "COATEDOPTICSBATTLEBOOSTER_SHORT_SPECIAL", 
    "COATEDOPTICS_LONG_SPECIAL", 
    "COATEDOPTICS_NAME", 
    "COATEDOPTICS_TIER1_NAME", 
    "COATEDOPTICS_TIER2_NAME", 
    "COATEDOPTICS_TIER3_NAME", 
    "COCACOLA_ALWAYS", 
    "COCACOLA_DESCR", 
    "COCACOLA_LONG_SPECIAL", 
    "COCACOLA_NAME", 
    "COCACOLA_ONUSE", 
    "COCACOLA_RESTRICTION", 
    "COCACOLA_SHORT_SPECIAL", 
    "COMMANDERSVIEW_LONG_SPECIAL", 
    "COMMANDERSVIEW_NAME", 
    "COMMANDERSVIEW_SHORT_SPECIAL", 
    "CORRODINGSHOT_BATTLEDESCR", 
    "CORRODINGSHOT_DESCR", 
    "CORRODINGSHOT_LONGDESCR", 
    "CORRODINGSHOT_NAME", 
    "CORRODINGSHOT_SHORTDESCR", 
    "CREWBATTLEBOOSTER_DESCR_BOOST", 
    "CREWBATTLEBOOSTER_DESCR_COMMANDER_SPECIAL", 
    "CREWBATTLEBOOSTER_DESCR_COMMON", 
    "CREWBATTLEBOOSTER_DESCR_PERK", 
    "CREWBATTLEBOOSTER_DESCR_REPLACE", 
    "CREWBATTLEBOOSTER_DESCR_SKILL", 
    "DELUXAIMINGSTABILIZER_LONG_SPECIAL", 
    "DELUXAIMINGSTABILIZER_NAME", 
    "DELUXCOATEDOPTICS_LONG_SPECIAL", 
    "DELUXCOATEDOPTICS_NAME", 
    "DELUXEADDITIONALINVISIBILITYDEVICE_LONG_SPECIAL", 
    "DELUXEADDITIONALINVISIBILITYDEVICE_NAME", 
    "DELUXEADDITIONALINVISIBILITYDEVICE_SHORT_SPECIAL", 
    "DELUXECAMOUFLAGENET_BATTLEDESCR", 
    "DELUXECAMOUFLAGENET_LONG_SPECIAL", 
    "DELUXECAMOUFLAGENET_NAME", 
    "DELUXECAMOUFLAGENET_SHORT_SPECIAL", 
    "DELUXEEXTRAHEALTHRESERVE_ADDITIONAL_DESCR", 
    "DELUXEEXTRAHEALTHRESERVE_EFFECT_CHASSISRESTORATION", 
    "DELUXEEXTRAHEALTHRESERVE_LONG_SPECIAL", 
    "DELUXEEXTRAHEALTHRESERVE_NAME", 
    "DELUXEEXTRAHEALTHRESERVE_SHORT_SPECIAL", 
    "DELUXEIMPROVEDROTATIONMECHANISM_LONG_SPECIAL", 
    "DELUXEIMPROVEDROTATIONMECHANISM_NAME", 
    "DELUXEIMPROVEDROTATIONMECHANISM_SHORT_SPECIAL", 
    "DELUXEIMPROVEDSIGHTS_LONG_SPECIAL", 
    "DELUXEIMPROVEDSIGHTS_NAME", 
    "DELUXEIMPROVEDSIGHTS_SHORT_SPECIAL", 
    "DELUXENHANCEDAIMDRIVES_LONG_SPECIAL", 
    "DELUXENHANCEDAIMDRIVES_NAME", 
    "DELUXESTEREOSCOPE_BATTLEDESCR", 
    "DELUXESTEREOSCOPE_LONG_SPECIAL", 
    "DELUXESTEREOSCOPE_NAME", 
    "DELUXESTEREOSCOPE_SHORT_SPECIAL", 
    "DELUXETURBOCHARGER_LONG_SPECIAL", 
    "DELUXETURBOCHARGER_NAME", 
    "DELUXETURBOCHARGER_SHORT_SPECIAL", 
    "DELUXIMPROVEDCONFIGURATION_LONG_SPECIAL", 
    "DELUXIMPROVEDCONFIGURATION_NAME", 
    "DELUXIMPROVEDCONFIGURA

### gui.shared.gui_items.artefacts.ARTEFACTS.getCrewActionForBattleBooster

- Kind: method
- Signature: (cls, crewBoosterName, crewFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ARTEFACTS"
}

### gui.shared.gui_items.artefacts.ARTEFACTS.getDescriptionForBattleBooster

- Kind: method
- Signature: (cls, crewBoosterName, crewFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ARTEFACTS"
}

### gui.shared.gui_items.artefacts.ARTEFACTS.getDeviceGainForBattleBooster

- Kind: method
- Signature: (cls, boosterName, deviceType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ARTEFACTS"
}

### gui.shared.gui_items.artefacts.BattleAbility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_BattleAbility__epicMetaGameCtrl", 
    "_getAltPrice", 
    "_level", 
    "_unlocked", 
    "fullDescription", 
    "getInstalledVehicles", 
    "getSubTypeName", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "itemTypeName", 
    "level", 
    "mayInstall", 
    "mayPurchase", 
    "setLevel", 
    "shortDescription", 
    "shortFilterAlert", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.Equipment"
  ]
}

### gui.shared.gui_items.artefacts.BattleAbility._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.getSubTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.shortFilterAlert

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleAbility.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleAbility"
}

### gui.shared.gui_items.artefacts.BattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_BattleBooster__lobbyContext", 
    "_getAltPrice", 
    "_getShortInfo", 
    "getAffectedSkillName", 
    "getAffectedSkillUserName", 
    "getBonusIcon", 
    "getBuiltinPerkBoosterAction", 
    "getBuiltinPerkBoosterDescription", 
    "getCrewBonus", 
    "getCrewBoosterAction", 
    "getCrewBoosterDescription", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOptDeviceBoosterDescription", 
    "getOptDeviceBoosterGainValue", 
    "getOverlayType", 
    "isAffectOnCrewLevel", 
    "isAffectedSkillLearnt", 
    "isAffectsOnVehicle", 
    "isBuiltinPerkBooster", 
    "isCrewBooster", 
    "isForSale", 
    "isHideIfNotInShop", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isOptionalDeviceCompatible", 
    "itemTypeName", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.Equipment"
  ]
}

### gui.shared.gui_items.artefacts.BattleBooster._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getAffectedSkillName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getAffectedSkillUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getBuiltinPerkBoosterAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getBuiltinPerkBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getCrewBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getCrewBoosterAction

- Kind: method
- Signature: (self, isPerkReplace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getCrewBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getOptDeviceBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getOptDeviceBoosterGainValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isAffectOnCrewLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isAffectedSkillLearnt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isAffectsOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isBuiltinPerkBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isCrewBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isHideIfNotInShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.isOptionalDeviceCompatible

- Kind: method
- Signature: (self, optionalDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.BattleBooster.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.BattleBooster"
}

### gui.shared.gui_items.artefacts.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.artefacts.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Currency"
}

### gui.shared.gui_items.artefacts.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Currency"
}

### gui.shared.gui_items.artefacts.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Currency"
}

### gui.shared.gui_items.artefacts.Equipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_getAltPrice", 
    "defaultLayoutValue", 
    "getAffectedSkillName", 
    "getBonusIcon", 
    "getBuiltinPerkBoosterAction", 
    "getBuiltinPerkBoosterDescription", 
    "getConflictedEquipments", 
    "getCrewBoosterAction", 
    "getCrewBoosterDescription", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOptDeviceBoosterDescription", 
    "getOptDeviceBoosterGainValue", 
    "icon", 
    "isAffectedSkillLearnt", 
    "isAffectsOnVehicle", 
    "isBuiltIn", 
    "isBuiltinPerkBooster", 
    "isCrewBooster", 
    "isHideIfNotInShop", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isOptionalDeviceCompatible", 
    "isRemovingStun", 
    "isTrigger", 
    "mayInstall"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.VehicleArtefact"
  ]
}

### gui.shared.gui_items.artefacts.Equipment._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.defaultLayoutValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getAffectedSkillName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getBuiltinPerkBoosterAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getBuiltinPerkBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getCrewBoosterAction

- Kind: method
- Signature: (self, isPerkReplace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getCrewBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getOptDeviceBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.getOptDeviceBoosterGainValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isAffectedSkillLearnt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isAffectsOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isBuiltIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isBuiltinPerkBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isCrewBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isHideIfNotInShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isOptionalDeviceCompatible

- Kind: method
- Signature: (self, optionalDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isRemovingStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.isTrigger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.Equipment.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Equipment"
}

### gui.shared.gui_items.artefacts.FittingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.artefacts.FittingItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem._isEnoughMoney

- Kind: method
- Signature: (cls, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.fullyConfigured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getBigHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getShopIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.getTarget

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isBoughtForAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isInInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isInitiallyUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.isUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayObtainForMoney

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, money, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayPurchaseWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.rentInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.FittingItem.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.FittingItem"
}

### gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CENTER_UNAVAILABLE", 
    "ITEM_IS_DUPLICATED", 
    "ITEM_IS_HIDDEN", 
    "ITEM_NO_PRICE", 
    "NOT_ENOUGH_BPCOIN", 
    "NOT_ENOUGH_CREDITS", 
    "NOT_ENOUGH_CRYSTAL", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_EQUIP_COIN", 
    "NOT_ENOUGH_EVENT_COIN", 
    "NOT_ENOUGH_GOLD", 
    "NOT_ENOUGH_MONEY", 
    "NO_RENT_PRICE", 
    "RENTAL_DISABLED", 
    "RENTAL_TIME_EXCEEDED", 
    "RESTORE_DISABLED", 
    "UNDEFINED", 
    "UNLOCK_ERROR", 
    "WALLET_NOT_AVAILABLE", 
    "getCurrencyError", 
    "isCurrencyError"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE.getCurrencyError

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE"
}

### gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE.isCurrencyError

- Kind: method
- Signature: (cls, errCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE"
}

### gui.shared.gui_items.artefacts.GUI_ITEM_TYPE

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

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.IEpicBattleMetaGameController"
}

### gui.shared.gui_items.artefacts.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.artefacts.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ILobbyContext"
}

### gui.shared.gui_items.artefacts.ITEM_OPERATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "UPGRADE"
  ], 
  "bases": []
}

### gui.shared.gui_items.artefacts.ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 165, 
  "attribute_names": [
    "AMMOBAY_NAME", 
    "BATTLEABILITY_NAME", 
    "BATTLEBOOSTER_NAME", 
    "CHASSIS_DESC", 
    "CHASSIS_NAME", 
    "CHASSIS_TAGS", 
    "CREWSKINS_ITEMTYPE_COMMON", 
    "CREWSKINS_ITEMTYPE_EPIC", 
    "CREWSKINS_ITEMTYPE_RARE", 
    "CUSTOMIZATION_ATTACHMENT", 
    "CUSTOMIZATION_ATTACHMENT_RARITY", 
    "CUSTOMIZATION_CAMOUFLAGE", 
    "CUSTOMIZATION_DECAL", 
    "CUSTOMIZATION_EMBLEM", 
    "CUSTOMIZATION_ENUM", 
    "CUSTOMIZATION_INSCRIPTION", 
    "CUSTOMIZATION_MODIFICATION", 
    "CUSTOMIZATION_OUTFIT", 
    "CUSTOMIZATION_PAINT", 
    "CUSTOMIZATION_PERSONALNUMBER_1", 
    "CUSTOMIZATION_PERSONALNUMBER_2", 
    "CUSTOMIZATION_PERSONALNUMBER_3", 
    "CUSTOMIZATION_PLURAL_ATTACHMENT", 
    "CUSTOMIZATION_PLURAL_CAMOUFLAGE", 
    "CUSTOMIZATION_PLURAL_CUSTOMSTYLE", 
    "CUSTOMIZATION_PLURAL_DECAL", 
    "CUSTOMIZATION_PLURAL_EMBLEM", 
    "CUSTOMIZATION_PLURAL_ENUM", 
    "CUSTOMIZATION_PLURAL_INSCRIPTION", 
    "CUSTOMIZATION_PLURAL_MODIFICATION", 
    "CUSTOMIZATION_PLURAL_OUTFIT", 
    "CUSTOMIZATION_PLURAL_PAINT", 
    "CUSTOMIZATION_PLURAL_PERSONALNUMBER", 
    "CUSTOMIZATION_PLURAL_PROJECTIONDECAL", 
    "CUSTOMIZATION_PLURAL_STATTRACKER", 
    "CUSTOMIZATION_PLURAL_UNCUSTOMSTYLE", 
    "CUSTOMIZATION_PROJECTIONDECAL", 
    "CUSTOMIZATION_STATTRACKER", 
    "CUSTOMIZATION_STYLE", 
    "DUALGUN_NAME", 
    "ENGINE_DESC", 
    "ENGINE_NAME", 
    "ENGINE_TAGS", 
    "EQUIPMENT_DESC", 
    "EQUIPMENT_NAME", 
    "EQUIPMENT_TAGS", 
    "FUELTANK_NAME", 
    "FUEL_TANK_DESC", 
    "FUEL_TANK_NAME", 
    "FUEL_TANK_TAGS", 
    "GUN_DESC", 
    "GUN_NAME", 
    "GUN_TAGS", 
    "MARKER_IGR", 
    "OPTIONALDEVICE_DESC", 
    "OPTIONALDEVICE_NAME", 
    "OPTIONALDEVICE_TAGS", 
    "RADIO_DESC", 
    "RADIO_NAME", 
    "RADIO_TAGS", 
    "SHELL_DIMENSION_INCH", 
    "SHELL_DIMENSION_MM", 
    "SHELL_DIMENSION_SM", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_CR", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_HE", 
    "SHELL_KINDSABBREVIATION_ENUM", 
    "SHELL_KINDSABBREVIATION_HIGH_EXPLOSIVE", 
    "SHELL_KINDSABBREVIATION_HOLLOW_CHARGE", 
    "SHELL_KINDS_ARMOR_PIERCING", 
    "SHELL_KINDS_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_HOLLOW_CHARGE", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_UPPERCASE_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_UPPERCASE_HOLLOW_CHARGE", 
    "SHELL_NAME", 
    "SHOT_DESC", 
    "SHOT_NAME", 
    "SHOT_TAGS", 
    "SURVEYINGDEVICE_NAME", 
    "TANKMAN_GENDER_MAN", 
    "TANKMAN_GENDER_WOMAN", 
    "TANKMAN_ROLES_COMMANDER", 
    "TANKMAN_ROLES_DRIVER", 
    "TANKMAN_ROLES_ENUM", 
    "TANKMAN_ROLES_FEMALE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_RADIOMAN", 
    "TANKMAN_ROLES_GUNNER", 
    "TANKMAN_ROLES_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_RADIOMAN", 
    "TANKMAN_SKILLS_ENUM", 
    "TANKMAN_SKILLS_MAIN", 
    "TANKMAN_SKILLS_TYPE_ENUM", 
    "TANKMAN_SKILLS_TYPE_PERK", 
    "TANKMAN_SKILLS_TYPE_PERK_COMMON", 
    "TANKMAN_SKILLS_TYPE_PERK_SHORT", 
    "TANKMAN_SKILLS_TYPE_SKILL", 
    "TANKMAN_SKILLS_TYPE_SKILL_SHORT", 
    "TANKMAN_SKILL_NOT_BE_USED", 
    "TRACK_NAME", 
    "TURRETROTATOR_NAME", 
    "TURRET_DESC", 
    "TURRET_NAME", 
    "TURRET_TAGS", 
    "TWINGUN_NAME", 
    "VEHICLE_DESC", 
    "VEHICLE_NAME", 
    "VEHICLE_TAGS_AT_SPG_DESC", 
    "VEHICLE_TAGS_AT_SPG_NAME", 
    "VEHICLE_TAGS_HEAVY_TANK_DESC", 
    "VEHICLE_TAGS_HEAVY_TANK_NAME", 
    "VEHICLE_TAGS_LIGHT_TANK_DESC", 
    "VEHICLE_TAGS_LIGHT_TANK_NAME", 
    "VEHICLE_TAGS_MEDIUM_TANK_DESC", 
    "VEHICLE_TAGS_MEDIUM_TANK_NAME", 
    "VEHICLE_TAGS_SPG_DESC", 
    "VEHICLE_TAGS_SPG_NAME", 
    "WHEEL_NAME", 
    "customization", 
    "customizationPlural", 
    "shell_kindsabbreviation", 
    "tankman_roles", 
    "tankman_skills", 
    "tankman_skills_type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.artefacts.ITEM_TYPES.customization

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

### gui.shared.gui_items.artefacts.ITEM_TYPES.customizationPlural

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

### gui.shared.gui_items.artefacts.ITEM_TYPES.shell_kindsabbreviation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

### gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_roles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

### gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_skills

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

### gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_skills_type

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ITEM_TYPES"
}

### gui.shared.gui_items.artefacts.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.artefacts.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.ItemPrice"
}

### gui.shared.gui_items.artefacts.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ItemPrice"
}

### gui.shared.gui_items.artefacts.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ItemPrice"
}

### gui.shared.gui_items.artefacts.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ItemPrice"
}

### gui.shared.gui_items.artefacts.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ItemPrice"
}

### gui.shared.gui_items.artefacts.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.ItemPrice"
}

### gui.shared.gui_items.artefacts.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.ItemPrice"
}

### gui.shared.gui_items.artefacts.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.artefacts.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.KPI"
}

### gui.shared.gui_items.artefacts.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.artefacts.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.artefacts.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.artefacts.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.artefacts.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.Money"
}

### gui.shared.gui_items.artefacts.OptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### gui.shared.gui_items.artefacts.OptionalDevice._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.canUseDemountKit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getBonusOverlay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getDeconstructPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getOverlayIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getRemovalPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.getUpgradePrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.hasSimilarDevicesInstalled

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isDeluxe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isModernized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isRegular

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isSimilarDevice

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isTrophy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isUpgradable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.isUpgraded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.mayPurchaseUpgrade

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.mayPurchaseUpgradeWithExchange

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.OptionalDevice.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.OptionalDevice"
}

### gui.shared.gui_items.artefacts.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.shared.gui_items.artefacts.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RES_ICONS"
}

### gui.shared.gui_items.artefacts.RemovableDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRemovalPrice", 
    "isRemovable"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.VehicleArtefact"
  ]
}

### gui.shared.gui_items.artefacts.RemovableDevice.getRemovalPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.RemovableDevice"
}

### gui.shared.gui_items.artefacts.RemovableDevice.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.RemovableDevice"
}

### gui.shared.gui_items.artefacts.SLOT_HIGHLIGHT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.artefacts.STORE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.artefacts.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.gui_items.artefacts.TAG_BUILTIN_PERK_BOOSTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TAG_CREW_BATTLE_BOOSTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TAG_EQUEPMENT_BUILTIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TAG_NOT_FOR_SALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TAG_OPT_DEVICE_DELUXE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TAG_OPT_DEVICE_HIDE_IF_NOT_IN_SHOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TAG_OPT_DEVICE_TROPHY_BASIC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TAG_OPT_DEVICE_TROPHY_UPGRADED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TAG_TRIGGER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TOKEN_CREW_PERK_BOOST

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TOKEN_CREW_PERK_REPLACE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TOKEN_OPT_DEVICE_DELUXE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.TOKEN_OPT_DEVICE_SIMPLE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.artefacts.VehicleArtefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getShortInfo", 
    "crewLevelIncrease", 
    "formattedShortDescription", 
    "getKpi", 
    "getShopIcon", 
    "getVehicleLevelRange", 
    "icon", 
    "isForSale", 
    "isRemovingStun", 
    "isStimulator", 
    "isUpgradable", 
    "level", 
    "tags"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.artefacts.VehicleArtefact._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.getKpi

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.getVehicleLevelRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.isRemovingStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.isStimulator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.isUpgradable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.VehicleArtefact.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.artefacts.VehicleArtefact"
}

### gui.shared.gui_items.artefacts.collectKpi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.artefacts.getKpiFormatDescription

- Kind: function
- Signature: (kpi)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.artefacts.getSkillUserName

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.artefacts.isSkillLearnt

- Kind: function
- Signature: (skillName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.artefacts.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.artefacts.stripColorTagDescrTags

- Kind: function
- Signature: (descr)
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

- gui.shared.gui_items.artefacts.ARTEFACTS — DECLARES_METHOD → gui.shared.gui_items.artefacts.ARTEFACTS.getCrewActionForBattleBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ARTEFACTS — DECLARES_METHOD → gui.shared.gui_items.artefacts.ARTEFACTS.getDescriptionForBattleBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ARTEFACTS — DECLARES_METHOD → gui.shared.gui_items.artefacts.ARTEFACTS.getDeviceGainForBattleBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ARTEFACTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility.getSubTypeName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleAbility.setLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleAbility.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleAbility.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleAbility.level (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleAbility.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleAbility.shortFilterAlert (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleAbility.userType (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleAbility — INHERITS → gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getAffectedSkillName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getAffectedSkillUserName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getBuiltinPerkBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getBuiltinPerkBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getCrewBonus (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getCrewBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getCrewBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getOptDeviceBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getOptDeviceBoosterGainValue (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isAffectOnCrewLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isAffectedSkillLearnt (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isAffectsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isBuiltinPerkBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isCrewBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isHideIfNotInShop (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.isOptionalDeviceCompatible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.artefacts.BattleBooster.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleBooster.isForSale (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleBooster.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleBooster — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.BattleBooster.userType (Runtime property descriptor)
- gui.shared.gui_items.artefacts.BattleBooster — INHERITS → gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.artefacts.Currency — DECLARES_METHOD → gui.shared.gui_items.artefacts.Currency.convertExternal (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Currency — DECLARES_METHOD → gui.shared.gui_items.artefacts.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Currency — DECLARES_METHOD → gui.shared.gui_items.artefacts.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getAffectedSkillName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getBuiltinPerkBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getBuiltinPerkBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getCrewBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getCrewBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getOptDeviceBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.getOptDeviceBoosterGainValue (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isAffectedSkillLearnt (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isAffectsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isBuiltinPerkBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isCrewBooster (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isHideIfNotInShop (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.isOptionalDeviceCompatible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_METHOD → gui.shared.gui_items.artefacts.Equipment.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Equipment.defaultLayoutValue (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Equipment.icon (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Equipment.isBuiltIn (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Equipment.isRemovingStun (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Equipment.isTrigger (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Equipment — INHERITS → gui.shared.gui_items.artefacts.VehicleArtefact (Runtime class __bases__)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem._compare (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem._isEnoughMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem._sortByType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getBigHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getBuyPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getParams (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getSellPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.getTarget (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayObtainForMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayRent (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_METHOD → gui.shared.gui_items.artefacts.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.descriptor (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.fullyConfigured (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.icon (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isForSale (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isInInventory (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isPremium (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isRentable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isRented (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isSecret (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.isUnlocked (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.level (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.longUserName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.name (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.rentInfo (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.restoreInfo (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.sellPrices (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.userName (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.FittingItem.userType (Runtime property descriptor)
- gui.shared.gui_items.artefacts.FittingItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE.getCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE — DECLARES_METHOD → gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE.isCurrencyError (Runtime class dictionary)
- gui.shared.gui_items.artefacts.GUI_ITEM_ECONOMY_CODE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.artefacts.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_METHOD → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.gui_items.artefacts.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.update (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_METHOD → gui.shared.gui_items.artefacts.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ILobbyContext — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.ITEM_TYPES — DECLARES_METHOD → gui.shared.gui_items.artefacts.ITEM_TYPES.customization (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES — DECLARES_METHOD → gui.shared.gui_items.artefacts.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES — DECLARES_METHOD → gui.shared.gui_items.artefacts.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES — DECLARES_METHOD → gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES — DECLARES_METHOD → gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES — DECLARES_METHOD → gui.shared.gui_items.artefacts.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.artefacts.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.artefacts.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.artefacts.ItemPrice.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.artefacts.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice — DECLARES_METHOD → gui.shared.gui_items.artefacts.ItemPrice.isDefined (Runtime class dictionary)
- gui.shared.gui_items.artefacts.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.ItemPrice.defPrice (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ItemPrice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.ItemPrice.price (Runtime property descriptor)
- gui.shared.gui_items.artefacts.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.KPI — DECLARES_METHOD → gui.shared.gui_items.artefacts.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.gui_items.artefacts.KPI — DECLARES_METHOD → gui.shared.gui_items.artefacts.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.gui_items.artefacts.KPI — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.KPI.isDebuff (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.KPI.isPositive (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.KPI.name (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.KPI.situational (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.KPI.specValue (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.KPI.type (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.KPI.value (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.gui_items.artefacts.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money._Money__convert (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money._copy (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money._setValue (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.apply (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.copy (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.exchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.extractMoneyDict (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.get (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.getCurrency (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.getNegative (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.getPositive (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.getSetCurrencies (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.getShortage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.getSignValue (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.hasMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.isCompound (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.isCurrencyDefined (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.isDefined (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.isSet (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.items (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.iterallitems (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.iteritems (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.makeFrom (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.makeMoney (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.replace (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.replaceAll (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.toAbs (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.toDict (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.toDictsList (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.toMoneyTuple (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.toNonNegative (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_METHOD → gui.shared.gui_items.artefacts.Money.toSignDict (Runtime class dictionary)
- gui.shared.gui_items.artefacts.Money — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Money.bpcoin (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Money.credits (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Money.crystal (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Money.currencies (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Money.equipCoin (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Money.eventCoin (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.Money.gold (Runtime property descriptor)
- gui.shared.gui_items.artefacts.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice._compare (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.OptionalDevice.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.isDeluxe (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.isModernized (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.isRegular (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.isTrophy (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.isUpgradable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.isUpgraded (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.level (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.OptionalDevice.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.artefacts.OptionalDevice — INHERITS → gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getResource (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — DECLARES_METHOD → gui.shared.gui_items.artefacts.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.RemovableDevice — DECLARES_METHOD → gui.shared.gui_items.artefacts.RemovableDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.gui_items.artefacts.RemovableDevice — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.RemovableDevice.isRemovable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.RemovableDevice — INHERITS → gui.shared.gui_items.artefacts.VehicleArtefact (Runtime class __bases__)
- gui.shared.gui_items.artefacts.SLOT_HIGHLIGHT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.artefacts.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_METHOD → gui.shared.gui_items.artefacts.VehicleArtefact._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_METHOD → gui.shared.gui_items.artefacts.VehicleArtefact.formattedShortDescription (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_METHOD → gui.shared.gui_items.artefacts.VehicleArtefact.getKpi (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_METHOD → gui.shared.gui_items.artefacts.VehicleArtefact.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_METHOD → gui.shared.gui_items.artefacts.VehicleArtefact.getVehicleLevelRange (Runtime class dictionary)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.VehicleArtefact.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.VehicleArtefact.icon (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.VehicleArtefact.isForSale (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.VehicleArtefact.isRemovingStun (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.VehicleArtefact.isStimulator (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.VehicleArtefact.isUpgradable (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.VehicleArtefact.level (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact — DECLARES_PROPERTY → gui.shared.gui_items.artefacts.VehicleArtefact.tags (Runtime property descriptor)
- gui.shared.gui_items.artefacts.VehicleArtefact — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.artefacts — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.artefacts — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.artefacts — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.artefacts — IMPORTS → items.artefacts (Runtime module namespace reference)
- gui.shared.gui_items.artefacts — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.artefacts — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:04Z | runtime_introspection | Read-only REPL inventory: 519 symbols and 502 relationships.
