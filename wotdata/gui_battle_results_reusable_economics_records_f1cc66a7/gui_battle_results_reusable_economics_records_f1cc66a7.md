# gui.battle_results.reusable.economics_records runtime API

- Module: gui.battle_results.reusable.economics_records
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:40Z
- Symbols: 241
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.economics_records

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "Currency", 
    "EconomicsRecordsChains", 
    "FACTOR_VALUE", 
    "ILobbyContext", 
    "IRestBonusController", 
    "IWotPlusController", 
    "LOG_ERROR", 
    "PREMIUM_TYPE", 
    "RECORD_DB_IDS", 
    "SubscriptionSettingsStorage", 
    "ValueReplay", 
    "ValueReplayConnector", 
    "WotPlusTier", 
    "_AdditionalRecords", 
    "_CAPS", 
    "_CreditsReplayRecords", 
    "_CrystalRecords", 
    "_DEFAULT_FACTORS", 
    "_FreeXPReplayRecords", 
    "_TmenXPRecordsChains", 
    "_XPReplayRecords", 
    "_applyRestBonusToDaily", 
    "_getPremiumBonusFactor", 
    "_updateAdditionalFactorFromReplay", 
    "dependency", 
    "getRestBonusData", 
    "itertools", 
    "records"
  ]
}

### gui.battle_results.reusable.economics_records.Currency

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

### gui.battle_results.reusable.economics_records.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.Currency"
}

### gui.battle_results.reusable.economics_records.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.Currency"
}

### gui.battle_results.reusable.economics_records.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.Currency"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "_EconomicsRecordsChains__buildCreditsReplayForPremType", 
    "_EconomicsRecordsChains__buildCreditsReplayForWotPlus", 
    "_EconomicsRecordsChains__buildFreeXPReplayForWotPlus", 
    "_EconomicsRecordsChains__buildXPReplayForWotPlus", 
    "_EconomicsRecordsChains__getPremiumSquadCreditsFactor", 
    "_EconomicsRecordsChains__getWotPlusFactor", 
    "_EconomicsRecordsChains__isPremCreditsBonusEnabled", 
    "_EconomicsRecordsChains__isPremXpBonusEnabled", 
    "_EconomicsRecordsChains__updatePremiumXPFactor", 
    "_addCrystalResults", 
    "_addMoneyResults", 
    "_addXPResults", 
    "_additionalRecords", 
    "_baseCredits", 
    "_baseCreditsWithWotPlus", 
    "_baseFreeXP", 
    "_baseFreeXPAdd", 
    "_baseFreeXPAddWithWotPlus", 
    "_baseFreeXPWithWotPlus", 
    "_baseXP", 
    "_baseXPAdd", 
    "_baseXPAddWithWotPlus", 
    "_baseXPWithWotPlus", 
    "_crystal", 
    "_crystalDetails", 
    "_goldRecords", 
    "_premiumCredits", 
    "_premiumCreditsWithWotPlus", 
    "_premiumFreeXP", 
    "_premiumFreeXPAdd", 
    "_premiumFreeXPAddWithWotPlus", 
    "_premiumFreeXPWithWotPlus", 
    "_premiumPlusCredits", 
    "_premiumPlusCreditsWithWotPlus", 
    "_premiumPlusFreeXP", 
    "_premiumPlusFreeXPAdd", 
    "_premiumPlusFreeXPAddWithWotPlus", 
    "_premiumPlusFreeXPWithWotPlus", 
    "_premiumPlusXP", 
    "_premiumPlusXPAdd", 
    "_premiumPlusXPAddWithWotPlus", 
    "_premiumPlusXPWithWotPlus", 
    "_premiumXP", 
    "_premiumXPAdd", 
    "_premiumXPAddWithWotPlus", 
    "_premiumXPWithWotPlus", 
    "_tmenXPRecordsChains", 
    "addResults", 
    "getBaseCreditsRecords", 
    "getBaseXPRecords", 
    "getCreditsDiff", 
    "getCrystalDetails", 
    "getCrystalRecords", 
    "getMoneyRecords", 
    "getPremiumCreditsRecords", 
    "getPremiumXPAddRecords", 
    "getPremiumXPRecords", 
    "getTmenXPRecords", 
    "getXPDiff", 
    "getXPRecords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForPremType

