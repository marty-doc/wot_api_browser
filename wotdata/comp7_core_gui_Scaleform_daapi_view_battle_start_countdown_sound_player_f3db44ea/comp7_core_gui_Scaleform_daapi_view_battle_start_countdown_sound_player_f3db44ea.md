# comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player runtime API

- Module: comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:41Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COUNTDOWN_STATE", 
    "Comp7StartTimerSoundPlayer", 
    "StartCountdownSoundPlayer", 
    "VEHICLE_SELECTION_BLOCK_DELAY", 
    "absolute_import"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.COUNTDOWN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setCountdown"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/start_countdown_sound_player.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StartCountdownSoundPlayer__checkNotReplay", 
    "_StartCountdownSoundPlayer__playSound", 
    "_StartCountdownSoundPlayer__updateSound", 
    "setCountdown"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/start_countdown_sound_player.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/start_countdown_sound_player.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/start_countdown_sound_player.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/start_countdown_sound_player.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.VEHICLE_SELECTION_BLOCK_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.COUNTDOWN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer.setCountdown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.Comp7StartTimerSoundPlayer — INHERITS → gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__checkNotReplay (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__playSound (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer._StartCountdownSoundPlayer__updateSound (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer — DECLARES_METHOD → comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer.setCountdown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.start_countdown_sound_player.StartCountdownSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:41Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
