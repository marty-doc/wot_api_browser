# gui.shared.missions.packers.bonus runtime API

- Module: gui.shared.missions.packers.bonus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:28Z
- Symbols: 479
- Resources: 0

## Runtime symbols

### gui.shared.missions.packers.bonus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 113, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AsyncBonusUIPacker", 
    "AttachmentsSetTokenBonus", 
    "AttachmentsSetTokenBonusPacker", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseBonusUIPacker", 
    "BattlePassPointsBonusPacker", 
    "BlueprintBonusModel", 
    "BlueprintBonusUIPacker", 
    "BonusModel", 
    "BonusUIPacker", 
    "COMPLEX_TOKEN", 
    "CREW_BONUS_X3_TOKEN", 
    "CrewBookBonusUIPacker", 
    "CrewSkinBonusUIPacker", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "DOSSIER_ACHIEVEMENT_POSTFIX", 
    "DOSSIER_BADGE_ICON_PREFIX", 
    "DOSSIER_BADGE_POSTFIX", 
    "DailyMissionsVehiclesBonusUIPacker", 
    "DogTagComponentsUIPacker", 
    "DossierBonusUIPacker", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "EXCHANGE_RATE_TOKEN", 
    "ExcludedMapsBonusPacker", 
    "ExclusiveVehicleBonusPacker", 
    "ExtendedBlueprintBonusUIPacker", 
    "GOLD_MISSION", 
    "GoodiesBonusUIPacker", 
    "GroupsBonusUIPacker", 
    "ICollectionsSystemController", 
    "IEventsCache", 
    "IconBonusModel", 
    "ItemBonusModel", 
    "ItemBonusUIPacker", 
    "ItemsBonusFormatter", 
    "PM_POINTS_TOKEN", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "SimpleBonusUIPacker", 
    "Style", 
    "TOKEN_SIZES", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "TankmenBonusUIPacker", 
    "TmanTemplateBonusPacker", 
    "TmanTemplateTokensBonus", 
    "TokenBonusFormatter", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TokenComplex", 
    "TooltipData", 
    "UndefinedAmountBonusPacker", 
    "VEHICLE_RENT_ICON_POSTFIX", 
    "VehiclesBonusUIPacker", 
    "WEEKLY_REWARDS_ORDER", 
    "WeeklyMissionPremiumDaysPacker", 
    "WoTPlusBonusPacker", 
    "YEAR_POINTS_TOKEN", 
    "_bonusSortKey", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "collectBonusPackers", 
    "constants", 
    "createTooltipData", 
    "dependency", 
    "dogTagComposer", 
    "first", 
    "formatCountLabel", 
    "g_collectionsRelatedItems", 
    "getDailyMissionsBonusPacker", 
    "getDailyMissionsMapping", 
    "getDefaultBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getLocalizedBonusName", 
    "getPersonalMissionsBonusPacker", 
    "getRecruitInfo", 
    "getWeeklyMissionsBonusPacker", 
    "getWeeklyMissionsMapping", 
    "i18n", 
    "isPMPoints", 
    "iteritems", 
    "iterkeys", 
    "localizedFullName", 
    "logging", 
    "lzip", 
    "makeTooltip", 
    "packMissionsBonusModelAndTooltipData", 
    "parseAttachmentsSetToken", 
    "parseComplexToken", 
    "range", 
    "time_utils", 
    "typing", 
    "viewitems", 
    "viewkeys", 
    "viewvalues", 
    "weeklyBonusSortKey", 
    "zip"
  ]
}

### gui.shared.missions.packers.bonus.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.missions.packers.bonus.AsyncBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "requestData", 
    "requestToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.AsyncBonusUIPacker.requestData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.AsyncBonusUIPacker"
}

### gui.shared.missions.packers.bonus.AsyncBonusUIPacker.requestToolTip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.AsyncBonusUIPacker"
}

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NAME", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus"
}

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ATTACHMENTS_SET_NAME_RES", 
    "_ATTACHMENTS_SET_TOOLTIP_RES", 
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

### gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker"
}

### gui.shared.missions.packers.bonus.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.missions.packers.bonus.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getToolTip", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker"
}

### gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker"
}

### gui.shared.missions.packers.bonus.BlueprintBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.shared.missions.packers.bonus.BlueprintBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusModel"
}

### gui.shared.missions.packers.bonus.BlueprintBonusModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusModel"
}

