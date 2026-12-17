# gui.impl.lobby.battle_results.random_battle_results_view runtime API

- Module: gui.impl.lobby.battle_results.random_battle_results_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:55Z
- Symbols: 229
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.random_battle_results_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BattleAchievementsSubPresenter", 
    "BattleResultsEnv", 
    "DailyTabs", 
    "FlagWindow", 
    "IBattleResultsService", 
    "IBlurController", 
    "IConnectionManager", 
    "ICustomizationService", 
    "IHangarSpace", 
    "IRoutableView", 
    "ImmediateSceneBlurConfig", 
    "PostBattleResultsWindow", 
    "R", 
    "RANDOM_BATTLE_RESULTS_SOUND_SPACE", 
    "RandomBattleResultsSubPresenter", 
    "RandomBattleResultsView", 
    "RandomBattleResultsViewModel", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_logger", 
    "dependency", 
    "getLobbyStateMachine", 
    "getProgressionCategoriesPresenters", 
    "logging", 
    "partial", 
    "showDailyQuests", 
    "typing"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BattleAchievementsSubPresenter__setAchievementsResults", 
    "createToolTipContent", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults

- Kind: method
- Signature: (self, achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievement"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_achievements.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_achievements.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_achievements.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/battle_achievements.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._clearMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/ambients.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.DailyTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.FlagWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "iconType", 
      "sortDirection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IBlurController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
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
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace"
}

### gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRouterModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/routable_view.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ImmediateSceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.PostBattleResultsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.RANDOM_BATTLE_RESULTS_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getViewModelType"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/random_sub_presenter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_POST_BATTLE_BLUR_SETTINGS_KEY", 
    "_RandomBattleResultsView__battleResults", 
    "_RandomBattleResultsView__blurCtrl", 
    "_RandomBattleResultsView__c11nService", 
    "_RandomBattleResultsView__connectionMgr", 
    "_RandomBattleResultsView__createFlagWindow", 
    "_RandomBattleResultsView__hangarSpace", 
    "_RandomBattleResultsView__localStorage", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_onClose", 
    "_onLoading", 
    "_onOpenMissions", 
    "arenaUniqueID", 
    "blur", 
    "createContextMenu", 
    "createToolTipContent", 
    "getLocalStorage", 
    "getRouterModel", 
    "saveLocalStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.lobby_state_machine.routable_view.IRoutableView"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._RandomBattleResultsView__createFlagWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onOpenMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.blur

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.getLocalStorage

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.getRouterModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.saveLocalStorage

- Kind: method
- Signature: (cls, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/random_battle_results_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "FINANCIAL_REPORT", 
    "OVERVIEW", 
    "PROGRESSION", 
    "TEAMS_STATISTICS", 
    "_initialize", 
    "additionalBonus", 
    "baseCaptureInfo", 
    "battleInfo", 
    "financialReport", 
    "getAchievements", 
    "getAchievementsType", 
    "getAdditionalBonusType", 
    "getBaseCaptureInfoType", 
    "getBattleInfoType", 
    "getDetailedPersonalEfficiency", 
    "getDetailedPersonalEfficiencyType", 
    "getFinancialReportType", 
    "getPathToPlugins", 
    "getPathToPluginsType", 
    "getPlayerSatisfactionType", 
    "getRouterType", 
    "getTeamStatsType", 
    "onClose", 
    "onOpenMissions", 
    "playerSatisfaction", 
    "router", 
    "setAchievements", 
    "setDetailedPersonalEfficiency", 
    "setPathToPlugins", 
    "teamStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.additionalBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.baseCaptureInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.battleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.financialReport

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAdditionalBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getBaseCaptureInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getBattleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getDetailedPersonalEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getFinancialReportType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPathToPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPathToPluginsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPlayerSatisfactionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getRouterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getTeamStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.playerSatisfaction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.router

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setDetailedPersonalEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setPathToPlugins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/random/random_battle_results_view_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.teamStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent"
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl"
}

### gui.impl.lobby.battle_results.random_battle_results_view._logger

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

### gui.impl.lobby.battle_results.random_battle_results_view.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.getProgressionCategoriesPresenters

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.random_battle_results_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.random_battle_results_view.showDailyQuests

- Kind: function
- Signature: (subTab=, questId=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subTab", 
      "questId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 233, 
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

- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter._BattleAchievementsSubPresenter__setAchievementsResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter.packBattleResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleAchievementsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.BattleResultsEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.DailyTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.FlagWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.postResult (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IBlurController — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBlurController.createBlur (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBlurController — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.disconnect (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isConnected (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.areaID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.databaseID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.loginName (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager.url (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.IRoutableView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.ImmediateSceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.PostBattleResultsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAchievementsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getAdditionalBonusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getBaseCaptureInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getBattleInfoType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getDetailedPersonalEfficiencyType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getFinancialReportType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPathToPluginsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getPlayerSatisfactionType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getRouterType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.getTeamStatsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setDetailedPersonalEfficiency (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.setPathToPlugins (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.additionalBonus (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.baseCaptureInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.battleInfo (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.financialReport (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.playerSatisfaction (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.router (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel.teamStats (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._RandomBattleResultsView__createFlagWindow (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onClose (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView._onOpenMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.getLocalStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.getRouterModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.saveLocalStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.arenaUniqueID (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.blur (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.RandomBattleResultsView — INHERITS → gui.lobby_state_machine.routable_view.IRoutableView (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.random_battle_results_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.random_battle_results_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_results.random_battle_results_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.impl.lobby.battle_results.random_battle_results_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.random_battle_results_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.battle_results.random_battle_results_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:55Z | runtime_introspection | Read-only REPL inventory: 229 symbols and 229 relationships.
