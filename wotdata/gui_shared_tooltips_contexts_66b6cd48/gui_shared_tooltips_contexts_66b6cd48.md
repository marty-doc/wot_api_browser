# gui.shared.tooltips.contexts runtime API

- Module: gui.shared.tooltips.contexts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:51Z
- Symbols: 568
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.contexts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 135, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "ArmorInspectorContext", 
    "AwardBattleBoosterContext", 
    "AwardContext", 
    "BadgeContext", 
    "BadgeParamsConfiguration", 
    "BaseHangarParamContext", 
    "BattleBoosterContext", 
    "BattleConsumableContext", 
    "BattlePassGiftTokenContext", 
    "BattleResultContext", 
    "BattleResultMarkOfMasteryContext", 
    "BattleResultMarksOnGunContext", 
    "BlueprintContext", 
    "BlueprintTypes", 
    "BoosterContext", 
    "BoosterInfoContext", 
    "BoosterStatsConfiguration", 
    "CarouselContext", 
    "ClanProfileFortBuildingContext", 
    "ClanReserveContext", 
    "CmpModulesWithVehicleContext", 
    "CmpParamContext", 
    "ContactContext", 
    "CrewBookContext", 
    "CrewSkinContext", 
    "CyberSportUnitContext", 
    "DB_ID_TO_RECORD", 
    "DefaultContext", 
    "DemountKitContext", 
    "DogTagInfoContext", 
    "EasyTankEquipParamContext", 
    "EmptyOptDeviceSlotContext", 
    "ExtendedAwardContext", 
    "FinalStatisticContext", 
    "FortPopoverDefResProgressContext", 
    "FortificationContext", 
    "GUI_ITEM_TYPE", 
    "HangarCardContext", 
    "HangarCarouselContext", 
    "HangarContext", 
    "HangarParamContext", 
    "HangarServerStatusContext", 
    "HangarSlotContext", 
    "HangarTutorialContext", 
    "IBattlePassController", 
    "IEventsCache", 
    "IGoodiesCache", 
    "IGuiItemsFactory", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ILoadoutController", 
    "IOffersDataProvider", 
    "IRankedBattlesController", 
    "InventoryBattleBoosterContext", 
    "InventoryContext", 
    "ModuleContext", 
    "ModuleInfoContext", 
    "NO_BONUS_SIMPLIFIED_SCHEME", 
    "NationChangeHangarContext", 
    "NotRecruitedTankmanContext", 
    "PM_BRANCH", 
    "ParamTooltipType", 
    "ParamsConfiguration", 
    "PersonalMissionCampaignContext", 
    "PersonalMissionContext", 
    "PersonalMissionOperationContext", 
    "PersonalMissionOperationDisabledTooltipContext", 
    "PersonalMissionsPointsTooltipContext", 
    "PostProgressionParamContext", 
    "PotapovQuestsChainContext", 
    "PreviewContext", 
    "PreviewParamContext", 
    "ProfileContext", 
    "QuestContext", 
    "QuestsBoosterContext", 
    "R", 
    "RENT_TYPE_TO_DURATION", 
    "RankedRankContext", 
    "ReferralProgramBadgeContext", 
    "ReserveContext", 
    "SeniorityAwardContext", 
    "SessionStatsContext", 
    "SettingsMinimapContext", 
    "ShopAchievementContext", 
    "ShopBattleBoosterContext", 
    "ShopBoosterContext", 
    "ShopContext", 
    "ShopCustomizationContext", 
    "SquadRestrictionContext", 
    "StatsConfiguration", 
    "StatusConfiguration", 
    "TOOLTIP_COMPONENT", 
    "TankSetupParamContext", 
    "TankmanHangarContext", 
    "TechCustomizationContext", 
    "TechMainContext", 
    "TechTreeContext", 
    "ToolTipContext", 
    "VehCmpConfigurationContext", 
    "VehCmpConfigurationSlotContext", 
    "VehCmpModulesContext", 
    "VehicleAnnouncementContext", 
    "VehicleEliteBonusContext", 
    "VehicleHistoricalReferenceContext", 
    "WinbackDiscountContext", 
    "_CAPS", 
    "_getCmpInitialVehicle", 
    "_getCmpVehicle", 
    "absolute_import", 
    "backport", 
    "bonus_helper", 
    "cmp_helpers", 
    "constants", 
    "dependency", 
    "factories", 
    "first", 
    "g_cmpConfiguratorVehicle", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_easyTankEquipCopyVehicle", 
    "g_postProgressionVehicle", 
    "g_techTreeDP", 
    "getFragmentNationID", 
    "getFragmentType", 
    "getItemsSortKey", 
    "getOfferTokenByGift", 
    "gui", 
    "loadDossier", 
    "nations", 
    "params_helper", 
    "recruit_helper", 
    "typing"
  ]
}

### gui.shared.tooltips.contexts.ACHIEVEMENT_BLOCK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### gui.shared.tooltips.contexts.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.shared.tooltips.contexts.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.shared.tooltips.contexts.ArmorInspectorContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.ArmorInspectorContext.buildItem

- Kind: method
- Signature: (self, intCD, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ArmorInspectorContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ArmorInspectorContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ArmorInspectorContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ArmorInspectorContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ArmorInspectorContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.AwardBattleBoosterContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.InventoryBattleBoosterContext"
  ]
}

