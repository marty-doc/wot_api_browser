# gui.battle_results.presenters.packers.economics.value_extractors runtime API

- Module: gui.battle_results.presenters.packers.economics.value_extractors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:59Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.economics.value_extractors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "FairplayViolationType", 
    "IWotPlusController", 
    "_getBaseAccountFactor", 
    "_getPremiumAccountFactor", 
    "_getViolationPercent", 
    "dependency", 
    "getAfkViolation", 
    "getBaseAccountEarnedValue", 
    "getBaseAccountEventValue", 
    "getBaseAccountSquadXp", 
    "getBaseAccountSquadXpPenalty", 
    "getBaseAccountTotalMoneyValue", 
    "getBaseAccountTotalXPValue", 
    "getBaseAccountValue", 
    "getBaseAccountWotPlusBonusValue", 
    "getBaseAccountWotPlusCurrentBonusValue", 
    "getCreditsFromAdditional", 
    "getCrystalTotalValue", 
    "getCrystalValue", 
    "getDecreasingBaseAccountFactor", 
    "getDecreasingPremiumAccountFactor", 
    "getDeserterViolation", 
    "getFreeXpPiggyBank", 
    "getGoldEventValue", 
    "getGoldPiggyBank", 
    "getIncreasingBaseAccountFactor", 
    "getIncreasingPremiumAccountFactor", 
    "getIntermediateTotalGoldValue", 
    "getPremiumAccountEarnedValue", 
    "getPremiumAccountEventValue", 
    "getPremiumAccountSquadXp", 
    "getPremiumAccountSquadXpPenalty", 
    "getPremiumAccountTotalMoneyValue", 
    "getPremiumAccountTotalXPValue", 
    "getPremiumAccountValue", 
    "getPremiumAccountWotPlusBonusValue", 
    "getPremiumAccountWotPlusCurrentBonusValue", 
    "getSuicideViolation", 
    "getTotalGoldValue", 
    "getViolationsByMask", 
    "isGoldPiggyBankAvailaible", 
    "typing"
  ]
}

### gui.battle_results.presenters.packers.economics.value_extractors.FairplayViolationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AFK", 
    "DESERTER", 
    "PRIORITY", 
    "SUICIDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController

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

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController"
}

### gui.battle_results.presenters.packers.economics.value_extractors._getBaseAccountFactor

- Kind: function
- Signature: (records, recordConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors._getPremiumAccountFactor

- Kind: function
- Signature: (records, recordConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors._getViolationPercent

- Kind: function
- Signature: (battleResults, penaltyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getAfkViolation

- Kind: function
- Signature: (_, __, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountEarnedValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountEventValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountSquadXp

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountSquadXpPenalty

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountTotalMoneyValue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountTotalXPValue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountWotPlusBonusValue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getBaseAccountWotPlusCurrentBonusValue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getCreditsFromAdditional

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getCrystalTotalValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getCrystalValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getDecreasingBaseAccountFactor

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getDecreasingPremiumAccountFactor

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getDeserterViolation

- Kind: function
- Signature: (_, __, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getFreeXpPiggyBank

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getGoldEventValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getGoldPiggyBank

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getIncreasingBaseAccountFactor

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getIncreasingPremiumAccountFactor

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getIntermediateTotalGoldValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountEarnedValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountEventValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountSquadXp

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountSquadXpPenalty

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountTotalMoneyValue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountTotalXPValue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountWotPlusBonusValue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getPremiumAccountWotPlusCurrentBonusValue

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getSuicideViolation

- Kind: function
- Signature: (_, __, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getTotalGoldValue

- Kind: function
- Signature: (records, recordConfig, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.getViolationsByMask

- Kind: function
- Signature: (violationsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.economics.value_extractors.isGoldPiggyBankAvailaible

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.battle_results.presenters.packers.economics.value_extractors.FairplayViolationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getState (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getTier (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — DECLARES_METHOD → gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.battle_results.presenters.packers.economics.value_extractors.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.presenters.packers.economics.value_extractors — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.presenters.packers.economics.value_extractors — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:59Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 44 relationships.