### gui.shared.missions.packers.bonus.BlueprintBonusModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusModel"
}

### gui.shared.missions.packers.bonus.BlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
}

### gui.shared.missions.packers.bonus.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.shared.missions.packers.bonus.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.getIsCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.setIsCompensation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusModel"
}

### gui.shared.missions.packers.bonus.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.bonus.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

### gui.shared.missions.packers.bonus.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

### gui.shared.missions.packers.bonus.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

### gui.shared.missions.packers.bonus.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

### gui.shared.missions.packers.bonus.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.BonusUIPacker"
}

### gui.shared.missions.packers.bonus.COMPLEX_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.CREW_BONUS_X3_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, book, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewBookBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, crewSkin, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_pack", 
    "_packCommon", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.Currency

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

### gui.shared.missions.packers.bonus.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Currency"
}

### gui.shared.missions.packers.bonus.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Currency"
}

### gui.shared.missions.packers.bonus.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Currency"
}

### gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker"
}

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.CustomizationTooltipContext"
}

### gui.shared.missions.packers.bonus.DOSSIER_ACHIEVEMENT_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.DOSSIER_BADGE_ICON_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.DOSSIER_BADGE_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_getLabel", 
    "_packTooltip", 
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getDogTagTooltip", 
    "_getToolTip", 
    "_pack", 
    "_packDogTag"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getDogTagTooltip

- Kind: method
- Signature: (cls, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

### gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._packDogTag

- Kind: method
- Signature: (cls, bonus, dogTagRecord)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DogTagComponentsUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getAchievementTooltip", 
    "_getBadgeTooltip", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packAchievements", 
    "_packBadges", 
    "_packSingleAchievement", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._getAchievementTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._packSingleAchievement

- Kind: method
- Signature: (cls, achievement, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.DossierBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
}

### gui.shared.missions.packers.bonus.EXCHANGE_RATE_FREE_XP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.EXCHANGE_RATE_GOLD_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.EXCHANGE_RATE_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.ExcludedMapsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker"
  ]
}

### gui.shared.missions.packers.bonus.ExclusiveVehicleBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker"
  ]
}

### gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GOLD_MISSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packIconBonusModel", 
    "_packMentorLicensesBonus", 
    "_packRecertificationFormsBonus", 
    "_packSingleBoosterBonus", 
    "_packSingleDemountKitBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packIconBonusModel

- Kind: method
- Signature: (cls, bonus, icon, count, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packMentorLicensesBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packRecertificationFormsBonus

- Kind: method
- Signature: (cls, bonus, form, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packSingleBoosterBonus

- Kind: method
- Signature: (cls, bonus, booster, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packSingleDemountKitBonus

- Kind: method
- Signature: (cls, bonus, demountkit, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GoodiesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GroupsBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getIcon", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.GroupsBonusUIPacker._getIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GroupsBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GroupsBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GroupsBonusUIPacker"
}

### gui.shared.missions.packers.bonus.GroupsBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.GroupsBonusUIPacker"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ICollectionsSystemController"
}

### gui.shared.missions.packers.bonus.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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

### gui.shared.missions.packers.bonus.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.IEventsCache"
}

### gui.shared.missions.packers.bonus.IconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### gui.shared.missions.packers.bonus.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IconBonusModel"
}

### gui.shared.missions.packers.bonus.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IconBonusModel"
}

### gui.shared.missions.packers.bonus.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.IconBonusModel"
}

### gui.shared.missions.packers.bonus.ItemBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getItem", 
    "getOverlayType", 
    "setItem", 
    "setOverlayType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### gui.shared.missions.packers.bonus.ItemBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusModel"
}

### gui.shared.missions.packers.bonus.ItemBonusModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusModel"
}

### gui.shared.missions.packers.bonus.ItemBonusModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusModel"
}

### gui.shared.missions.packers.bonus.ItemBonusModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusModel"
}

### gui.shared.missions.packers.bonus.ItemBonusModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusModel"
}

### gui.shared.missions.packers.bonus.ItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsSortFunction", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._itemsSortFunction

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

### gui.shared.missions.packers.bonus.ItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getItems", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._getHighlightIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._getHighlightType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._getOverlayIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter._getUserName

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.ItemsBonusFormatter.getTooltip

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.ItemsBonusFormatter"
}

### gui.shared.missions.packers.bonus.PM_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.SimpleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
}

