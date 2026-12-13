# gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:06Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BoosterType", 
    "CrewPerksAdditionalTooltip", 
    "CrewPerksAdditionalTooltipModel", 
    "IItemsCache", 
    "IWotPlusController", 
    "R", 
    "SKILLS_BY_ROLES_ORDERED", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MOVIES", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getBattleBooster", 
    "getTankmanCrewAssistOrderSets", 
    "getTankmanSkill", 
    "isSkillLearnt", 
    "perks_constants", 
    "setSkillProgressionModel", 
    "typing"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.BoosterType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EXTRA", 
    "NONE", 
    "ORDINARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getBoosterType", 
    "_getVehicle", 
    "_isIrrelevant", 
    "_itemsCache", 
    "_onLoading", 
    "_showCrewAssist", 
    "_skill", 
    "_skillBooster", 
    "_skillIdx", 
    "_skillName", 
    "_tankman", 
    "_tankmanVehicle", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._getBoosterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._isIrrelevant

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getAnimationName", 
    "getInfo", 
    "getIsDisabled", 
    "getPopularityList", 
    "getPopularityListType", 
    "getShowSkillProgression", 
    "getSkillProgressionType", 
    "getSkillType", 
    "setAnimationName", 
    "setInfo", 
    "setIsDisabled", 
    "setPopularityList", 
    "setShowSkillProgression", 
    "setSkillType", 
    "skillProgression"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getAnimationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getPopularityList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getPopularityListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getShowSkillProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getSkillProgressionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getSkillType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setAnimationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setPopularityList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setShowSkillProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setSkillType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.skillProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController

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

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.SKILL_EFFICIENCY_UNTRAINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.getBattleBooster

- Kind: function
- Signature: (vehicle, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.getTankmanCrewAssistOrderSets

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.isSkillLearnt

- Kind: function
- Signature: (skillName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.setSkillProgressionModel

- Kind: function
- Signature: (vm, tankman, skillIndex, isZero)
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

- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.BoosterType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getAnimationName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getPopularityList (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getPopularityListType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getShowSkillProgression (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getSkillProgressionType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.getSkillType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setAnimationName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setInfo (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setPopularityList (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setShowSkillProgression (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.setSkillType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel.skillProgression (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltipModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_extended_model.SkillExtendedModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._getBoosterType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._isIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.CrewPerksAdditionalTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip — IMPORTS → items.components.perks_constants (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.crew_perks_additional_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:06Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 101 relationships.
