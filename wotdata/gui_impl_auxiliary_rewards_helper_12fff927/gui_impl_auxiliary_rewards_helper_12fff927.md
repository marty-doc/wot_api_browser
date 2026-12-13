# gui.impl.auxiliary.rewards_helper runtime API

- Module: gui.impl.auxiliary.rewards_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:30Z
- Symbols: 396
- Resources: 0

## Runtime symbols

### gui.impl.auxiliary.rewards_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 132, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BLUEPRINTS_CONGRAT_TYPES", 
    "BlueprintBonusTypes", 
    "BlueprintFinalFragmentModelPresenter", 
    "BlueprintFinalFragmentRendererModel", 
    "BlueprintFragmentRendererModel", 
    "BlueprintFragmentRewardPresenter", 
    "BlueprintTypes", 
    "BlueprintsBonusSubtypes", 
    "BonusNameQuestsBonusComposer", 
    "CompensationModelPresenter", 
    "CompensationTooltipContent", 
    "CongratsViewModel", 
    "CrewBonusTypes", 
    "CrewBookModelPresenter", 
    "CrewBookRendererModel", 
    "CrewSkinsCompensationModelPresenter", 
    "CrewSkinsCompensationTooltipContent", 
    "Currency", 
    "DEF_COMPENSATION_PRESENTERS", 
    "DEF_MODEL_PRESENTERS", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LootAnimatedRendererModel", 
    "LootBoxBonusComposer", 
    "LootBoxCompensationTooltipModel", 
    "LootBoxCompensationTooltipTypes", 
    "LootBoxVehicleCompensationTooltipModel", 
    "LootCompensationRendererModel", 
    "LootCongratsTypes", 
    "LootConversionRendererModel", 
    "LootDefRendererModel", 
    "LootRendererTypes", 
    "LootRewardAnimatedModelPresenter", 
    "LootRewardConversionModelPresenter", 
    "LootRewardDefModelPresenter", 
    "LootVehicleCompensationRendererModel", 
    "LootVehicleRendererModel", 
    "LootVehicleRewardPresenter", 
    "Money", 
    "NEW_STYLE_FORMATTED_BONUSES", 
    "PREMIUM_ENTITLEMENTS", 
    "ProgressiveRewardStepModel", 
    "R", 
    "RANKED_MODEL_PRESENTERS", 
    "REQ_CRITERIA", 
    "ROYALE_POSTBATTLE_REWARDS_COUNT", 
    "STORE_CONSTANTS", 
    "STYLES_TAGS", 
    "SeniorityAwards", 
    "TMAN_TOKENS", 
    "TOOLTIPS", 
    "VIDEO_TAGS", 
    "Vehicle", 
    "VehicleCompensationModelPresenter", 
    "VehicleCompensationTooltipContent", 
    "ViewFlags", 
    "ZERO_MONEY", 
    "_BONUSES_ORDER", 
    "_COMPENSATION_TOOLTIP_CONTENT_CLASSES", 
    "_COMPENSATION_TOOLTIP_CONTENT_RES_IDS", 
    "_DEFAULT_ALIGN", 
    "_DEFAULT_DISPLAYED_AWARDS_COUNT", 
    "_DEF_CONGRATS_VALIDATORS", 
    "_DEF_MODEL_PRESENTER", 
    "_MAX_PROBABILITY", 
    "_MIN_PROBABILITY", 
    "_MIN_VEHICLE_LVL_BLUEPRINT_AWARD", 
    "_checkAndFillBlueprints", 
    "_fillCrewBookCongratsModel", 
    "_fillVehicleBlueprintCongratsModel", 
    "_getCompensationMoney", 
    "_getProgressiveSteps", 
    "_getProgressiveStepsVO", 
    "_getStyleCDByVehCD", 
    "_getVehicleFromReward", 
    "_getVehiclesWithStyle", 
    "_hasSpecialTag", 
    "_isSpecialStyle", 
    "_isVideoVehicle", 
    "_keySortOrder", 
    "_logger", 
    "_packBlueprints", 
    "absolute_import", 
    "backport", 
    "checkAndFillCustomizations", 
    "checkAndFillItems", 
    "checkAndFillTokens", 
    "checkAndFillVehicles", 
    "dependency", 
    "fillStepsModel", 
    "first", 
    "formatEliteVehicle", 
    "getCrewSkinIconBig", 
    "getLastCongratsIndex", 
    "getLootboxesAwardsPacker", 
    "getNonQuestBonuses", 
    "getPackRentVehiclesAwardPacker", 
    "getProgressiveRewardBonuses", 
    "getProgressiveRewardVO", 
    "getRecruitInfo", 
    "getRewardRendererModelPresenter", 
    "getRewardTooltipContent", 
    "getRewardsBonuses", 
    "getRoyaleAwardsPacker", 
    "getRoyaleBonuses", 
    "getRoyaleBonusesFromDict", 
    "getSeniorityAwardsBonusPacker", 
    "getSeniorityAwardsBonuses", 
    "getSeniorityAwardsVehicles", 
    "getUniqueBlueprints", 
    "getVehicleStrID", 
    "int2roman", 
    "iteritems", 
    "itertools", 
    "itervalues", 
    "localizedFullName", 
    "logging", 
    "makeTooltip", 
    "namedtuple", 
    "prConst", 
    "preparationRewardsCurrency", 
    "range", 
    "splitPremiumDays", 
    "text_styles", 
    "typing"
  ]
}