### gui.shared.missions.packers.bonus.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
}

### gui.shared.missions.packers.bonus.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
}

### gui.shared.missions.packers.bonus.Style

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.missions.packers.bonus.Style._Style__createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.alternateItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.canBeEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.changeableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.getAdditionalOutfit

- Kind: method
- Signature: (self, level, season, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.getAlteredOutfit

- Kind: method
- Signature: (self, itemType, itemID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.getAlternateItem

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.getDependenciesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.getOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.getRentInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.getUpgradePrice

- Kind: method
- Signature: (self, currentLvl, targetLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.iconByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.iconUrlByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.is3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isEditable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isInstallableOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isItemInstallable

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isLockedOnVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isProgressionPurchasable

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isProgressionRequired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isProgressionRequiredCanBeEdited

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isProgressive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.isWithSerialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.maxProgressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.rentCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.Style.userTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.Style"
}

### gui.shared.missions.packers.bonus.TOKEN_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.missions.packers.bonus.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.shared.missions.packers.bonus.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TOOLTIPS"
}

### gui.shared.missions.packers.bonus.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getContentId", 
    "_getLabel", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, group)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TankmenBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TankmenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__getBonusImageName", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Kind: method
- Signature: (cls, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

### gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateBonusPacker"
}

### gui.shared.missions.packers.bonus.TmanTemplateTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getWrappedBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### gui.shared.missions.packers.bonus.TmanTemplateTokensBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateTokensBonus"
}

### gui.shared.missions.packers.bonus.TmanTemplateTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TmanTemplateTokensBonus"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_TokenBonusFormatter__getBRProgressionTooltip", 
    "_TokenBonusFormatter__getBonusFactorImages", 
    "_format", 
    "_formatBRComplexToken", 
    "_formatBonusLabel", 
    "_formatBonusToken", 
    "_formatComplexToken", 
    "_formatExchangeRateToken", 
    "_formatLootBoxToken", 
    "_formatPMToken", 
    "_formatResource", 
    "_getFormattedBonus", 
    "_getLootboxIcon", 
    "_getLootboxUserName", 
    "_getTokenImages", 
    "_getUserName", 
    "eventsCache", 
    "getBonusFactorTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBRComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBonusToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._formatComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._formatExchangeRateToken

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._formatLootBoxToken

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._formatPMToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._formatResource

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._getLootboxIcon

- Kind: method
- Signature: (self, lootBox, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._getLootboxUserName

- Kind: method
- Signature: (self, lootBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._getTokenImages

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusFormatter.getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusFormatter"
}

### gui.shared.missions.packers.bonus.TokenBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconBig", 
    "getIconSmall", 
    "getUserName", 
    "setIconBig", 
    "setIconSmall", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### gui.shared.missions.packers.bonus.TokenBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

### gui.shared.missions.packers.bonus.TokenBonusModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

### gui.shared.missions.packers.bonus.TokenBonusModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

### gui.shared.missions.packers.bonus.TokenBonusModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

### gui.shared.missions.packers.bonus.TokenBonusModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

### gui.shared.missions.packers.bonus.TokenBonusModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

### gui.shared.missions.packers.bonus.TokenBonusModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusModel"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
}

### gui.shared.missions.packers.bonus.TokenComplex

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TokenComplex(isDisplayable, styleID, webID)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isDisplayable", 
    "styleID", 
    "webID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.missions.packers.bonus.TokenComplex._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

### gui.shared.missions.packers.bonus.TokenComplex._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TokenComplex object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

### gui.shared.missions.packers.bonus.TokenComplex._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TokenComplex object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

### gui.shared.missions.packers.bonus.TokenComplex.isDisplayable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

### gui.shared.missions.packers.bonus.TokenComplex.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

### gui.shared.missions.packers.bonus.TokenComplex.webID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TokenComplex"
}

### gui.shared.missions.packers.bonus.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.missions.packers.bonus.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TooltipData"
}

### gui.shared.missions.packers.bonus.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TooltipData"
}

### gui.shared.missions.packers.bonus.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.TooltipData"
}

### gui.shared.missions.packers.bonus.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TooltipData"
}

### gui.shared.missions.packers.bonus.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TooltipData"
}

### gui.shared.missions.packers.bonus.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TooltipData"
}

### gui.shared.missions.packers.bonus.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TooltipData"
}

### gui.shared.missions.packers.bonus.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.TooltipData"
}

### gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.WoTPlusBonusPacker"
  ]
}

### gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker"
}

### gui.shared.missions.packers.bonus.VEHICLE_RENT_ICON_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
}

### gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ICONS_AVAILABLE", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker"
}

### gui.shared.missions.packers.bonus.WoTPlusBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.shared.missions.packers.bonus.WoTPlusBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.WoTPlusBonusPacker"
}

### gui.shared.missions.packers.bonus.WoTPlusBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.WoTPlusBonusPacker"
}

### gui.shared.missions.packers.bonus.YEAR_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.bonus._bonusSortKey

- Kind: function
- Signature: (sequence, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus._logger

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

### gui.shared.missions.packers.bonus.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.collectBonusPackers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.dogTagComposer

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.dog_tag_composer.DogTagComposerClient"
}

### gui.shared.missions.packers.bonus.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.formatCountLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getDailyMissionsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getDailyMissionsMapping

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getDefaultBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getLocalizedBonusName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getPersonalMissionsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getWeeklyMissionsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.getWeeklyMissionsMapping

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.isPMPoints

- Kind: function
- Signature: (tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.iterkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.localizedFullName

- Kind: function
- Signature: (crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.lzip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.packMissionsBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.parseAttachmentsSetToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.parseComplexToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.missions.packers.bonus.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.range"
}

### gui.shared.missions.packers.bonus.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.range"
}

### gui.shared.missions.packers.bonus.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.bonus.range"
}

### gui.shared.missions.packers.bonus.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.range"
}

### gui.shared.missions.packers.bonus.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.range"
}

### gui.shared.missions.packers.bonus.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.bonus.range"
}