### gui.shared.tooltips.contexts.AwardBattleBoosterContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.AwardBattleBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.AwardBattleBoosterContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.AwardBattleBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.AwardContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getParams", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.DefaultContext"
  ]
}

### gui.shared.tooltips.contexts.AwardContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "intCD", 
      "tmanCrewLevel", 
      "rentExpiryTime", 
      "rentBattles", 
      "rentWins", 
      "rentSeason", 
      "rentCycle", 
      "isSeniority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.AwardContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.AwardContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.AwardContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.AwardContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.AwardContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BadgeContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BadgeContext__itemsCache", 
    "buildItem", 
    "getParamsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.BadgeContext.buildItem

- Kind: method
- Signature: (self, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BadgeContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BadgeContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BadgeContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BadgeParamsConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.BaseHangarParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.BaseHangarParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BaseHangarParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.BaseHangarParamContext.getBonusExtractor

- Kind: method
- Signature: (self, vehicle, bonuses, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BaseHangarParamContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonuses", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BaseHangarParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BaseHangarParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BattleBoosterContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.BattleBoosterContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattleBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BattleBoosterContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattleBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BattleConsumableContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleConsumableContext__itemsCache", 
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.FortificationContext"
  ]
}

### gui.shared.tooltips.contexts.BattleConsumableContext.buildItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattleConsumableContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BattlePassGiftTokenContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattlePassGiftTokenContext__battlePassController", 
    "_BattlePassGiftTokenContext__hasOffer", 
    "_BattlePassGiftTokenContext__offersProvider", 
    "buildItem", 
    "getParams"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.BattlePassGiftTokenContext.buildItem

- Kind: method
- Signature: (self, tokenID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattlePassGiftTokenContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.BattlePassGiftTokenContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattlePassGiftTokenContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BattleResultContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattleResultContext__itemsCache", 
    "buildItem", 
    "getParamsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ProfileContext"
  ]
}

### gui.shared.tooltips.contexts.BattleResultContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattleResultContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "block", 
      "name", 
      "value", 
      "customData", 
      "vehicleLevel", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BattleResultContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattleResultContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BattleResultContext"
  ]
}

### gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "block", 
      "name", 
      "value", 
      "customData", 
      "vehicleLevel", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BattleResultMarksOnGunContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BattleResultContext"
  ]
}

### gui.shared.tooltips.contexts.BattleResultMarksOnGunContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BattleResultMarksOnGunContext", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "block", 
      "name", 
      "value", 
      "customData", 
      "vehicleLevel", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BlueprintContext__itemsCache", 
    "buildItem", 
    "getAllianceNationFragmentsData", 
    "getBlueprintLayout", 
    "getDiscountValues", 
    "getFragmentConvertData", 
    "getFragmentData", 
    "getFragmentDiscounts", 
    "getUniversalCount", 
    "getVehicleBlueprintData"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.BlueprintContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cd"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext.getAllianceNationFragmentsData

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1029, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext.getBlueprintLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext.getDiscountValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext.getFragmentConvertData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext.getFragmentData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fragmentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext.getFragmentDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext.getUniversalCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintContext.getVehicleBlueprintData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BlueprintContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### gui.shared.tooltips.contexts.BoosterContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BoosterInfoContext"
  ]
}

### gui.shared.tooltips.contexts.BoosterContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BoosterInfoContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_goodiesCache", 
    "buildItem", 
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.BoosterInfoContext.buildItem

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BoosterInfoContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BoosterInfoContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.BoosterInfoContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.BoosterStatsConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "activateInfo", 
    "activeState", 
    "buyPrice", 
    "dueDate", 
    "effectTime", 
    "inventoryCount", 
    "quests"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.CarouselContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.InventoryContext"
  ]
}

### gui.shared.tooltips.contexts.CarouselContext.buildItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.CarouselContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.CarouselContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.CarouselContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.CarouselContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.CarouselContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ClanProfileFortBuildingContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.ClanReserveContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BoosterInfoContext"
  ]
}

### gui.shared.tooltips.contexts.ClanReserveContext.buildItem

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ClanReserveContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boosterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ClanReserveContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ClanReserveContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.CmpModulesWithVehicleContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.VehCmpModulesContext"
  ]
}

### gui.shared.tooltips.contexts.CmpModulesWithVehicleContext.buildItem

- Kind: method
- Signature: (self, intCD, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.CmpModulesWithVehicleContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.CmpParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarParamContext"
  ]
}

### gui.shared.tooltips.contexts.CmpParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.CmpParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.CmpParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.CmpParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ContactContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.CrewBookContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.CrewBookContext.buildItem

