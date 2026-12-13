# advent_calendar_ho.gui.impl.lobby.feature.bonus_packers runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.bonus_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:25Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_BONUS_X5_TOKEN", 
    "BaseHOToyBonusUIPacker", 
    "BaseLootBoxPacker", 
    "BaseTokenBonusUIPacker", 
    "BonusUIPacker", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "HOToyBonusUIPacker", 
    "HoToyIconBonusModel", 
    "IconBonusModel", 
    "LOOTBOX_TOKEN_PREFIX", 
    "List", 
    "LootBoxPacker", 
    "R", 
    "TYPE_CHECKING", 
    "TokenBonusUIPacker", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "getRewardBonusMapping", 
    "getRewardBonusPacker", 
    "parseComplexToken"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_HOToyBonusUIPacker__hoController", 
    "_HOToyBonusUIPacker__mergeToys", 
    "_getBigImageSize", 
    "_getContentId", 
    "_getImageSize", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys

- Kind: method
- Signature: (cls, toys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getBigImageSize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getImageSize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, toyId, count, newCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsCache", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker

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

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker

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

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo.getSortPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo.getToyObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, toyId, count, newCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBigIcon", 
    "getIsNew", 
    "getToyID", 
    "setBigIcon", 
    "setIsNew", 
    "setToyID"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getToyID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setBigIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setToyID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel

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

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getContentId"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HO_COIN_TOKEN", 
    "_NY_GP_TOKEN", 
    "_TokenBonusUIPacker__getTooltipId", 
    "_TokenBonusUIPacker__packBattleBonusX5Token", 
    "_TokenBonusUIPacker__packHOCoinToken", 
    "_TokenBonusUIPacker__packNYGPToken", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getTooltipId

- Kind: method
- Signature: (cls, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBattleBonusX5Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packHOCoinToken

- Kind: method
- Signature: (cls, model, bonus, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packNYGPToken

- Kind: method
- Signature: (cls, model, bonus, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.getRewardBonusMapping

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.getRewardBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.parseComplexToken

- Kind: function
- Signature: (tokenID)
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

- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getBigImageSize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getImageSize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseHOToyBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOBaseBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getBonusModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._getToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker._pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseLootBoxPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker._packToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BaseTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo.getToyObject (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.CurrentToyInfo — INHERITS → holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HOToyBonusUIPacker — INHERITS → holiday_ops.gui.impl.lobby.helpers.ho_bonus_packer.HOToyBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getBigIcon (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getIsNew (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.getToyID (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setBigIcon (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setIsNew (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel.setToyID (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.HoToyIconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel.getIcon (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel.setIcon (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.LootBoxPacker — INHERITS → advent_calendar.gui.impl.lobby.feature.bonus_packers.LootBoxPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__getTooltipId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packHOCoinToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._TokenBonusUIPacker__packNYGPToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:25Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 72 relationships.