### gui.impl.auxiliary.rewards_helper.AWARDS_SIZES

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

### gui.impl.auxiliary.rewards_helper.BlueprintBonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLUEPRINTS", 
    "BLUEPRINTS_ANY", 
    "FINAL_BLUEPRINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BlueprintFinalFragmentModelPresenter__itemsCache", 
    "_BlueprintFinalFragmentModelPresenter__vehicle", 
    "_createModel", 
    "_formatModel", 
    "_formatVehicle", 
    "_getRendererType", 
    "_setReward", 
    "validate"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._formatVehicle

- Kind: method
- Signature: (self, vehicle, model, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._setReward

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter.validate

- Kind: method
- Signature: (cls, reward, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "congratsViewModel", 
    "getCongratsViewModelType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel.congratsViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel.getCongratsViewModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "congratsViewModel", 
    "getCongratsViewModelType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel.congratsViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel.getCongratsViewModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BlueprintFragmentRewardPresenter__itemsCache", 
    "_createModel", 
    "_formatModel", 
    "_formatVehicle", 
    "_getRendererType", 
    "_setReward", 
    "_vehicle", 
    "validate"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._formatVehicle

- Kind: method
- Signature: (self, vehicle, model, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._setReward

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter.validate

- Kind: method
- Signature: (cls, reward, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### gui.impl.auxiliary.rewards_helper.BlueprintsBonusSubtypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FINAL_FRAGMENT", 
    "NATION_FRAGMENT", 
    "RANDOM_FRAGMENT", 
    "RANDOM_NATIONAL_FRAGMENT", 
    "UNIVERSAL_FRAGMENT", 
    "USE_CONGRATS", 
    "VEHICLE_FRAGMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBonus"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.PackRentVehiclesAwardComposer"
  ]
}

### gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer"
}

### gui.impl.auxiliary.rewards_helper.CompensationModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createModel", 
    "_formatModel", 
    "_getRendererType"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.CompensationTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.auxiliary.rewards_helper.CompensationTooltipContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationTooltipContent"
}