- Kind: method
- Signature: (self, targetPremiumType, results, replay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForWotPlus

- Kind: method
- Signature: (self, targetPremiumType, results, replay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildFreeXPReplayForWotPlus

- Kind: method
- Signature: (self, results, replay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildXPReplayForWotPlus

- Kind: method
- Signature: (self, isHighScope, results, replay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__getPremiumSquadCreditsFactor

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__getWotPlusFactor

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__updatePremiumXPFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addCrystalResults

- Kind: method
- Signature: (self, connector, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addMoneyResults

- Kind: method
- Signature: (self, connector, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addXPResults

- Kind: method
- Signature: (self, connector, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.addResults

- Kind: method
- Signature: (self, _, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getBaseCreditsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getBaseXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCreditsDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCrystalDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCrystalRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getMoneyRecords

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumCreditsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumXPAddRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getTmenXPRecords

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getXPDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getXPRecords

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.EconomicsRecordsChains"
}

### gui.battle_results.reusable.economics_records.FACTOR_VALUE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADDITIONAL_BONUS_ONE_FACTOR", 
    "ADDITIONAL_BONUS_ZERO_FACTOR", 
    "BASE_CREDITS_FACTOR", 
    "BASE_TMEN_XP_FACTOR", 
    "BASE_XP_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.economics_records.ILobbyContext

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

### gui.battle_results.reusable.economics_records.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ILobbyContext"
}

### gui.battle_results.reusable.economics_records.IRestBonusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_results.reusable.economics_records.IRestBonusController.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

### gui.battle_results.reusable.economics_records.IRestBonusController.getActualXPFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

### gui.battle_results.reusable.economics_records.IRestBonusController.getDailyResetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

### gui.battle_results.reusable.economics_records.IRestBonusController.getRestBonusExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

### gui.battle_results.reusable.economics_records.IRestBonusController.getXpFactor

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

### gui.battle_results.reusable.economics_records.IRestBonusController.hasActiveBattleQuest

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

### gui.battle_results.reusable.economics_records.IRestBonusController.isRestBonusQuestID

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

### gui.battle_results.reusable.economics_records.IRestBonusController.restBonusQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.IRestBonusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_results.reusable.economics_records.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.IWotPlusController"
}

### gui.battle_results.reusable.economics_records.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.reusable.economics_records.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.battle_results.reusable.economics_records.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.PREMIUM_TYPE"
}

### gui.battle_results.reusable.economics_records.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.PREMIUM_TYPE"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "_getCurrentTierSettings", 
    "_getEnabledTierSettings", 
    "_getFeatureAvailability", 
    "_getSpecificTierSettings", 
    "_modelProvider", 
    "_tierID", 
    "getAdditionalXPBonusConfig", 
    "getAdditionalXPBonusCount", 
    "getAllProductCodes", 
    "getBadgesConfig", 
    "getBattleBonusesFeatureFactors", 
    "getBattlePassVehiclePointsListForMode", 
    "getBestBattlePassBonusTier", 
    "getCrewXPPerMinute", 
    "getDailyAttendanceQuestPrefix", 
    "getDefCrewXPPerMinute", 
    "getEnabledBadges", 
    "getExcludedMapsCount", 
    "getExclusiveVehicleConfig", 
    "getExclusiveVehicles", 
    "getExclusiveVehiclesCount", 
    "getGoldReserveGain", 
    "getMaxGoldReserveCapacity", 
    "getProBoostApplicableVehiclesLimit", 
    "getProBoostBonusFactors", 
    "getProBoostCompatibleVehicles", 
    "getProBoostCooldown", 
    "getProBoostExcludedTags", 
    "getProductCodesForTier", 
    "getTierAvailableFeatures", 
    "hasVehicleProBoostExcludedTags", 
    "isAdditionalXPBonusAvailable", 
    "isAdditionalXPBonusEnabled", 
    "isBadgesAvailable", 
    "isBadgesEnabled", 
    "isBattleBonusesAvailable", 
    "isBattleBonusesEnabled", 
    "isBattlePassBonusIncludedInAnyTier", 
    "isBattlePassFeatureAvailable", 
    "isBattlePassFeatureEnabled", 
    "isCrewAssistantAvailable", 
    "isCrewAssistantEnabled", 
    "isDailyAttendanceFeatureAvailable", 
    "isDailyAttendanceFeatureEnabled", 
    "isEnabledForSteam", 
    "isExcludedMapFeatureAvailable", 
    "isExcludedMapFeatureEnabled", 
    "isExclusiveVehicleAvailable", 
    "isExclusiveVehicleEnabled", 
    "isFreeDeluxeEquipmentDemountingAvailable", 
    "isFreeDeluxeEquipmentDemountingEnabled", 
    "isFreeEquipmentDemountingAvailable", 
    "isFreeEquipmentDemountingEnabled", 
    "isGoldReserveFeatureAvailable", 
    "isGoldReserveFeatureEnabled", 
    "isOptionalDevicesAssistantAvailable", 
    "isOptionalDevicesAssistantEnabled", 
    "isPassiveCrewXPAvailable", 
    "isPassiveCrewXPEnabled", 
    "isProBoostFeatureAvailable", 
    "isProBoostFeatureEnabled", 
    "isProductEnabledForSteam", 
    "isRenewableSubscriptionEnabled", 
    "isServiceRecordCustomizationAvailable", 
    "isServiceRecordCustomizationEnabled", 
    "isVehicleProBoostCompatible", 
    "iterTier", 
    "reverseIterTiers", 
    "updateTierID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getCurrentTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getEnabledTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getFeatureAvailability

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getSpecificTierSettings

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAdditionalXPBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAdditionalXPBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAllProductCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBadgesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBestBattlePassBonusTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getCrewXPPerMinute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getDefCrewXPPerMinute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getEnabledBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExcludedMapsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehicleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getGoldReserveGain

- Kind: method
- Signature: (self, battleType, battleModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getMaxGoldReserveCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostBonusFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostCompatibleVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostCooldown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostExcludedTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProductCodesForTier

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getTierAvailableFeatures

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBadgesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBadgesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattleBonusesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattleBonusesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isCrewAssistantAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isCrewAssistantEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isEnabledForSteam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExclusiveVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExclusiveVehicleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isPassiveCrewXPAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isPassiveCrewXPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProBoostFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProBoostFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProductEnabledForSteam

- Kind: method
- Signature: (self, tier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isVehicleProBoostCompatible

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.iterTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.reverseIterTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.updateTierID

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage"
}

### gui.battle_results.reusable.economics_records.ValueReplay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ADD", 
    "ADDCOEFF", 
    "DIV", 
    "FACTOR", 
    "LAST", 
    "MUL", 
    "SET", 
    "SUB", 
    "SUBCOEFF", 
    "TAG", 
    "_ValueReplay__OPERATORS", 
    "_ValueReplay__addCoeffImpl", 
    "_ValueReplay__checkParam", 
    "_ValueReplay__getFactorValue", 
    "_ValueReplay__opAdd", 
    "_ValueReplay__opAddCoeff", 
    "_ValueReplay__opFactor", 
    "_ValueReplay__opMul", 
    "_ValueReplay__opSet", 
    "_ValueReplay__opSub", 
    "_ValueReplay__opSubCoeff", 
    "_ValueReplay__opTag", 
    "_ValueReplay__setInitial", 
    "_ValueReplay__validate", 
    "addMultipliedValue", 
    "applyFactorToTag", 
    "getDiffForTag", 
    "makeStepCompDescr", 
    "pack", 
    "parseStepCompDescr", 
    "recordName", 
    "subMultipliedValue", 
    "tag", 
    "unpack"
  ], 
  "bases": []
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__addCoeffImpl

- Kind: method
- Signature: (self, initial, value, coeff, op)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__checkParam

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__getFactorValue

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opAdd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opAddCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opMul

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSub

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSubCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__setInitial

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.addMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.applyFactorToTag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.getDiffForTag

- Kind: method
- Signature: (self, seekForTagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.makeStepCompDescr

- Kind: method
- Signature: (op, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.parseStepCompDescr

- Kind: method
- Signature: (packedStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.recordName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.subMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.tag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplay.unpack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplay"
}

### gui.battle_results.reusable.economics_records.ValueReplayConnector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_ValueReplayConnector__getSecondValueByIndex", 
    "_ValueReplayConnector__getSecondValueByName", 
    "_ValueReplayConnector__splitName", 
    "_battleResults", 
    "_battleResultsStruct", 
    "_bitCoder", 
    "index", 
    "indexToNames", 
    "makeIndex", 
    "parseIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex

- Kind: method
- Signature: (self, cont, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

### gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__getSecondValueByName

- Kind: method
- Signature: (self, cont, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

### gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__splitName

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

### gui.battle_results.reusable.economics_records.ValueReplayConnector.index

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

### gui.battle_results.reusable.economics_records.ValueReplayConnector.indexToNames

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

### gui.battle_results.reusable.economics_records.ValueReplayConnector.makeIndex

- Kind: method
- Signature: (paramIndex, paramSubIndex, secondParamIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

### gui.battle_results.reusable.economics_records.ValueReplayConnector.parseIndex

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records.ValueReplayConnector"
}

### gui.battle_results.reusable.economics_records.WotPlusTier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.economics_records._AdditionalRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.reusable.records.RawRecords"
  ]
}

### gui.battle_results.reusable.economics_records._CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 195, 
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

### gui.battle_results.reusable.economics_records._CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

### gui.battle_results.reusable.economics_records._CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

### gui.battle_results.reusable.economics_records._CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

### gui.battle_results.reusable.economics_records._CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

### gui.battle_results.reusable.economics_records._CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._CAPS"
}

### gui.battle_results.reusable.economics_records._CreditsReplayRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

### gui.battle_results.reusable.economics_records._CreditsReplayRecords._getRecord

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._CreditsReplayRecords"
}

### gui.battle_results.reusable.economics_records._CrystalRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.reusable.records.RawRecords"
  ]
}

### gui.battle_results.reusable.economics_records._FreeXPReplayRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

### gui.battle_results.reusable.economics_records._FreeXPReplayRecords._getRecord

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._FreeXPReplayRecords"
}

### gui.battle_results.reusable.economics_records._TmenXPRecordsChains

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_TmenXPRecordsChains__baseTmenXP", 
    "_TmenXPRecordsChains__baseTmenXPAdd", 
    "_TmenXPRecordsChains__isPremTmenXpBonuxEnabled", 
    "_TmenXPRecordsChains__premiumPlusTmenXP", 
    "_TmenXPRecordsChains__premiumPlusTmenXPAdd", 
    "_TmenXPRecordsChains__premiumTmenXP", 
    "_TmenXPRecordsChains__premiumTmenXPAdd", 
    "_TmenXPRecordsChains__updatePremiumXPFactor", 
    "addResults", 
    "getRecords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.economics_records._TmenXPRecordsChains._TmenXPRecordsChains__updatePremiumXPFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._TmenXPRecordsChains"
}

