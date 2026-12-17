# gui.Scaleform.daapi.view.lobby.strongholds.sound_controller runtime API

- Module: gui.Scaleform.daapi.view.lobby.strongholds.sound_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:17Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SoundEffectsId", 
    "_StrongholdSoundController", 
    "absolute_import", 
    "g_strongholdSoundController", 
    "sf_lobby"
  ]
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACTIVATE_ADDITIONAL_BRIEFING", 
    "ACTIVATE_BATTLE_PAYMENTS", 
    "ACTIVATE_DEFENCE_PERIOD", 
    "ACTIVATE_EVACUATION", 
    "ACTIVATE_HEAVY_TRUCKS", 
    "ACTIVATE_MILITARY_MANEUVERS", 
    "ACTIVATE_REQUISITION", 
    "ACTIVATE_SPECIALMISSION", 
    "ACTIVATE_TACTICAL_TRAINING", 
    "BATTLE_ROOM_TIMER_ALERT", 
    "CS_ANIMATION_DIVISION_DOWN", 
    "CS_ANIMATION_DIVISION_UP", 
    "CS_ANIMATION_DIVISION_UP_ALT", 
    "CS_ANIMATION_LEAGUE_DOWN", 
    "CS_ANIMATION_LEAGUE_UP", 
    "DEACTIVATE_DEFENCE_PERIOD", 
    "DYN_SQUAD_STARTING_DYNAMIC_PLATOON", 
    "EARN_CREDITS", 
    "EARN_CREDITS_GOLD", 
    "EARN_CRYSTAL", 
    "EARN_DEFAULT_SOUND", 
    "EARN_EQUIP_COIN", 
    "EARN_EVENT_COIN", 
    "EARN_GOLD", 
    "END_BUILDING_PROCESS_POSTFIX", 
    "ENEMY_DIRECTION_HOVER", 
    "ENEMY_DIRECTION_SELECTED", 
    "FORT_CLAN_WAR_DECLARED", 
    "MY_DIRECTION_SELECTED", 
    "RUDY_DOG", 
    "SELECT_RADIAL_BUTTON", 
    "SPEND_CREDITS", 
    "SPEND_CREDITS_GOLD", 
    "SPEND_CRYSTAL", 
    "SPEND_DEFAULT_SOUND", 
    "SPEND_EVENT_COIN", 
    "SPEND_GOLD", 
    "TRANSPORT_APPROVE", 
    "TRANSPORT_ENTER", 
    "TRANSPORT_EXIT", 
    "TRANSPORT_FIRST_STEP", 
    "TRANSPORT_NEXT_STEP", 
    "_FORT_CLAN_WAR_RESULT_PREFIX", 
    "getEndBuildingProcess", 
    "getFortClanWarResult"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId.getEndBuildingProcess

- Kind: method
- Signature: (cls, buildingID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "buildingID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/SoundEffectsId.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId.getFortClanWarResult

- Kind: method
- Signature: (cls, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResult"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/SoundEffectsId.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StrongholdSoundController__playSound", 
    "app", 
    "fini", 
    "init", 
    "playBattleRoomTimerAlert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController._StrongholdSoundController__playSound

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/strongholds/sound_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.app

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/strongholds/sound_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/strongholds/sound_controller.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.playBattleRoomTimerAlert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/strongholds/sound_controller.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.g_strongholdSoundController

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController"
}

### gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId.getEndBuildingProcess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId.getFortClanWarResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.SoundEffectsId — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController._StrongholdSoundController__playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.playBattleRoomTimerAlert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController.app (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.strongholds.sound_controller — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.lobby.strongholds.sound_controller._StrongholdSoundController (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:17Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