### gui.impl.auxiliary.rewards_helper.CompensationTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.CompensationTooltipContent"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ADVANCED_SHINE_BLUE", 
    "ADVANCED_SHINE_ORANGE", 
    "SHINE_BLUE_ALIAS", 
    "SHINE_ORANGE_ALIAS", 
    "_initialize", 
    "getAdvancedShineName", 
    "getCongratsSourceId", 
    "getCongratsType", 
    "getShineSwfAlias", 
    "getShowCongrats", 
    "getVehicleImage", 
    "getVehicleIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setAdvancedShineName", 
    "setCongratsSourceId", 
    "setCongratsType", 
    "setShineSwfAlias", 
    "setShowCongrats", 
    "setVehicleImage", 
    "setVehicleIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getAdvancedShineName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getCongratsSourceId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getCongratsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getShineSwfAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getShowCongrats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setAdvancedShineName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setCongratsSourceId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setCongratsType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setShineSwfAlias

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setShowCongrats

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CongratsViewModel"
}

### gui.impl.auxiliary.rewards_helper.CrewBonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CREW_BOOK_BONUSES", 
    "CREW_SKIN_BONUSES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CrewBookModelPresenter__itemsCache", 
    "_createModel", 
    "_formatModel", 
    "_getRendererType", 
    "validate"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter.validate

- Kind: method
- Signature: (cls, reward, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.CrewBookRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "congratsViewModel", 
    "getCongratsViewModelType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.CrewBookRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookRendererModel"
}

### gui.impl.auxiliary.rewards_helper.CrewBookRendererModel.congratsViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookRendererModel"
}

### gui.impl.auxiliary.rewards_helper.CrewBookRendererModel.getCongratsViewModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewBookRendererModel"
}

### gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getRendererType"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
  ]
}

### gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent"
}

### gui.impl.auxiliary.rewards_helper.Currency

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

### gui.impl.auxiliary.rewards_helper.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Currency"
}

### gui.impl.auxiliary.rewards_helper.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Currency"
}

### gui.impl.auxiliary.rewards_helper.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Currency"
}

### gui.impl.auxiliary.rewards_helper.GUI_ITEM_TYPE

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

### gui.impl.auxiliary.rewards_helper.IItemsCache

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

### gui.impl.auxiliary.rewards_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

### gui.impl.auxiliary.rewards_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

### gui.impl.auxiliary.rewards_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

### gui.impl.auxiliary.rewards_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

### gui.impl.auxiliary.rewards_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

### gui.impl.auxiliary.rewards_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

### gui.impl.auxiliary.rewards_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.IItemsCache"
}

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MC_ANIMATION", 
    "SWF_ANIMATION", 
    "_initialize", 
    "getAnimation", 
    "getAnimationSound", 
    "getAnimationType", 
    "setAnimation", 
    "setAnimationSound", 
    "setAnimationType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimationSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimationSound

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimationType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getVisibleFormattedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.BonusNameQuestsBonusComposer"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer.getVisibleFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getCountBefore", 
    "getIconAfter", 
    "getIconBefore", 
    "getLabelAfter", 
    "getLabelBefore", 
    "getTooltipType", 
    "setBonusName", 
    "setCountBefore", 
    "setIconAfter", 
    "setIconBefore", 
    "setLabelAfter", 
    "setLabelBefore", 
    "setTooltipType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getCountBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getIconAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getIconBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getLabelAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getLabelBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setCountBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setIconAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setIconBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setLabelAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setLabelBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setTooltipType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "CREW_SKINS", 
    "VEHICLE", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getCountBefore", 
    "getIconAfter", 
    "getIconBefore", 
    "getIconFrom", 
    "getLabelAfter", 
    "getLabelAlignAfter", 
    "getLabelBefore", 
    "getLabelBeforeStr", 
    "setBonusName", 
    "setCountBefore", 
    "setIconAfter", 
    "setIconBefore", 
    "setIconFrom", 
    "setLabelAfter", 
    "setLabelAlignAfter", 
    "setLabelBefore", 
    "setLabelBeforeStr"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getCountBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelAlignAfter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelBefore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelBeforeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setCountBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelAlignAfter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelBefore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelBeforeStr

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootCongratsTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CONGRAT_TYPE_BLUEPRINT", 
    "CONGRAT_TYPE_BLUEPRINT_PART", 
    "CONGRAT_TYPE_STYLE", 
    "CONGRAT_TYPE_TANKMAN", 
    "CONGRAT_TYPE_VEHICLE", 
    "INIT_CONGRAT_TYPE_AC_EMAIL_CONFIRMATION", 
    "INIT_CONGRAT_TYPE_BATTLE_PASS", 
    "INIT_CONGRAT_TYPE_CREW_BOOKS", 
    "INIT_CONGRAT_TYPE_EPIC_REWARDS", 
    "INIT_CONGRAT_TYPE_PROGRESSIVE_REWARDS", 
    "INIT_CONGRAT_TYPE_USUAL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootCongratsTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootCongratsTypes"
}

