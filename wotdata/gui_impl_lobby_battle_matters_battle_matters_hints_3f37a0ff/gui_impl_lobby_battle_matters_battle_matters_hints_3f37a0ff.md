# gui.impl.lobby.battle_matters.battle_matters_hints runtime API

- Module: gui.impl.lobby.battle_matters.battle_matters_hints
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:56Z
- Symbols: 230
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.battle_matters_hints

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleMattersHintsHelper", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "EntryPointHint", 
    "FUNCTIONAL_FLAG", 
    "FightBtnMultiShowHint", 
    "GUICommonEvent", 
    "IBattleMattersController", 
    "IEventsCache", 
    "IGlobalListener", 
    "IItemsCache", 
    "IS_DEVELOPMENT", 
    "ISettingsCache", 
    "ISettingsCore", 
    "ITutorialLoader", 
    "OnceOnlyHints", 
    "QUEUE_TYPE", 
    "R", 
    "TUTORIAL_TRIGGER_TYPES", 
    "TutorialEvent", 
    "_BMManualTriggeredHint", 
    "absolute_import", 
    "backport", 
    "battle_selector_items", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "getLobbyStateMachine", 
    "typing"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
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

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_BattleMattersHintsHelper__addHintsListeners", 
    "_BattleMattersHintsHelper__checkHints", 
    "_BattleMattersHintsHelper__getDefaultHints", 
    "_BattleMattersHintsHelper__onAccountBecomeNonPlayer", 
    "_BattleMattersHintsHelper__onAccountBecomePlayer", 
    "_BattleMattersHintsHelper__onDisconnected", 
    "_BattleMattersHintsHelper__onSettingsSyncCompleted", 
    "_BattleMattersHintsHelper__onStateChanged", 
    "_BattleMattersHintsHelper__removeHintsListeners", 
    "_BattleMattersHintsHelper__settingsCache", 
    "_BattleMattersHintsHelper__startHints", 
    "_BattleMattersHintsHelper__stopHints", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__addHintsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__checkHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__getDefaultHints

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onSettingsSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__removeHintsListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__startHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__stopHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONTROL_NAME", 
    "_EntryPointHint__checkHint", 
    "_EntryPointHint__itemsCache", 
    "_HINT_NAME", 
    "_getHintSettings", 
    "_getTutorialTriggers", 
    "_isReadyToShow", 
    "_onEventsCacheSyncCompleted", 
    "_onItemFound", 
    "_onStart", 
    "_onStop"
  ], 
  "bases": [
    "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._EntryPointHint__checkHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._getHintSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._getTutorialTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._isReadyToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._onEventsCacheSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._onItemFound

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._onStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CONTROL_NAME", 
    "_FightBtnMultiShowHint__checkFightBtnHint", 
    "_FightBtnMultiShowHint__isDevBattle", 
    "_FightBtnMultiShowHint__isReadyToFightInArena", 
    "_FightBtnMultiShowHint__onAvatarBecomePlayer", 
    "_FightBtnMultiShowHint__onPrbDispatcherCreated", 
    "_FightBtnMultiShowHint__subscribeToStateChanges", 
    "_FightBtnMultiShowHint__visibleStateChanged", 
    "_HINT_NAME", 
    "_checkControlConditions", 
    "_getHintSettings", 
    "_isReadyToShow", 
    "_onEventsCacheSyncCompleted", 
    "_onStart", 
    "_onStop", 
    "canBeShownInFuture", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__checkFightBtnHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__isDevBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__isReadyToFightInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__onPrbDispatcherCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__subscribeToStateChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__visibleStateChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._checkControlConditions

- Kind: method
- Signature: (self, componentIsEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._getHintSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._isReadyToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._onEventsCacheSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._onStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint.canBeShownInFuture

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.GUICommonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LOBBY_VIEW_LOADED", 
    "LOBBY_VIEW_LOADING"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache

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

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache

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

### gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.QUEUE_TYPE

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

### gui.impl.lobby.battle_matters.battle_matters_hints.TUTORIAL_TRIGGER_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLICK_OUTSIDE_TYPE", 
    "CLICK_TYPE", 
    "DISABLED", 
    "ENABLED", 
    "ENABLED_CHANGE", 
    "ESCAPE", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.TutorialEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "IMPORTANT_HINT_SHOWING", 
    "ON_ANIMATION_COMPLETE", 
    "ON_COMPONENT_FOUND", 
    "ON_COMPONENT_LOST", 
    "ON_TRIGGER_ACTIVATED", 
    "START_TRAINING", 
    "STOP_TRAINING", 
    "UPDATE_TUTORIAL_HINTS", 
    "getState"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints.TutorialEvent.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints.TutorialEvent"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "CONTROL_NAME", 
    "_BMManualTriggeredHint__addTutorialListeners", 
    "_BMManualTriggeredHint__checkControlOnScene", 
    "_BMManualTriggeredHint__removeTutorialListeners", 
    "_BMManualTriggeredHint__setTriggers", 
    "_HINT_NAME", 
    "_battleMattersController", 
    "_checkControlConditions", 
    "_eventsCache", 
    "_getHintSettings", 
    "_getTutorialTriggers", 
    "_hide", 
    "_isReadyToShow", 
    "_onEventsCacheSyncCompleted", 
    "_onItemFound", 
    "_onItemLost", 
    "_onStart", 
    "_onStop", 
    "_onTriggerActivated", 
    "_settingsCore", 
    "_show", 
    "_tutorialLoader", 
    "canBeShownInFuture", 
    "getName", 
    "isShown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._BMManualTriggeredHint__addTutorialListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._BMManualTriggeredHint__checkControlOnScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._BMManualTriggeredHint__removeTutorialListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._BMManualTriggeredHint__setTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._checkControlConditions

- Kind: method
- Signature: (self, componentIsEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._getHintSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._getTutorialTriggers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._isReadyToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onEventsCacheSyncCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onItemFound

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onItemLost

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onTriggerActivated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.canBeShownInFuture

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.isShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.battle_matters.battle_matters_hints.getLobbyStateMachine

- Kind: function
- Signature: ()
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

- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__addHintsListeners (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__checkHints (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__getDefaultHints (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onSettingsSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__onStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__removeHintsListeners (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__startHints (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper._BattleMattersHintsHelper__stopHints (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.BattleMattersHintsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._EntryPointHint__checkHint (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._getHintSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._getTutorialTriggers (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._isReadyToShow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._onEventsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._onItemFound (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._onStart (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint._onStop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.EntryPointHint — INHERITS → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__checkFightBtnHint (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__isDevBattle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__isReadyToFightInArena (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__onAvatarBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__onPrbDispatcherCreated (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__subscribeToStateChanges (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._FightBtnMultiShowHint__visibleStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._checkControlConditions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._getHintSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._isReadyToShow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._onEventsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._onStart (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint._onStop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint.canBeShownInFuture (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — INHERITS → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.FightBtnMultiShowHint — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.GUICommonEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.delSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.getSectionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.getVersion (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.isSynced (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.setSectionSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.setSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.setVersion (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.settings (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.refuse (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.run (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.stop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.gui (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.hintsManager (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.isRunning (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader.tutorialID (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_hints.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.TUTORIAL_TRIGGER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints.TutorialEvent — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints.TutorialEvent.getState (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints.TutorialEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._BMManualTriggeredHint__addTutorialListeners (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._BMManualTriggeredHint__checkControlOnScene (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._BMManualTriggeredHint__removeTutorialListeners (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._BMManualTriggeredHint__setTriggers (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._checkControlConditions (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._getHintSettings (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._getTutorialTriggers (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._hide (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._isReadyToShow (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onEventsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onItemFound (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onItemLost (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onStart (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onStop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._onTriggerActivated (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint._show (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.canBeShownInFuture (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.getName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.isShown (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.start (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint.stop (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_hints._BMManualTriggeredHint — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_hints — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.battle_matters.battle_matters_hints — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_hints — IMPORTS → gui.Scaleform.daapi.view.lobby.header.battle_selector_items (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_hints — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_hints — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_hints — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_hints — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:56Z | runtime_introspection | Read-only REPL inventory: 230 symbols and 236 relationships.
