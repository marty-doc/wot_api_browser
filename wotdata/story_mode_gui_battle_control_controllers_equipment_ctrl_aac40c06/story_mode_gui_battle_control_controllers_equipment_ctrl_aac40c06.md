# story_mode.gui.battle_control.controllers.equipment_ctrl runtime API

- Module: story_mode.gui.battle_control.controllers.equipment_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:58Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.controllers.equipment_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ABILITY_CANT_ACTIVATE_SOUND", 
    "ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY", 
    "ABILITY_ON_COOLDOWN_SOUND", 
    "ARENA_BONUS_TYPE", 
    "EquipmentsReplayPlayer", 
    "Optional", 
    "RECON_ABILITY", 
    "STAGES", 
    "SoundGroups", 
    "StoryModeEquipmentsController", 
    "StoryModeReplayEquipmentsController", 
    "TYPE_CHECKING", 
    "Tuple", 
    "absolute_import", 
    "avatar_getter", 
    "equipment_ctrl", 
    "register"
  ]
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.ABILITY_CANT_ACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.ABILITY_ON_COOLDOWN_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.ARENA_BONUS_TYPE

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

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_EquipmentsReplayPlayer__callbackID", 
    "_EquipmentsReplayPlayer__callbackTimeID", 
    "_EquipmentsReplayPlayer__percentGetters", 
    "_EquipmentsReplayPlayer__percents", 
    "_EquipmentsReplayPlayer__tick", 
    "_EquipmentsReplayPlayer__tickInSeconds", 
    "_EquipmentsReplayPlayer__timeGetters", 
    "_EquipmentsReplayPlayer__timeLoop", 
    "_EquipmentsReplayPlayer__timeLoopInSeconds", 
    "_EquipmentsReplayPlayer__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "setEquipment"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tag", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.setEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.RECON_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVATING", 
    "DEACTIVATING", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.EQUIPMENT_STAGES", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_doChangeSetting"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController._doChangeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeReplayEquipmentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
    "story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController"
  ]
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### story_mode.gui.battle_control.controllers.equipment_ctrl.register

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
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipment_ctrl.py", 
    "first_line": 50, 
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

- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.canActivate (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSetting (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.clear (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.createItem (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer.setEquipment (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.EquipmentsReplayPlayer — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.STAGES — INHERITS → constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.STAGES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController._doChangeSetting (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeReplayEquipmentsController — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeReplayEquipmentsController — INHERITS → story_mode.gui.battle_control.controllers.equipment_ctrl.StoryModeEquipmentsController (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipment_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipment_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipment_ctrl — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:58Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 22 relationships.
