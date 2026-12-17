# fun_random.gui.impl.lobby.feature.fun_random_battle_results_view runtime API

- Module: fun_random.gui.impl.lobby.feature.fun_random_battle_results_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:48Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FUN_BATTLE_RESULTS_SOUND_SPACE", 
    "FunPostBattleResultsWindow", 
    "FunRandomBattleResultsEnv", 
    "FunRandomBattleResultsView", 
    "IBattleResultsService", 
    "IConnectionManager", 
    "ViewImpl", 
    "ViewSettings", 
    "WindowFlags", 
    "WindowImpl", 
    "absolute_import", 
    "collectBattleResultsSoundEnv", 
    "dependency", 
    "typing"
  ]
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FUN_BATTLE_RESULTS_SOUND_SPACE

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunPostBattleResultsWindow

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getLastWinStatus"
  ], 
  "bases": [
    "gui.sounds.ambients.BattleResultsEnv"
  ]
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/sounds/ambients.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_FunRandomBattleResultsView__battleResults", 
    "_FunRandomBattleResultsView__connectionMgr", 
    "_FunRandomBattleResultsView__onClose", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "arenaUniqueID", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "getDynamicSoundEnv", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._FunRandomBattleResultsView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.getDynamicSoundEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/feature/fun_random_battle_results_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowFlags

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl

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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl", 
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

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl"
}

### fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.collectBattleResultsSoundEnv

- Kind: function
- Signature: (arenaGuiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/shared/fun_system_factory.py", 
    "first_line": 64, 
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

- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunPostBattleResultsWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsEnv — INHERITS → gui.sounds.ambients.BattleResultsEnv (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._FunRandomBattleResultsView__onClose (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.getDynamicSoundEnv (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.arenaUniqueID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.FunRandomBattleResultsView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.postResult (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.requestResults (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.disconnect (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.initiateConnection (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isConnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isDisconnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.isStandalone (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setLastLogin (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.areaID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.availableHosts (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.connectionMethod (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.databaseID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.lastLoginName (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.loginName (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.peripheryID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.serverUserName (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager.url (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createPopOver (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.flags (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.layoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.model (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.proxy (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onClosed (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl._onMinimize (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.cascade (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.center (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_METHOD → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.move (Runtime class dictionary)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.area (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — DECLARES_PROPERTY → fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl.windowModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.feature.fun_random_battle_results_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:48Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 97 relationships.