### gui.impl.auxiliary.rewards_helper.LootConversionRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIconFrom", 
    "setIconFrom"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootConversionRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootConversionRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootConversionRendererModel.getIconFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootConversionRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootConversionRendererModel.setIconFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootConversionRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "getHasCompensation", 
    "getHighlightType", 
    "getIcon", 
    "getIsEnabled", 
    "getIsEpic", 
    "getIsSmall", 
    "getLabelAlign", 
    "getLabelStr", 
    "getOverlayType", 
    "getRendererType", 
    "getRewardName", 
    "getSpecialAlias", 
    "getTooltipId", 
    "setHasCompensation", 
    "setHighlightType", 
    "setIcon", 
    "setIsEnabled", 
    "setIsEpic", 
    "setIsSmall", 
    "setLabelAlign", 
    "setLabelStr", 
    "setOverlayType", 
    "setRendererType", 
    "setRewardName", 
    "setSpecialAlias", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getHasCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getHighlightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsEpic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getLabelAlign

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getLabelStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getRewardName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setHasCompensation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setHighlightType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsEpic

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setLabelAlign

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setLabelStr

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setRendererType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setRewardName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setSpecialAlias

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootDefRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootRendererTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ANIMATED", 
    "BLUEPRINT_FINAL_FRAGMENT", 
    "COMPENSATION", 
    "CONVERSION", 
    "CREWSKINS_COMPENSATION", 
    "CREW_BOOK", 
    "DEF", 
    "VEHICLE", 
    "VEHICLE_COMPENSATION", 
    "VEHICLE_COMPENSATION_WITHOUT_ANIMATION", 
    "VEHICLE_VIDEO", 
    "VIDEO", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootRendererTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRendererTypes"
}

### gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LootRewardAnimatedModelPresenter__anmRes", 
    "_LootRewardAnimatedModelPresenter__anmType", 
    "_LootRewardAnimatedModelPresenter__soundId", 
    "_createModel", 
    "_formatModel", 
    "_getRendererType"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LootRewardConversionModelPresenter__iconFrom", 
    "_createModel", 
    "_formatModel", 
    "_getRendererType"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_createModel", 
    "_formatModel", 
    "_getRendererType", 
    "_reward", 
    "_setReward", 
    "getModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._setReward

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter.getModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setIsElite", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_compensation_renderer_model.LootCompensationRendererModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "congratsViewModel", 
    "getCongratsViewModelType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel.congratsViewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel.getCongratsViewModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LootVehicleRewardPresenter__itemsCache", 
    "_createModel", 
    "_formatModel", 
    "_formatVehicle", 
    "_getRendererType", 
    "_setReward", 
    "_vehicle"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._formatVehicle

- Kind: method
- Signature: (self, vehicle, model, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._setReward

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter"
}

### gui.impl.auxiliary.rewards_helper.Money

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

### gui.impl.auxiliary.rewards_helper.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.Money"
}

### gui.impl.auxiliary.rewards_helper.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "PR_STATE_NOT_RECEIVED", 
    "PR_STATE_OPENED", 
    "PR_STATE_PROB_MAX", 
    "PR_STATE_PROB_MED", 
    "PR_STATE_PROB_MIN", 
    "PR_STATE_RECEIVED", 
    "PR_TYPE_BIG", 
    "PR_TYPE_BIG_HIDDEN", 
    "PR_TYPE_SMALL", 
    "PR_TYPE_SMALL_HIDDEN", 
    "_initialize", 
    "getHasPreviousStep", 
    "getRewardType", 
    "getStepState", 
    "setHasPreviousStep", 
    "setRewardType", 
    "setStepState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel"
}

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getHasPreviousStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel"
}

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getRewardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel"
}

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getStepState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel"
}

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setHasPreviousStep

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel"
}

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setRewardType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel"
}

### gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setStepState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel"
}

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

### gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.REQ_CRITERIA"
}

### gui.impl.auxiliary.rewards_helper.ROYALE_POSTBATTLE_REWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.rewards_helper.STORE_CONSTANTS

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

### gui.impl.auxiliary.rewards_helper.SeniorityAwards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SeniorityAwards(bonuses, currencies)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "currencies"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.auxiliary.rewards_helper.SeniorityAwards._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

### gui.impl.auxiliary.rewards_helper.SeniorityAwards._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SeniorityAwards object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

### gui.impl.auxiliary.rewards_helper.SeniorityAwards._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SeniorityAwards object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

### gui.impl.auxiliary.rewards_helper.SeniorityAwards.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

### gui.impl.auxiliary.rewards_helper.SeniorityAwards.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.SeniorityAwards"
}

### gui.impl.auxiliary.rewards_helper.TMAN_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS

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

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.TOOLTIPS"
}

### gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createModel", 
    "_formatModel", 
    "_getRendererType", 
    "itemsCache"
  ], 
  "bases": [
    "gui.impl.auxiliary.rewards_helper.CompensationModelPresenter"
  ]
}

### gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._createModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._formatModel

- Kind: method
- Signature: (self, model, ttId, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._getRendererType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter"
}

### gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent"
  ]
}

### gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent"
}

### gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent"
}

### gui.impl.auxiliary.rewards_helper.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.auxiliary.rewards_helper.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.ViewFlags"
}

### gui.impl.auxiliary.rewards_helper._DEFAULT_ALIGN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.auxiliary.rewards_helper._DEFAULT_DISPLAYED_AWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.rewards_helper._MAX_PROBABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.rewards_helper._MIN_PROBABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.rewards_helper._MIN_VEHICLE_LVL_BLUEPRINT_AWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.rewards_helper._checkAndFillBlueprints