- Kind: method
- Signature: (self, bookCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.CrewBookContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bookCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.CrewSkinContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.CrewSkinContext.buildItem

- Kind: method
- Signature: (self, skinID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.CrewSkinContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skinID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.CyberSportUnitContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.DefaultContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.DefaultContext.buildItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.DefaultContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.DefaultContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.DefaultContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.DefaultContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.DefaultContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.DefaultContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.DefaultContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.DemountKitContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_goodiesCache", 
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.DemountKitContext.buildItem

- Kind: method
- Signature: (self, demountKitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.DemountKitContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "demountKitID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.DogTagInfoContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.EasyTankEquipParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarParamContext"
  ]
}

### gui.shared.tooltips.contexts.EasyTankEquipParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.EasyTankEquipParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.EasyTankEquipParamContext.getBonusExtractor

- Kind: method
- Signature: (self, vehicle, bonuses, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.EasyTankEquipParamContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonuses", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.EasyTankEquipParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.EasyTankEquipParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EmptyOptDeviceSlotContext__getVehicle", 
    "buildItem", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext._EmptyOptDeviceSlotContext__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIdx", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ExtendedAwardContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem", 
    "getParams", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.AwardContext"
  ]
}

### gui.shared.tooltips.contexts.ExtendedAwardContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ExtendedAwardContext", 
  "signature_details": {
    "arg_count": 12, 
    "argument_names": [
      "self", 
      "intCD", 
      "tmanCrewLevel", 
      "rentExpiryTime", 
      "rentBattles", 
      "rentWins", 
      "rentSeason", 
      "rentCycle", 
      "isSeniority", 
      "showCrew", 
      "showVehicleSlot", 
      "allModulesAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "False", 
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ExtendedAwardContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ExtendedAwardContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ExtendedAwardContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ExtendedAwardContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ExtendedAwardContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ExtendedAwardContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.FinalStatisticContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.FortPopoverDefResProgressContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.FortificationContext"
  ]
}

### gui.shared.tooltips.contexts.FortificationContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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

### gui.shared.tooltips.contexts.HangarCardContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.HangarCardContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarCardContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarCardContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarCardContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarCarouselContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_HangarCarouselContext__applyRankedStatsConfiguration", 
    "_HangarCarouselContext__hangarGuiCtrl", 
    "_HangarCarouselContext__rankedController", 
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.CarouselContext"
  ]
}

### gui.shared.tooltips.contexts.HangarCarouselContext._HangarCarouselContext__applyRankedStatsConfiguration

- Kind: method
- Signature: (self, item, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarCarouselContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarCarouselContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarCarouselContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration", 
    "getVehicle", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.HangarContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarContext", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotIdx", 
      "historicalBattleID", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarContext.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BaseHangarParamContext"
  ]
}

### gui.shared.tooltips.contexts.HangarParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.HangarParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarServerStatusContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.HangarSlotContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.HangarSlotContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarSlotContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarSlotContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.HangarSlotContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.HangarTutorialContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.tooltips.contexts.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

### gui.shared.tooltips.contexts.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

### gui.shared.tooltips.contexts.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

### gui.shared.tooltips.contexts.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

### gui.shared.tooltips.contexts.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IEventsCache"
}

### gui.shared.tooltips.contexts.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.shared.tooltips.contexts.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.tooltips.contexts.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IHangarGuiController"
}

### gui.shared.tooltips.contexts.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IHangarGuiController"
}

### gui.shared.tooltips.contexts.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IHangarGuiController"
}

### gui.shared.tooltips.contexts.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.shared.tooltips.contexts.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IItemsCache"
}

### gui.shared.tooltips.contexts.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IItemsCache"
}

### gui.shared.tooltips.contexts.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IItemsCache"
}

### gui.shared.tooltips.contexts.ILoadoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.tooltips.contexts.ILoadoutController.clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ILoadoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ILoadoutController.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.ILoadoutController"
}

### gui.shared.tooltips.contexts.ILoadoutController.setInteractor

- Kind: method
- Signature: (self, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ILoadoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider"
}

### gui.shared.tooltips.contexts.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.shared.tooltips.contexts.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.InventoryBattleBoosterContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BattleBoosterContext"
  ]
}

### gui.shared.tooltips.contexts.InventoryBattleBoosterContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.InventoryBattleBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.InventoryBattleBoosterContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.InventoryBattleBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.InventoryContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.InventoryContext.buildItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.InventoryContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.InventoryContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.InventoryContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.InventoryContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.InventoryContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ModuleContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.TechTreeContext"
  ]
}

### gui.shared.tooltips.contexts.ModuleContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ModuleContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ModuleInfoContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration", 
    "itemsCache", 
    "itemsFactory"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.ModuleInfoContext.buildItem

