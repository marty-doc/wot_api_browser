# gui.impl.battle.battle_notifier.battle_notifier_view runtime API

- Module: gui.impl.battle.battle_notifier.battle_notifier_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:59Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_notifier.battle_notifier_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ArenaType", 
    "BattleNotifierView", 
    "BattleNotifierViewModel", 
    "Currency", 
    "IGameplayLogic", 
    "R", 
    "ResultEnum", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_collectResults", 
    "_formatters", 
    "_logger", 
    "_randomBattleResults", 
    "absolute_import", 
    "dependency", 
    "deque", 
    "getVehicleClassFromVehicleType", 
    "getVehicleType", 
    "logging"
  ]
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BattleNotifierView__arenaLoaded", 
    "_BattleNotifierView__onPrebattleStateReached", 
    "_BattleNotifierView__onResultShown", 
    "_BattleNotifierView__prebattleStateReached", 
    "_BattleNotifierView__resultsQueue", 
    "_BattleNotifierView__uiReadyForData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillComponentModel", 
    "_finalize", 
    "_initialize", 
    "_sendNotificationData", 
    "addBattleResults", 
    "arenaLoadCompleted", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._BattleNotifierView__onPrebattleStateReached

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._BattleNotifierView__onResultShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._fillComponentModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._sendNotificationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.addBattleResults

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView"
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getBattleResult", 
    "getBattleStartTime", 
    "getCreditsAmount", 
    "getCrystalAmount", 
    "getExperienceAmount", 
    "getMapName", 
    "getVehicleClass", 
    "getVehicleName", 
    "getVehicleTier", 
    "onResultShown", 
    "setBattleResult", 
    "setBattleStartTime", 
    "setCreditsAmount", 
    "setCrystalAmount", 
    "setExperienceAmount", 
    "setMapName", 
    "setVehicleClass", 
    "setVehicleName", 
    "setVehicleTier"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getBattleResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getBattleStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getCreditsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getCrystalAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getExperienceAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getMapName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setBattleResult

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setBattleStartTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setCreditsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setCrystalAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setExperienceAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setMapName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleClass

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleTier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_notifier/battle_notifier_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ResultEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "VICTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl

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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings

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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings", 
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

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

### gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings"
}

### gui.impl.battle.battle_notifier.battle_notifier_view._collectResults

- Kind: function
- Signature: (message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view._logger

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

### gui.impl.battle.battle_notifier.battle_notifier_view._randomBattleResults

- Kind: function
- Signature: (message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/battle/battle_notifier/battle_notifier_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_notifier.battle_notifier_view.getVehicleClassFromVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.battle.battle_notifier.battle_notifier_view.getVehicleType

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5092, 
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

- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getBattleResult (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getBattleStartTime (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getCreditsAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getCrystalAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getExperienceAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getMapName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleClass (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.getVehicleTier (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setBattleResult (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setBattleStartTime (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setCreditsAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setCrystalAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setExperienceAmount (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setMapName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleClass (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel.setVehicleTier (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._BattleNotifierView__onPrebattleStateReached (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._BattleNotifierView__onResultShown (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._fillComponentModel (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._finalize (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._initialize (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView._sendNotificationData (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.addBattleResults (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.arenaLoadCompleted (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — DECLARES_PROPERTY → gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.BattleNotifierView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.Currency — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.Currency — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.Currency — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.start (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.stop (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic.tick (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ResultEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings — DECLARES_METHOD → gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.battle_notifier.battle_notifier_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_notifier.battle_notifier_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.battle_notifier.battle_notifier_view — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.impl.battle.battle_notifier.battle_notifier_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.battle_notifier.battle_notifier_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:59Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 82 relationships.
