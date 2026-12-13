# grinch_progression.gui.server_events.awards_formatters runtime API

- Module: grinch_progression.gui.server_events.awards_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:26Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### grinch_progression.gui.server_events.awards_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "GRINCH_MISSION_UNLOCK_TOKEN", 
    "GRINCH_TOKEN_STYLES", 
    "GrinchTokenFormatter", 
    "IGrinchProgressionController", 
    "TokenBonusFormatter", 
    "TokenComplex", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### grinch_progression.gui.server_events.awards_formatters.AWARDS_SIZES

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

### grinch_progression.gui.server_events.awards_formatters.GRINCH_MISSION_UNLOCK_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.server_events.awards_formatters.GRINCH_TOKEN_STYLES

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GrinchTokenFormatter__gpController", 
    "_formatComplexToken", 
    "_getFormattedBonus"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter"
  ]
}

### grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter._formatComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter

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

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatResource

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon

- Kind: method
- Signature: (self, lootBox, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName

- Kind: method
- Signature: (self, lootBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter"
}

### grinch_progression.gui.server_events.awards_formatters.TokenComplex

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

### grinch_progression.gui.server_events.awards_formatters.TokenComplex._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

### grinch_progression.gui.server_events.awards_formatters.TokenComplex._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TokenComplex object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

### grinch_progression.gui.server_events.awards_formatters.TokenComplex._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TokenComplex object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

### grinch_progression.gui.server_events.awards_formatters.TokenComplex.isDisplayable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

### grinch_progression.gui.server_events.awards_formatters.TokenComplex.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

### grinch_progression.gui.server_events.awards_formatters.TokenComplex.webID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.server_events.awards_formatters.TokenComplex"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_progression.gui.server_events.awards_formatters.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter._formatComplexToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter._getFormattedBonus (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.GrinchTokenFormatter — INHERITS → gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenComplex._asdict (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenComplex._make (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex — DECLARES_METHOD → grinch_progression.gui.server_events.awards_formatters.TokenComplex._replace (Runtime class dictionary)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex — DECLARES_PROPERTY → grinch_progression.gui.server_events.awards_formatters.TokenComplex.isDisplayable (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex — DECLARES_PROPERTY → grinch_progression.gui.server_events.awards_formatters.TokenComplex.styleID (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex — DECLARES_PROPERTY → grinch_progression.gui.server_events.awards_formatters.TokenComplex.webID (Runtime property descriptor)
- grinch_progression.gui.server_events.awards_formatters.TokenComplex — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch_progression.gui.server_events.awards_formatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.server_events.awards_formatters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:26Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 58 relationships.