- Kind: function
- Signature: (blueprintsList, alwaysVisibleBonuses, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._fillCrewBookCongratsModel

- Kind: function
- Signature: (model, congratsType, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._fillVehicleBlueprintCongratsModel

- Kind: function
- Signature: (vehicle, model, itemsCache, congratsType, showCongrats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._getCompensationMoney

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._getProgressiveSteps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._getProgressiveStepsVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._getStyleCDByVehCD

- Kind: function
- Signature: (vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._getVehicleFromReward

- Kind: function
- Signature: (reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._getVehiclesWithStyle

- Kind: function
- Signature: (styleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._hasSpecialTag

- Kind: function
- Signature: (entity, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._isSpecialStyle

- Kind: function
- Signature: (styleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._isVideoVehicle

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._keySortOrder

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper._logger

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

### gui.impl.auxiliary.rewards_helper._packBlueprints

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.checkAndFillCustomizations

- Kind: function
- Signature: (bonus, alwaysVisibleBonuses, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.checkAndFillItems

- Kind: function
- Signature: (itemsList, alwaysVisibleBonuses, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.checkAndFillTokens

- Kind: function
- Signature: (bonus, alwaysVisibleBonuses, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.checkAndFillVehicles

- Kind: function
- Signature: (bonus, alwaysVisibleBonuses, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.fillStepsModel

- Kind: function
- Signature: (currentStep, probability, maxSteps, hasCompleted, stepsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.formatEliteVehicle

- Kind: function
- Signature: (isElite, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getCrewSkinIconBig

- Kind: function
- Signature: (iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getLastCongratsIndex

- Kind: function
- Signature: (bonuses, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getLootboxesAwardsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getPackRentVehiclesAwardPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getProgressiveRewardBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getProgressiveRewardVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getRewardRendererModelPresenter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getRewardTooltipContent

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getRewardsBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getRoyaleAwardsPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getRoyaleBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getRoyaleBonusesFromDict

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getSeniorityAwardsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getSeniorityAwardsBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getSeniorityAwardsVehicles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getUniqueBlueprints

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.getVehicleStrID

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.localizedFullName

- Kind: function
- Signature: (crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.prConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "REWARD_TYPES", 
    "REWARD_TYPE_BIG", 
    "REWARD_TYPE_BIG_HIDDEN", 
    "REWARD_TYPE_SMALL", 
    "REWARD_TYPE_SMALL_HIDDEN", 
    "STATES", 
    "STATE_NOT_RECEIVED", 
    "STATE_OPENED", 
    "STATE_PROB_MAX", 
    "STATE_PROB_MED", 
    "STATE_PROB_MIN", 
    "STATE_RECEIVED", 
    "WIDGET_LAYOUT", 
    "WIDGET_LAYOUT_H", 
    "WIDGET_LAYOUT_V"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.rewards_helper.preparationRewardsCurrency

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.auxiliary.rewards_helper.range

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

### gui.impl.auxiliary.rewards_helper.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.range"
}

### gui.impl.auxiliary.rewards_helper.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.range"
}

### gui.impl.auxiliary.rewards_helper.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.rewards_helper.range"
}

### gui.impl.auxiliary.rewards_helper.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.range"
}

### gui.impl.auxiliary.rewards_helper.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.range"
}

### gui.impl.auxiliary.rewards_helper.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.rewards_helper.range"
}

### gui.impl.auxiliary.rewards_helper.splitPremiumDays

- Kind: function
- Signature: (days)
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

- gui.impl.auxiliary.rewards_helper.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintBonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._formatVehicle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter._setReward (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter.validate (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentModelPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel.getCongratsViewModelType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel.congratsViewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.BlueprintFinalFragmentRendererModel — INHERITS → gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel.getCongratsViewModelType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel.congratsViewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRendererModel — INHERITS → gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._formatVehicle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter._setReward (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter.validate (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BlueprintFragmentRewardPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BlueprintsBonusSubtypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer._packBonus (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.BonusNameQuestsBonusComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.PackRentVehiclesAwardComposer (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CompensationModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CompensationModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CompensationModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CompensationModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CompensationModelPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CompensationTooltipContent — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CompensationTooltipContent — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.CompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.CompensationTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getAdvancedShineName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getCongratsSourceId (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getCongratsType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getShineSwfAlias (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getShowCongrats (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleImage (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setAdvancedShineName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setCongratsSourceId (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setCongratsType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setShineSwfAlias (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setShowCongrats (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleImage (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CongratsViewModel.setVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CongratsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewBonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter.validate (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookModelPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewBookRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CrewBookRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CrewBookRendererModel.getCongratsViewModelType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewBookRendererModel — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.CrewBookRendererModel.congratsViewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.CrewBookRendererModel — INHERITS → gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationModelPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.CompensationModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.CrewSkinsCompensationTooltipContent — INHERITS → gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.Currency — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Currency.convertExternal (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Currency — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Currency — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.IItemsCache — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.IItemsCache.fini (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.IItemsCache — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.IItemsCache.init (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.IItemsCache — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.IItemsCache — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.IItemsCache.update (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.IItemsCache.items (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.IItemsCache — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimation (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimationSound (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.getAnimationType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimation (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimationSound (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel.setAnimationType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootAnimatedRendererModel — INHERITS → gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer.getVisibleFormattedBonuses (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxBonusComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.BonusNameQuestsBonusComposer (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getBonusName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.getTooltipType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setBonusName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel.setTooltipType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxCompensationTooltipTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.getVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel.setVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootBoxVehicleCompensationTooltipModel — INHERITS → gui.impl.gen.view_models.views.loot_box_compensation_tooltip_model.LootBoxCompensationTooltipModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getBonusName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getIconFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelAlignAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.getLabelBeforeStr (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setBonusName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setCountBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setIconFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelAlignAfter (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelBefore (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel.setLabelBeforeStr (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCompensationRendererModel — INHERITS → gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootCongratsTypes — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootCongratsTypes._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootCongratsTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootConversionRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootConversionRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootConversionRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootConversionRendererModel.getIconFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootConversionRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootConversionRendererModel.setIconFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootConversionRendererModel — INHERITS → gui.impl.gen.view_models.views.loot_box_view.loot_animated_renderer_model.LootAnimatedRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getHasCompensation (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getHighlightType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIcon (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsEnabled (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsEpic (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getIsSmall (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getLabelAlign (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getLabelStr (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getOverlayType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getRewardName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getSpecialAlias (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.getTooltipId (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setHasCompensation (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setHighlightType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIcon (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsEnabled (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsEpic (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setIsSmall (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setLabelAlign (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setLabelStr (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setOverlayType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setRewardName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setSpecialAlias (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootDefRendererModel.setTooltipId (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootDefRendererModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootRendererTypes — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRendererTypes._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRendererTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardConversionModelPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.LootRewardAnimatedModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter._setReward (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter.getModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.getVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setIsElite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel.setVehicleType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleCompensationRendererModel — INHERITS → gui.impl.gen.view_models.views.loot_box_view.loot_compensation_renderer_model.LootCompensationRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel.getCongratsViewModelType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel.congratsViewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.LootVehicleRendererModel — INHERITS → gui.impl.gen.view_models.views.loot_box_view.loot_def_renderer_model.LootDefRendererModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._formatVehicle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter._setReward (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.LootVehicleRewardPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.LootRewardDefModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money._Money__convert (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money._copy (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money._setValue (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.apply (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.copy (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.exchange (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.get (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.getCurrency (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.getNegative (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.getPositive (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.getShortage (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.getSignValue (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.hasMoney (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.isCompound (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.isDefined (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.isSet (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.items (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.iterallitems (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.iteritems (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.makeFrom (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.makeMoney (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.replace (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.replaceAll (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.toAbs (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.toDict (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.toDictsList (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.toNonNegative (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.Money.toSignDict (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.Money.bpcoin (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.Money.credits (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.Money.crystal (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.Money.currencies (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.Money.equipCoin (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.Money.eventCoin (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.Money.gold (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getHasPreviousStep (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getRewardType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.getStepState (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setHasPreviousStep (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setRewardType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel.setStepState (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ProgressiveRewardStepModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.SeniorityAwards._asdict (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.SeniorityAwards._make (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.SeniorityAwards._replace (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.SeniorityAwards.bonuses (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.SeniorityAwards.currencies (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.SeniorityAwards — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.level (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._createModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._formatModel (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter._getRendererType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationModelPresenter — INHERITS → gui.impl.auxiliary.rewards_helper.CompensationModelPresenter (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent._initialize (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.VehicleCompensationTooltipContent — INHERITS → gui.impl.auxiliary.tooltips.compensation_tooltip.CompensationTooltipContent (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.ViewFlags — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.prConst — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper.range — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.range._newrange__getitem_slice (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.range — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.range.count (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.range — DECLARES_METHOD → gui.impl.auxiliary.rewards_helper.range.index (Runtime class dictionary)
- gui.impl.auxiliary.rewards_helper.range — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.range.start (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.range — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.range.step (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.range — DECLARES_PROPERTY → gui.impl.auxiliary.rewards_helper.range.stop (Runtime property descriptor)
- gui.impl.auxiliary.rewards_helper.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.impl.auxiliary.rewards_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.auxiliary.rewards_helper — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.auxiliary.rewards_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper — IMPORTS → itertools (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.auxiliary.rewards_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:28Z | runtime_introspection | Read-only REPL inventory: 396 symbols and 346 relationships.
- 2026-12-13T12:20:30Z | runtime_introspection | Read-only REPL inventory: 396 symbols and 346 relationships.
