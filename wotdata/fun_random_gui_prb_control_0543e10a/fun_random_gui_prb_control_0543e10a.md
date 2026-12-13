# fun_random.gui.prb_control runtime API

- Module: fun_random.gui.prb_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:28Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### fun_random.gui.prb_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "FunAssetPacksMixin", 
    "FunBattleResultStatsCtrl", 
    "FunPrbInviteHtmlTextFormatter", 
    "FunRandomProgressionTooltipView", 
    "FunRandomStorage", 
    "ModeSelectorTooltipsConstants", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "R", 
    "absolute_import", 
    "entities", 
    "formatters", 
    "makeQueueName", 
    "registerBattleResultStatsCtrl", 
    "registerFunRandomOthersPrbParams", 
    "registerModeNameKwargsGetterByBonusType", 
    "registerModeNameKwargsGetterByPrb", 
    "registerModeNameKwargsGetterByQueue", 
    "registerModeSelectorTooltips", 
    "registerPrbInviteHtmlFormatter", 
    "registerPrbStorage", 
    "registerPrebattleConditionIconGetter", 
    "storages"
  ]
}

### fun_random.gui.prb_control.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.prb_control.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

### fun_random.gui.prb_control.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

### fun_random.gui.prb_control.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunAssetPacksMixin"
}

### fun_random.gui.prb_control.FunBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

### fun_random.gui.prb_control.FunBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunBattleResultStatsCtrl"
}

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FunPrbInviteHtmlTextFormatter__getDetailedModeName", 
    "_FunPrbInviteHtmlTextFormatter__hasAnyVehicle", 
    "_FunPrbInviteHtmlTextFormatter__itemsCache", 
    "_getTitle", 
    "canAcceptInvite", 
    "getIconPath", 
    "updateTooltips"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__getDetailedModeName

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__hasAnyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._getTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.canAcceptInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.getIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

### fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.updateTooltips

- Kind: method
- Signature: (self, invite, canAccept, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter"
}

### fun_random.gui.prb_control.FunRandomProgressionTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FunRandomProgressionTooltipView__invalidateAll", 
    "_FunRandomProgressionTooltipView__invalidateTimer", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.prb_control.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

### fun_random.gui.prb_control.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

### fun_random.gui.prb_control.FunRandomProgressionTooltipView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

### fun_random.gui.prb_control.FunRandomProgressionTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

### fun_random.gui.prb_control.FunRandomProgressionTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.prb_control.FunRandomProgressionTooltipView"
}

### fun_random.gui.prb_control.FunRandomStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FunRandomStorage__funRandomController", 
    "isModeSelected"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.SessionStorage"
  ]
}

### fun_random.gui.prb_control.FunRandomStorage.isModeSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.FunRandomStorage"
}

### fun_random.gui.prb_control.ModeSelectorTooltipsConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CALENDAR_TOOLTIP", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "DISABLED_TOOLTIP", 
    "EPIC_BATTLE_CALENDAR_TOOLTIP", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "FUN_RANDOM_CALENDAR_TOOLTIP", 
    "FUN_RANDOM_REWARDS", 
    "MAPBOX_CALENDAR_TOOLTIP", 
    "NOT_SUITABLE_VEHICLES_TOOLTIP", 
    "RANDOM_BP_PAUSED_TOOLTIP", 
    "RANKED_BATTLES_BONUS_TOOLTIP", 
    "RANKED_BATTLES_EFFICIENCY_TOOLTIP", 
    "RANKED_BATTLES_LEAGUE_TOOLTIP", 
    "RANKED_BATTLES_POSITION_TOOLTIP", 
    "RANKED_BATTLES_RANK_TOOLTIP", 
    "RANKED_CALENDAR_DAY_INFO_TOOLTIP", 
    "RANKED_STEP_TOOLTIP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.prb_control.ModeSelectorTooltipsConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.prb_control.ModeSelectorTooltipsConstants"
}

### fun_random.gui.prb_control.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### fun_random.gui.prb_control.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### fun_random.gui.prb_control.makeQueueName

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerBattleResultStatsCtrl

- Kind: function
- Signature: (bonusType, itemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerFunRandomOthersPrbParams

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerModeNameKwargsGetterByBonusType

- Kind: function
- Signature: (bonusType, prbModeNameKwargsKwargsGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerModeNameKwargsGetterByPrb

- Kind: function
- Signature: (prbType, prbModeNameKwargsKwargsGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerModeNameKwargsGetterByQueue

- Kind: function
- Signature: (queueType, queueModeNameKwargsKwargsGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerModeSelectorTooltips

- Kind: function
- Signature: (simpleTooltipIds, contentTooltipsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerPrbInviteHtmlFormatter

- Kind: function
- Signature: (prbType, formatterCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerPrbStorage

- Kind: function
- Signature: (name, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.prb_control.registerPrebattleConditionIconGetter

- Kind: function
- Signature: (bonusType, prebattleConditionIconGetter)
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

- fun_random.gui.prb_control.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random.gui.prb_control.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.prb_control.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.prb_control.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.prb_control.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.prb_control.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.prb_control.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.prb_control.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.prb_control.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.prb_control.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.prb_control.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.prb_control.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.prb_control.FunBattleResultStatsCtrl.clear (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.prb_control.FunBattleResultStatsCtrl.getResults (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.prb_control.FunBattleResultStatsCtrl.getVO (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.prb_control.FunBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.prb_control.FunBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — DECLARES_METHOD → fun_random.gui.prb_control.FunBattleResultStatsCtrl.setResults (Runtime class dictionary)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — DECLARES_PROPERTY → fun_random.gui.prb_control.FunBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.FunBattleResultStatsCtrl — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — DECLARES_METHOD → fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__getDetailedModeName (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — DECLARES_METHOD → fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._FunPrbInviteHtmlTextFormatter__hasAnyVehicle (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — DECLARES_METHOD → fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter._getTitle (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — DECLARES_METHOD → fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.canAcceptInvite (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — DECLARES_METHOD → fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.getIconPath (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — DECLARES_METHOD → fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter.updateTooltips (Runtime class dictionary)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.FunPrbInviteHtmlTextFormatter — INHERITS → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — DECLARES_METHOD → fun_random.gui.prb_control.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — DECLARES_METHOD → fun_random.gui.prb_control.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — DECLARES_METHOD → fun_random.gui.prb_control.FunRandomProgressionTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — DECLARES_METHOD → fun_random.gui.prb_control.FunRandomProgressionTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — DECLARES_PROPERTY → fun_random.gui.prb_control.FunRandomProgressionTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomProgressionTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.prb_control.FunRandomStorage — DECLARES_METHOD → fun_random.gui.prb_control.FunRandomStorage.isModeSelected (Runtime class dictionary)
- fun_random.gui.prb_control.FunRandomStorage — INHERITS → gui.prb_control.storages.local_storage.SessionStorage (Runtime class __bases__)
- fun_random.gui.prb_control.ModeSelectorTooltipsConstants — DECLARES_METHOD → fun_random.gui.prb_control.ModeSelectorTooltipsConstants._initialize (Runtime class dictionary)
- fun_random.gui.prb_control.ModeSelectorTooltipsConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.prb_control — IMPORTS → fun_random.gui.prb_control.entities (Runtime module namespace reference)
- fun_random.gui.prb_control — IMPORTS → fun_random.gui.prb_control.formatters (Runtime module namespace reference)
- fun_random.gui.prb_control — IMPORTS → fun_random.gui.prb_control.storages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:28Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 45 relationships.