- Kind: method
- Signature: (self, intCD, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ModuleInfoContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "vehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ModuleInfoContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ModuleInfoContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ModuleInfoContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ModuleInfoContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ModuleInfoContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ModuleInfoContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.NationChangeHangarContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_NationChangeHangarContext__layoutIDx", 
    "buildItem", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.NationChangeHangarContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.NationChangeHangarContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehCD", 
      "intCD", 
      "layoutIDx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.NationChangeHangarContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.NationChangeHangarContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.NotRecruitedTankmanContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.NotRecruitedTankmanContext.buildItem

- Kind: method
- Signature: (self, recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.NotRecruitedTankmanContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recruitID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.shared.tooltips.contexts.ParamTooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CUSTOM_SIMPLE", 
    "PM3_POINTS", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.tooltips.contexts.ParamsConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "arenaType", 
    "checkAchievementExistence", 
    "colorless", 
    "crew", 
    "devices", 
    "dossier", 
    "dossierType", 
    "eqs", 
    "externalCrewParam", 
    "historicalBattleID", 
    "isCurrentUserDossier", 
    "params", 
    "showBasic", 
    "showBasicIsUsedinCalculations", 
    "showNormalizationAngle", 
    "showPenetrationLoss", 
    "showReboundAngle", 
    "showScreensArmorMultiplier", 
    "simplifiedOnly", 
    "vehicle", 
    "vehicleLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.PersonalMissionCampaignContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_eventsCache", 
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.PersonalMissionCampaignContext.buildItem

- Kind: method
- Signature: (self, campaignID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionCampaignContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "campaignID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PersonalMissionContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.QuestContext"
  ]
}

### gui.shared.tooltips.contexts.PersonalMissionContext.buildItem

- Kind: method
- Signature: (self, eventID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.PersonalMissionOperationContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_eventsCache", 
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.PersonalMissionOperationContext.buildItem

- Kind: method
- Signature: (self, tileID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionOperationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tileID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getParams"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getParams"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PostProgressionParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.TankSetupParamContext"
  ]
}

### gui.shared.tooltips.contexts.PostProgressionParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PostProgressionParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.PostProgressionParamContext.getBonusExtractor

- Kind: method
- Signature: (self, vehicle, bonuses, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PostProgressionParamContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonuses", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PostProgressionParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PostProgressionParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PotapovQuestsChainContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.PotapovQuestsChainContext.buildItem

- Kind: method
- Signature: (self, tileID, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PotapovQuestsChainContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tileID", 
      "chainID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PreviewContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVehicle"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.PreviewContext.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PreviewContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.PreviewParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarParamContext"
  ]
}

### gui.shared.tooltips.contexts.PreviewParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PreviewParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.PreviewParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.PreviewParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ProfileContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.ProfileContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ProfileContext", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "dossierType", 
      "dossierCompDescr", 
      "block", 
      "name", 
      "isRare", 
      "isUserDossier", 
      "vehicleLevel", 
      "arenaType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "0", 
      "1"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ProfileContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ProfileContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.QuestContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "eventsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.QuestContext.buildItem

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.QuestContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.QuestsBoosterContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BoosterInfoContext"
  ]
}

### gui.shared.tooltips.contexts.QuestsBoosterContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.QuestsBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.RankedRankContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "rankedController"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.RankedRankContext.buildItem

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.RankedRankContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ReferralProgramBadgeContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getParamsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BadgeContext"
  ]
}

### gui.shared.tooltips.contexts.ReferralProgramBadgeContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ReferralProgramBadgeContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ReserveContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.ReserveContext.buildItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ReserveContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.SeniorityAwardContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ExtendedAwardContext"
  ]
}

### gui.shared.tooltips.contexts.SessionStatsContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.SessionStatsContext.buildItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.SessionStatsContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.SettingsMinimapContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.ShopAchievementContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BattleResultContext"
  ]
}

### gui.shared.tooltips.contexts.ShopAchievementContext.buildItem

- Kind: method
- Signature: (self, aID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ShopAchievementContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1203, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ShopBattleBoosterContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.AwardBattleBoosterContext"
  ]
}

### gui.shared.tooltips.contexts.ShopBattleBoosterContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ShopBattleBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ShopBoosterContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BoosterInfoContext"
  ]
}

### gui.shared.tooltips.contexts.ShopBoosterContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ShopBoosterContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ShopContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.AwardContext"
  ]
}

### gui.shared.tooltips.contexts.ShopContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ShopContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ShopCustomizationContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.TechCustomizationContext"
  ]
}

### gui.shared.tooltips.contexts.ShopCustomizationContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ShopCustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.SquadRestrictionContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.StatsConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "buyPrice", 
    "dailyXP", 
    "futureRentals", 
    "inventoryCount", 
    "isAwardWindow", 
    "isStaticInfoOnly", 
    "minRentPrice", 
    "node", 
    "rentals", 
    "restorePrice", 
    "sellPrice", 
    "showBonus", 
    "showCompatibles", 
    "showEarnCrystals", 
    "showFreeXpReserve", 
    "showRankedBonusBattle", 
    "slotIdx", 
    "unlockPrice", 
    "vehicle", 
    "vehiclesCount", 
    "withSlots", 
    "xp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.StatusConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "battleRoyale", 
    "checkBuying", 
    "checkNotSuitable", 
    "eqSetupIDx", 
    "eqs", 
    "isAwardWindow", 
    "isCompare", 
    "isResearchPage", 
    "node", 
    "showCustomStates", 
    "slotIdx", 
    "useWhiteBg", 
    "vehicle", 
    "withSlots"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.TOOLTIP_COMPONENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BADGE", 
    "BATTLE_PASS", 
    "BLUEPRINT", 
    "BOOSTER", 
    "CAROUSEL", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CREW", 
    "CREW_BOOK", 
    "CUSTOMIZATION", 
    "CYBER_SPORT_UNIT", 
    "DEMOUNT_KIT", 
    "EPIC_BATTLE", 
    "FINAL_STATISTIC", 
    "FORTIFICATIONS", 
    "FULL_STATS", 
    "HANGAR", 
    "HANGAR_TUTORIAL", 
    "INVENTORY", 
    "MENTOR_LICENSE", 
    "MODULE_INFO", 
    "PERSONAL_CASE", 
    "PROFILE", 
    "PROFILE_VEHICLE", 
    "RANK", 
    "RECERTIFICATION_FORM", 
    "RESEARCH", 
    "RESERVE", 
    "SESSION_STATS", 
    "SETTINGS", 
    "SHOP", 
    "TECH_CUSTOMIZATION", 
    "TECH_MAIN", 
    "TRADE_IN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.tooltips.contexts.TankSetupParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_TankSetupParamContext__getItem", 
    "_TankSetupParamContext__loadoutController", 
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarParamContext"
  ]
}