### gui.shared.missions.packers.bonus.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.weeklyBonusSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.bonus.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.missions.packers.bonus.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.missions.packers.bonus.AsyncBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.AsyncBonusUIPacker.requestData (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AsyncBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.AsyncBonusUIPacker.requestToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AsyncBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus — DECLARES_METHOD → gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus.isShowInGUI (Runtime class dictionary)
- gui.shared.missions.packers.bonus.AttachmentsSetTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BlueprintBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BlueprintBonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BlueprintBonusModel.getType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BlueprintBonusModel.setType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BlueprintBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.getIndex (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.getIsCompensation (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.getLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.getName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.getProbability (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.getTooltipContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.getTooltipId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.getValue (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.setIndex (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.setIsCompensation (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.setLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.setName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.setProbability (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.setTooltipContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.setTooltipId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusModel.setValue (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.BonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.BonusUIPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewBookBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewBookBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CrewSkinBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.Currency — DECLARES_METHOD → gui.shared.missions.packers.bonus.Currency.convertExternal (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Currency — DECLARES_METHOD → gui.shared.missions.packers.bonus.Currency.currencyExternalName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Currency — DECLARES_METHOD → gui.shared.missions.packers.bonus.Currency.currencyInternalName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Customization3Dand2DbonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_METHOD → gui.shared.missions.packers.bonus.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.shared.missions.packers.bonus.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DailyMissionsVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getDogTagTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DogTagComponentsUIPacker._packDogTag (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DogTagComponentsUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ExcludedMapsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ExclusiveVehicleBonusPacker — INHERITS → gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ExtendedBlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packIconBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packMentorLicensesBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packRecertificationFormsBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packSingleBoosterBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GoodiesBonusUIPacker._packSingleDemountKitBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GoodiesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.GroupsBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GroupsBonusUIPacker._getIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GroupsBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GroupsBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GroupsBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.GroupsBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.GroupsBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_METHOD → gui.shared.missions.packers.bonus.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.shared.missions.packers.bonus.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.clear (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.fini (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.init (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.start (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.stop (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_METHOD → gui.shared.missions.packers.bonus.IEventsCache.update (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.missions.packers.bonus.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.IconBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.IconBonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IconBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.IconBonusModel.getIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IconBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.IconBonusModel.setIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ItemBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusModel.getItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusModel.getOverlayType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusModel.setItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusModel.setOverlayType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._format (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._getImages (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._getItems (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.ItemsBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.shared.missions.packers.bonus.SimpleBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.SimpleBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.SimpleBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style._Style__createOutfit (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.canBeEditedForVehicle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.getAdditionalOutfit (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.getAlteredOutfit (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.getAlternateItem (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.getDependenciesIntCDs (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.getDescription (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.getOutfit (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.getRentInfo (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.getUpgradePrice (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.isEditedForVehicle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.isInstallableOnVehicle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.isItemInstallable (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.isProgressionPurchasable (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_METHOD → gui.shared.missions.packers.bonus.Style.isWide (Runtime class dictionary)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.alternateItems (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.changeableSlotTypes (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.is3D (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.isEditable (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.isLockedOnVehicle (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.isProgression (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.isProgressionRequired (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.isProgressive (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.isRentable (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.isRented (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.isWithSerialNumber (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.maxProgressionLevel (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.modelsSet (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.rentCount (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.serialNumber (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.userType (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.Style.userTypeID (Runtime property descriptor)
- gui.shared.missions.packers.bonus.Style — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TOKEN_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.level (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — DECLARES_METHOD → gui.shared.missions.packers.bonus.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TankmenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TankmenBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TankmenBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TankmenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TmanTemplateTokensBonus — DECLARES_METHOD → gui.shared.missions.packers.bonus.TmanTemplateTokensBonus._getWrappedBonusList (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateTokensBonus — DECLARES_METHOD → gui.shared.missions.packers.bonus.TmanTemplateTokensBonus.isShowInGUI (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TmanTemplateTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._format (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._formatResource (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter._getUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TokenBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusModel.getIconBig (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusModel.getIconSmall (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusModel.getUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusModel.setIconBig (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusModel.setIconSmall (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusModel.setUserName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TokenComplex — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenComplex._asdict (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenComplex — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenComplex._make (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenComplex — DECLARES_METHOD → gui.shared.missions.packers.bonus.TokenComplex._replace (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TokenComplex — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.TokenComplex.isDisplayable (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TokenComplex — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.TokenComplex.styleID (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TokenComplex — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.TokenComplex.webID (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TokenComplex — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.bonus.TooltipData — DECLARES_METHOD → gui.shared.missions.packers.bonus.TooltipData._asdict (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TooltipData — DECLARES_METHOD → gui.shared.missions.packers.bonus.TooltipData._make (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TooltipData — DECLARES_METHOD → gui.shared.missions.packers.bonus.TooltipData._replace (Runtime class dictionary)
- gui.shared.missions.packers.bonus.TooltipData — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.TooltipData.isSpecial (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.TooltipData.specialAlias (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.TooltipData.specialArgs (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.TooltipData.tooltip (Runtime property descriptor)
- gui.shared.missions.packers.bonus.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.UndefinedAmountBonusPacker — INHERITS → gui.shared.missions.packers.bonus.WoTPlusBonusPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.shared.missions.packers.bonus.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.WeeklyMissionPremiumDaysPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.WoTPlusBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.WoTPlusBonusPacker._getBonusModel (Runtime class dictionary)
- gui.shared.missions.packers.bonus.WoTPlusBonusPacker — DECLARES_METHOD → gui.shared.missions.packers.bonus.WoTPlusBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.shared.missions.packers.bonus.WoTPlusBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.shared.missions.packers.bonus.range — DECLARES_METHOD → gui.shared.missions.packers.bonus.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.missions.packers.bonus.range — DECLARES_METHOD → gui.shared.missions.packers.bonus.range.count (Runtime class dictionary)
- gui.shared.missions.packers.bonus.range — DECLARES_METHOD → gui.shared.missions.packers.bonus.range.index (Runtime class dictionary)
- gui.shared.missions.packers.bonus.range — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.range.start (Runtime property descriptor)
- gui.shared.missions.packers.bonus.range — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.range.step (Runtime property descriptor)
- gui.shared.missions.packers.bonus.range — DECLARES_PROPERTY → gui.shared.missions.packers.bonus.range.stop (Runtime property descriptor)
- gui.shared.missions.packers.bonus.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.missions.packers.bonus.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.bonus — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.missions.packers.bonus — EXPOSES_RUNTIME_INSTANCE → gui.dog_tag_composer.DogTagComposerClient (Instance found in module global namespace)
- gui.shared.missions.packers.bonus — IMPORTS → constants (Runtime module namespace reference)
- gui.shared.missions.packers.bonus — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.missions.packers.bonus — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.missions.packers.bonus — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.missions.packers.bonus — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.shared.missions.packers.bonus — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.missions.packers.bonus — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:28Z | runtime_introspection | Read-only REPL inventory: 479 symbols and 441 relationships.