### gui.battle_results.reusable.economics_records._TmenXPRecordsChains.addResults

- Kind: method
- Signature: (self, connector, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._TmenXPRecordsChains"
}

### gui.battle_results.reusable.economics_records._TmenXPRecordsChains.getRecords

- Kind: method
- Signature: (self, premiumType, addBonusApplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._TmenXPRecordsChains"
}

### gui.battle_results.reusable.economics_records._XPReplayRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getRecord"
  ], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

### gui.battle_results.reusable.economics_records._XPReplayRecords._getRecord

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.economics_records._XPReplayRecords"
}

### gui.battle_results.reusable.economics_records._applyRestBonusToDaily

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.reusable.economics_records._getPremiumBonusFactor

- Kind: function
- Signature: (factor, bonusCaps, isPremBonusEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.reusable.economics_records._updateAdditionalFactorFromReplay

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.reusable.economics_records.getRestBonusData

- Kind: function
- Signature: (questsProgress, restBonusQuests)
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

- gui.battle_results.reusable.economics_records.Currency — DECLARES_METHOD → gui.battle_results.reusable.economics_records.Currency.convertExternal (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.Currency — DECLARES_METHOD → gui.battle_results.reusable.economics_records.Currency.currencyExternalName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.Currency — DECLARES_METHOD → gui.battle_results.reusable.economics_records.Currency.currencyInternalName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForPremType (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildCreditsReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildFreeXPReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__buildXPReplayForWotPlus (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__getPremiumSquadCreditsFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__getWotPlusFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._EconomicsRecordsChains__updatePremiumXPFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addCrystalResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addMoneyResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains._addXPResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.addResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getBaseCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getBaseXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCreditsDiff (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCrystalDetails (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getCrystalRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getMoneyRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumXPAddRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getPremiumXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getTmenXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getXPDiff (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records.EconomicsRecordsChains.getXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.EconomicsRecordsChains — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.FACTOR_VALUE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.reusable.economics_records.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.reusable.economics_records.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.IRestBonusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IRestBonusController — DECLARES_PROPERTY → gui.battle_results.reusable.economics_records.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.IRestBonusController — DECLARES_PROPERTY → gui.battle_results.reusable.economics_records.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.IRestBonusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — DECLARES_METHOD → gui.battle_results.reusable.economics_records.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.PREMIUM_TYPE — DECLARES_METHOD → gui.battle_results.reusable.economics_records.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.PREMIUM_TYPE — DECLARES_METHOD → gui.battle_results.reusable.economics_records.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getCurrentTierSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getEnabledTierSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getFeatureAvailability (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage._getSpecificTierSettings (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAdditionalXPBonusConfig (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAdditionalXPBonusCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getAllProductCodes (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBadgesConfig (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getBestBattlePassBonusTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getCrewXPPerMinute (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getDefCrewXPPerMinute (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getEnabledBadges (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExcludedMapsCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehicleConfig (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getExclusiveVehiclesCount (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getGoldReserveGain (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getMaxGoldReserveCapacity (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostBonusFactors (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostCompatibleVehicles (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostCooldown (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProBoostExcludedTags (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getProductCodesForTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.getTierAvailableFeatures (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBadgesAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBadgesEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattleBonusesAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattleBonusesEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isBattlePassFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isCrewAssistantAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isCrewAssistantEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isEnabledForSteam (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExclusiveVehicleAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isExclusiveVehicleEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isPassiveCrewXPAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isPassiveCrewXPEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProBoostFeatureAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProBoostFeatureEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isProductEnabledForSteam (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.isVehicleProBoostCompatible (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.iterTier (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.reverseIterTiers (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — DECLARES_METHOD → gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage.updateTierID (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.SubscriptionSettingsStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.ValueReplayConnector — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__getSecondValueByName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplayConnector._ValueReplayConnector__splitName (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplayConnector.index (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplayConnector.indexToNames (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplayConnector.makeIndex (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplayConnector.parseIndex (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplayConnector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__addCoeffImpl (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__checkParam (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__getFactorValue (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opAdd (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opAddCoeff (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opMul (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSet (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSub (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opSubCoeff (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__opTag (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__setInitial (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay._ValueReplay__validate (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.addMultipliedValue (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.applyFactorToTag (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.getDiffForTag (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.makeStepCompDescr (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.pack (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.parseStepCompDescr (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.subMultipliedValue (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.tag (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_METHOD → gui.battle_results.reusable.economics_records.ValueReplay.unpack (Runtime class dictionary)
- gui.battle_results.reusable.economics_records.ValueReplay — DECLARES_PROPERTY → gui.battle_results.reusable.economics_records.ValueReplay.recordName (Runtime property descriptor)
- gui.battle_results.reusable.economics_records.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._AdditionalRecords — INHERITS → gui.battle_results.reusable.records.RawRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._CAPS — DECLARES_METHOD → gui.battle_results.reusable.economics_records._CAPS.check (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CAPS — DECLARES_METHOD → gui.battle_results.reusable.economics_records._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CAPS — DECLARES_METHOD → gui.battle_results.reusable.economics_records._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CAPS — DECLARES_METHOD → gui.battle_results.reusable.economics_records._CAPS.get (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CAPS — DECLARES_METHOD → gui.battle_results.reusable.economics_records._CAPS.init (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CreditsReplayRecords — DECLARES_METHOD → gui.battle_results.reusable.economics_records._CreditsReplayRecords._getRecord (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._CreditsReplayRecords — INHERITS → gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._CrystalRecords — INHERITS → gui.battle_results.reusable.records.RawRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._FreeXPReplayRecords — DECLARES_METHOD → gui.battle_results.reusable.economics_records._FreeXPReplayRecords._getRecord (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._FreeXPReplayRecords — INHERITS → gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._TmenXPRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records._TmenXPRecordsChains._TmenXPRecordsChains__updatePremiumXPFactor (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._TmenXPRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records._TmenXPRecordsChains.addResults (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._TmenXPRecordsChains — DECLARES_METHOD → gui.battle_results.reusable.economics_records._TmenXPRecordsChains.getRecords (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._TmenXPRecordsChains — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.economics_records._XPReplayRecords — DECLARES_METHOD → gui.battle_results.reusable.economics_records._XPReplayRecords._getRecord (Runtime class dictionary)
- gui.battle_results.reusable.economics_records._XPReplayRecords — INHERITS → gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- gui.battle_results.reusable.economics_records — IMPORTS → gui.battle_results.reusable.records (Runtime module namespace reference)
- gui.battle_results.reusable.economics_records — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.reusable.economics_records — IMPORTS → itertools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:20Z | runtime_introspection | Read-only REPL inventory: 241 symbols and 235 relationships.
- 2026-12-13T12:19:40Z | runtime_introspection | Read-only REPL inventory: 241 symbols and 235 relationships.