### gui.shared.tooltips.contexts.TankSetupParamContext._TankSetupParamContext__getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TankSetupParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TankSetupParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TankSetupParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.TankSetupParamContext.getBonusExtractor

- Kind: method
- Signature: (self, vehicle, bonuses, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TankSetupParamContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonuses", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TankSetupParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TankSetupParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TankmanHangarContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.TankmanHangarContext.buildItem

- Kind: method
- Signature: (self, invID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TankmanHangarContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechCustomizationContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getParams", 
    "getStatsConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.TechCustomizationContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechCustomizationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechCustomizationContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechCustomizationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechMainContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.TechMainContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechMainContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "compact", 
      "slotIdx", 
      "eqs", 
      "vehicle", 
      "parentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechMainContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechMainContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechMainContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechMainContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechTreeContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.DefaultContext"
  ]
}

### gui.shared.tooltips.contexts.TechTreeContext.buildItem

- Kind: method
- Signature: (self, node, parentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechTreeContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "parentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechTreeContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechTreeContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechTreeContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechTreeContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.TechTreeContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.TechTreeContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ToolTipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "buildItem", 
    "fieldsToExclude", 
    "getComponent", 
    "getParams", 
    "getParamsConfiguration", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.contexts.ToolTipContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ToolTipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.ToolTipContext.fieldsToExclude

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.contexts.ToolTipContext"
}

### gui.shared.tooltips.contexts.ToolTipContext.getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ToolTipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ToolTipContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ToolTipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ToolTipContext.getParamsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ToolTipContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ToolTipContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ToolTipContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.ToolTipContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.ToolTipContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpConfigurationContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration", 
    "getStatusConfiguration", 
    "getVehicle"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarContext"
  ]
}

### gui.shared.tooltips.contexts.VehCmpConfigurationContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationContext", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotIdx", 
      "historicalBattleID", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpConfigurationContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpConfigurationContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpConfigurationContext.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.VehCmpConfigurationContext"
  ]
}

### gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpModulesContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "buildItem", 
    "getStatsConfiguration", 
    "getStatusConfiguration"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.TechTreeContext"
  ]
}

### gui.shared.tooltips.contexts.VehCmpModulesContext.buildItem

- Kind: method
- Signature: (self, node, parentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpModulesContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "parentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpModulesContext.getStatsConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpModulesContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehCmpModulesContext.getStatusConfiguration

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehCmpModulesContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehicleAnnouncementContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.VehicleAnnouncementContext.buildItem

- Kind: method
- Signature: (self, node, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehicleAnnouncementContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "node"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.VehicleEliteBonusContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.VehicleEliteBonusContext.buildItem

- Kind: method
- Signature: (self, bonusId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehicleEliteBonusContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildItem"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ToolTipContext"
  ]
}

### gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 1249, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts.WinbackDiscountContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildItem", 
    "getParams"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.ExtendedAwardContext"
  ]
}

### gui.shared.tooltips.contexts.WinbackDiscountContext.buildItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.WinbackDiscountContext", 
  "signature_details": {
    "arg_count": 16, 
    "argument_names": [
      "self", 
      "intCD", 
      "tmanCrewLevel", 
      "rentExpiryTime", 
      "rentBattles", 
      "rentWins", 
      "rentSeason", 
      "rentCycle", 
      "isSeniority", 
      "showCrew", 
      "showVehicleSlot", 
      "allModulesAvailable", 
      "blueprintsFragmentsCount", 
      "customPrice", 
      "hideStatus", 
      "showDiscount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      "False", 
      "False", 
      "False", 
      "False", 
      "0", 
      "", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.WinbackDiscountContext.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts.WinbackDiscountContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts._CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 193, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### gui.shared.tooltips.contexts._CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts._CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts._CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts._CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts._CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.tooltips.contexts._CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.contexts._CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts._getCmpInitialVehicle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts._getCmpVehicle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/contexts.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.shared.tooltips.contexts.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.shared.tooltips.contexts.getFragmentNationID

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.getFragmentType

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ifragmentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.getItemsSortKey

- Kind: function
- Signature: (rewardTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.getOfferTokenByGift

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.contexts.loadDossier

- Kind: function
- Signature: (dumpData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dumpData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.tooltips.contexts.ArmorInspectorContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ArmorInspectorContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ArmorInspectorContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ArmorInspectorContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ArmorInspectorContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ArmorInspectorContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ArmorInspectorContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.AwardBattleBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.AwardBattleBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardBattleBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.AwardBattleBoosterContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardBattleBoosterContext — INHERITS → gui.shared.tooltips.contexts.InventoryBattleBoosterContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.AwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.AwardContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.AwardContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.AwardContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.AwardContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.AwardContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.AwardContext — INHERITS → gui.shared.tooltips.contexts.DefaultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BadgeContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BadgeContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BadgeContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BadgeContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BadgeContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BadgeParamsConfiguration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.BaseHangarParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BaseHangarParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BaseHangarParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BaseHangarParamContext.getBonusExtractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.BaseHangarParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BaseHangarParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.BaseHangarParamContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattleBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattleBoosterContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleBoosterContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleConsumableContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattleConsumableContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleConsumableContext — INHERITS → gui.shared.tooltips.contexts.FortificationContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattlePassGiftTokenContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattlePassGiftTokenContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattlePassGiftTokenContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattlePassGiftTokenContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattlePassGiftTokenContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleResultContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattleResultContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleResultContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattleResultContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleResultContext — INHERITS → gui.shared.tooltips.contexts.ProfileContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleResultMarkOfMasteryContext — INHERITS → gui.shared.tooltips.contexts.BattleResultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BattleResultMarksOnGunContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BattleResultMarksOnGunContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BattleResultMarksOnGunContext — INHERITS → gui.shared.tooltips.contexts.BattleResultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.getAllianceNationFragmentsData (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.getBlueprintLayout (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.getDiscountValues (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.getFragmentConvertData (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.getFragmentData (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.getFragmentDiscounts (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.getUniversalCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BlueprintContext.getVehicleBlueprintData (Runtime class dictionary)
- gui.shared.tooltips.contexts.BlueprintContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BoosterContext — INHERITS → gui.shared.tooltips.contexts.BoosterInfoContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BoosterInfoContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BoosterInfoContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.BoosterInfoContext — DECLARES_METHOD → gui.shared.tooltips.contexts.BoosterInfoContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.BoosterInfoContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.BoosterStatsConfiguration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.CarouselContext — DECLARES_METHOD → gui.shared.tooltips.contexts.CarouselContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.CarouselContext — DECLARES_METHOD → gui.shared.tooltips.contexts.CarouselContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.CarouselContext — DECLARES_METHOD → gui.shared.tooltips.contexts.CarouselContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.CarouselContext — INHERITS → gui.shared.tooltips.contexts.InventoryContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ClanProfileFortBuildingContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ClanReserveContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ClanReserveContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ClanReserveContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ClanReserveContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ClanReserveContext — INHERITS → gui.shared.tooltips.contexts.BoosterInfoContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CmpModulesWithVehicleContext — DECLARES_METHOD → gui.shared.tooltips.contexts.CmpModulesWithVehicleContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.CmpModulesWithVehicleContext — INHERITS → gui.shared.tooltips.contexts.VehCmpModulesContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CmpParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.CmpParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.CmpParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.CmpParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.CmpParamContext — INHERITS → gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ContactContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CrewBookContext — DECLARES_METHOD → gui.shared.tooltips.contexts.CrewBookContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.CrewBookContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CrewSkinContext — DECLARES_METHOD → gui.shared.tooltips.contexts.CrewSkinContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.CrewSkinContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.CyberSportUnitContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.DefaultContext — DECLARES_METHOD → gui.shared.tooltips.contexts.DefaultContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.DefaultContext — DECLARES_METHOD → gui.shared.tooltips.contexts.DefaultContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.DefaultContext — DECLARES_METHOD → gui.shared.tooltips.contexts.DefaultContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.DefaultContext — DECLARES_METHOD → gui.shared.tooltips.contexts.DefaultContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.DefaultContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.DemountKitContext — DECLARES_METHOD → gui.shared.tooltips.contexts.DemountKitContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.DemountKitContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.DogTagInfoContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.EasyTankEquipParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.EasyTankEquipParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.EasyTankEquipParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.EasyTankEquipParamContext.getBonusExtractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.EasyTankEquipParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.EasyTankEquipParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.EasyTankEquipParamContext — INHERITS → gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext — DECLARES_METHOD → gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext._EmptyOptDeviceSlotContext__getVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext — DECLARES_METHOD → gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext — DECLARES_METHOD → gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.EmptyOptDeviceSlotContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ExtendedAwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ExtendedAwardContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ExtendedAwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ExtendedAwardContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.ExtendedAwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ExtendedAwardContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ExtendedAwardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ExtendedAwardContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ExtendedAwardContext — INHERITS → gui.shared.tooltips.contexts.AwardContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.FinalStatisticContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.FortPopoverDefResProgressContext — INHERITS → gui.shared.tooltips.contexts.FortificationContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.FortificationContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarCardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarCardContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarCardContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarCardContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarCardContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarCarouselContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarCarouselContext._HangarCarouselContext__applyRankedStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarCarouselContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarCarouselContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarCarouselContext — INHERITS → gui.shared.tooltips.contexts.CarouselContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarContext.getVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarParamContext — INHERITS → gui.shared.tooltips.contexts.BaseHangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarServerStatusContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarSlotContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarSlotContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarSlotContext — DECLARES_METHOD → gui.shared.tooltips.contexts.HangarSlotContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.HangarSlotContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.HangarTutorialContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getState (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isActive (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isBought (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isPaused (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isVisible (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — DECLARES_METHOD → gui.shared.tooltips.contexts.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.shared.tooltips.contexts.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.clear (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.init (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.start (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.stop (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IEventsCache.update (Runtime class dictionary)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.contexts.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.clear (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.fini (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IGoodiesCache.init (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — DECLARES_METHOD → gui.shared.tooltips.contexts.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.tooltips.contexts.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.IHangarGuiController — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.shared.tooltips.contexts.IHangarGuiController — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.shared.tooltips.contexts.IHangarGuiController — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IHangarGuiController.sfController (Runtime property descriptor)
- gui.shared.tooltips.contexts.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.contexts.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.contexts.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.contexts.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.contexts.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.contexts.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.contexts.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.contexts.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.contexts.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.contexts.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.contexts.ILoadoutController — DECLARES_METHOD → gui.shared.tooltips.contexts.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.ILoadoutController — DECLARES_METHOD → gui.shared.tooltips.contexts.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.ILoadoutController — DECLARES_PROPERTY → gui.shared.tooltips.contexts.ILoadoutController.interactor (Runtime property descriptor)
- gui.shared.tooltips.contexts.ILoadoutController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.fini (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.init (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.start (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.stop (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_METHOD → gui.shared.tooltips.contexts.IOffersDataProvider.update (Runtime class dictionary)
- gui.shared.tooltips.contexts.IOffersDataProvider — DECLARES_PROPERTY → gui.shared.tooltips.contexts.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.shared.tooltips.contexts.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — DECLARES_METHOD → gui.shared.tooltips.contexts.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.shared.tooltips.contexts.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.tooltips.contexts.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.shared.tooltips.contexts.InventoryBattleBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.InventoryBattleBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryBattleBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.InventoryBattleBoosterContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryBattleBoosterContext — INHERITS → gui.shared.tooltips.contexts.BattleBoosterContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.InventoryContext — DECLARES_METHOD → gui.shared.tooltips.contexts.InventoryContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryContext — DECLARES_METHOD → gui.shared.tooltips.contexts.InventoryContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryContext — DECLARES_METHOD → gui.shared.tooltips.contexts.InventoryContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.InventoryContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ModuleContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ModuleContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleContext — INHERITS → gui.shared.tooltips.contexts.TechTreeContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ModuleInfoContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ModuleInfoContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleInfoContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ModuleInfoContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleInfoContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ModuleInfoContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleInfoContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ModuleInfoContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ModuleInfoContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.NationChangeHangarContext — DECLARES_METHOD → gui.shared.tooltips.contexts.NationChangeHangarContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.NationChangeHangarContext — DECLARES_METHOD → gui.shared.tooltips.contexts.NationChangeHangarContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.NationChangeHangarContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.NotRecruitedTankmanContext — DECLARES_METHOD → gui.shared.tooltips.contexts.NotRecruitedTankmanContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.NotRecruitedTankmanContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.shared.tooltips.contexts.ParamTooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.contexts.ParamsConfiguration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionCampaignContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PersonalMissionCampaignContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionCampaignContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PersonalMissionContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionContext — INHERITS → gui.shared.tooltips.contexts.QuestContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionOperationContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PersonalMissionOperationContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionOperationContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionOperationDisabledTooltipContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.PersonalMissionsPointsTooltipContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PostProgressionParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PostProgressionParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PostProgressionParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PostProgressionParamContext.getBonusExtractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.PostProgressionParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PostProgressionParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.PostProgressionParamContext — INHERITS → gui.shared.tooltips.contexts.TankSetupParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PotapovQuestsChainContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PotapovQuestsChainContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PotapovQuestsChainContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PreviewContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PreviewContext.getVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.PreviewContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.PreviewParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PreviewParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.PreviewParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.PreviewParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.PreviewParamContext — INHERITS → gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ProfileContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ProfileContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ProfileContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ProfileContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ProfileContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.QuestContext — DECLARES_METHOD → gui.shared.tooltips.contexts.QuestContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.QuestContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.QuestsBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.QuestsBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.QuestsBoosterContext — INHERITS → gui.shared.tooltips.contexts.BoosterInfoContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.RankedRankContext — DECLARES_METHOD → gui.shared.tooltips.contexts.RankedRankContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.RankedRankContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ReferralProgramBadgeContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ReferralProgramBadgeContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ReferralProgramBadgeContext — INHERITS → gui.shared.tooltips.contexts.BadgeContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ReserveContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ReserveContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ReserveContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.SeniorityAwardContext — INHERITS → gui.shared.tooltips.contexts.ExtendedAwardContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.SessionStatsContext — DECLARES_METHOD → gui.shared.tooltips.contexts.SessionStatsContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.SessionStatsContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.SettingsMinimapContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopAchievementContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ShopAchievementContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopAchievementContext — INHERITS → gui.shared.tooltips.contexts.BattleResultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopBattleBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ShopBattleBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopBattleBoosterContext — INHERITS → gui.shared.tooltips.contexts.AwardBattleBoosterContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopBoosterContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ShopBoosterContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopBoosterContext — INHERITS → gui.shared.tooltips.contexts.BoosterInfoContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ShopContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopContext — INHERITS → gui.shared.tooltips.contexts.AwardContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ShopCustomizationContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ShopCustomizationContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ShopCustomizationContext — INHERITS → gui.shared.tooltips.contexts.TechCustomizationContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.SquadRestrictionContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.StatsConfiguration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.StatusConfiguration — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.TOOLTIP_COMPONENT — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.contexts.TankSetupParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TankSetupParamContext._TankSetupParamContext__getItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankSetupParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TankSetupParamContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankSetupParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TankSetupParamContext.getBonusExtractor (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankSetupParamContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TankSetupParamContext.getComparator (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankSetupParamContext — INHERITS → gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TankmanHangarContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TankmanHangarContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TankmanHangarContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TechCustomizationContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechCustomizationContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechCustomizationContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechCustomizationContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechCustomizationContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TechMainContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechMainContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechMainContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechMainContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechMainContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechMainContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechMainContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.TechTreeContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechTreeContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechTreeContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechTreeContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechTreeContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechTreeContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechTreeContext — DECLARES_METHOD → gui.shared.tooltips.contexts.TechTreeContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.TechTreeContext — INHERITS → gui.shared.tooltips.contexts.DefaultContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.ToolTipContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ToolTipContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ToolTipContext.getComponent (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ToolTipContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ToolTipContext.getParamsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ToolTipContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext — DECLARES_METHOD → gui.shared.tooltips.contexts.ToolTipContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.ToolTipContext — DECLARES_PROPERTY → gui.shared.tooltips.contexts.ToolTipContext.fieldsToExclude (Runtime property descriptor)
- gui.shared.tooltips.contexts.ToolTipContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpConfigurationContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpConfigurationContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpConfigurationContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpConfigurationContext.getVehicle (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationContext — INHERITS → gui.shared.tooltips.contexts.HangarContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpConfigurationSlotContext — INHERITS → gui.shared.tooltips.contexts.VehCmpConfigurationContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehCmpModulesContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpModulesContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpModulesContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpModulesContext.getStatsConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpModulesContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehCmpModulesContext.getStatusConfiguration (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehCmpModulesContext — INHERITS → gui.shared.tooltips.contexts.TechTreeContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehicleAnnouncementContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehicleAnnouncementContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehicleAnnouncementContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehicleEliteBonusContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehicleEliteBonusContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehicleEliteBonusContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext — DECLARES_METHOD → gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.VehicleHistoricalReferenceContext — INHERITS → gui.shared.tooltips.contexts.ToolTipContext (Runtime class __bases__)
- gui.shared.tooltips.contexts.WinbackDiscountContext — DECLARES_METHOD → gui.shared.tooltips.contexts.WinbackDiscountContext.buildItem (Runtime class dictionary)
- gui.shared.tooltips.contexts.WinbackDiscountContext — DECLARES_METHOD → gui.shared.tooltips.contexts.WinbackDiscountContext.getParams (Runtime class dictionary)
- gui.shared.tooltips.contexts.WinbackDiscountContext — INHERITS → gui.shared.tooltips.contexts.ExtendedAwardContext (Runtime class __bases__)
- gui.shared.tooltips.contexts._CAPS — DECLARES_METHOD → gui.shared.tooltips.contexts._CAPS.check (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS — DECLARES_METHOD → gui.shared.tooltips.contexts._CAPS.checkAll (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS — DECLARES_METHOD → gui.shared.tooltips.contexts._CAPS.checkAny (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS — DECLARES_METHOD → gui.shared.tooltips.contexts._CAPS.get (Runtime class dictionary)
- gui.shared.tooltips.contexts._CAPS — DECLARES_METHOD → gui.shared.tooltips.contexts._CAPS.init (Runtime class dictionary)
- gui.shared.tooltips.contexts — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.shared.tooltips.contexts — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.shared.tooltips.contexts — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.shared.tooltips.contexts — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → gui (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → gui.shared.gui_items.dossier.factories (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → gui.shared.items_parameters.bonus_helper (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → nations (Runtime module namespace reference)
- gui.shared.tooltips.contexts — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:51Z | runtime_introspection | Read-only REPL inventory: 568 symbols and 567 relationships.
