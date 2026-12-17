# tutorial.gui.Scaleform.effects_player runtime API

- Module: tutorial.gui.Scaleform.effects_player
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:48Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### tutorial.gui.Scaleform.effects_player

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ApplicationEffect", 
    "EffectsPlayer", 
    "GUIEffect", 
    "GUIEffectScope", 
    "GuiEventType", 
    "ITutorialLoader", 
    "SetCriteriaEffect", 
    "SetTriggerEffect", 
    "ShowChainHint", 
    "ShowOnceOnlyHint", 
    "TUTORIAL_TRIGGER_TYPES", 
    "_ACTION_TO_TRIGGER_TYPE", 
    "_GUI_EVENT_TO_TRIGGER_TYPE", 
    "_logger", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

### tutorial.gui.Scaleform.effects_player.ApplicationEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ApplicationEffect__tutorialLoader", 
    "_app", 
    "_getContainer", 
    "_getTutorialLayout", 
    "clear", 
    "setApplication"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.GUIEffect"
  ]
}

### tutorial.gui.Scaleform.effects_player.ApplicationEffect._getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ApplicationEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ApplicationEffect._getTutorialLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ApplicationEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ApplicationEffect.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ApplicationEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ApplicationEffect.setApplication

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ApplicationEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_effects", 
    "cancel", 
    "clear", 
    "filterByName", 
    "isStillRunning", 
    "iterEffects", 
    "play", 
    "stop", 
    "stopAll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.cancel

- Kind: method
- Signature: (self, scopeType, scopeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scopeType", 
      "scopeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.filterByName

- Kind: method
- Signature: (self, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16487, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.isStillRunning

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectName", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.iterEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.play

- Kind: method
- Signature: (self, effectName, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectName", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectName", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.EffectsPlayer.stopAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.EffectsPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.GUIEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "cancel", 
    "clear", 
    "isStillRunning", 
    "play", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.effects_player.GUIEffect.cancel

- Kind: method
- Signature: (self, scopeType, scopeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scopeType", 
      "scopeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.GUIEffect.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.GUIEffect.isStillRunning

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.GUIEffect.play

- Kind: method
- Signature: (self, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.GUIEffect.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.GUIEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.GUIEffectScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMPONENT", 
    "SCENE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.effects_player.GuiEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLICK", 
    "CLICK_OUTSIDE", 
    "DISABLE", 
    "ENABLE", 
    "ENABLED_CHANGE", 
    "ESC", 
    "VISIBLE_CHANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

### tutorial.gui.Scaleform.effects_player.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.gui.Scaleform.effects_player.ITutorialLoader"
}

### tutorial.gui.Scaleform.effects_player.SetCriteriaEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "play"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
  ]
}

### tutorial.gui.Scaleform.effects_player.SetCriteriaEffect.play

- Kind: method
- Signature: (self, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.SetCriteriaEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.SetTriggerEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_triggersByItem", 
    "play", 
    "stop"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
  ]
}

### tutorial.gui.Scaleform.effects_player.SetTriggerEffect.play

- Kind: method
- Signature: (self, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.SetTriggerEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.SetTriggerEffect.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.SetTriggerEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ShowChainHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_hintsDict", 
    "cancel", 
    "isStillRunning", 
    "play", 
    "stop"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.ApplicationEffect"
  ]
}

### tutorial.gui.Scaleform.effects_player.ShowChainHint.cancel

- Kind: method
- Signature: (self, scopeType, scopeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowChainHint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "scopeType", 
      "scopeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ShowChainHint.isStillRunning

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowChainHint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ShowChainHint.play

- Kind: method
- Signature: (self, effectData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowChainHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ShowChainHint.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowChainHint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "stop"
  ], 
  "bases": [
    "tutorial.gui.Scaleform.effects_player.ShowChainHint"
  ]
}

### tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "effectSubType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/tutorial/gui/Scaleform/effects_player.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.gui.Scaleform.effects_player.TUTORIAL_TRIGGER_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### tutorial.gui.Scaleform.effects_player._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### tutorial.gui.Scaleform.effects_player.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### tutorial.gui.Scaleform.effects_player.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### tutorial.gui.Scaleform.effects_player.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.gui.Scaleform.effects_player.ApplicationEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ApplicationEffect._getContainer (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ApplicationEffect._getTutorialLayout (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ApplicationEffect.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ApplicationEffect.setApplication (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ApplicationEffect — INHERITS → tutorial.gui.Scaleform.effects_player.GUIEffect (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.EffectsPlayer.cancel (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.EffectsPlayer.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.EffectsPlayer.filterByName (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.EffectsPlayer.isStillRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.EffectsPlayer.iterEffects (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.EffectsPlayer.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.EffectsPlayer.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.EffectsPlayer.stopAll (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.EffectsPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.GUIEffectScope — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.GUIEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.GUIEffect.cancel (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.GUIEffect.clear (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.GUIEffect.isStillRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.GUIEffect.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.GUIEffect.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.GUIEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.GuiEventType — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ITutorialLoader.init (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ITutorialLoader.run (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.effects_player.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.effects_player.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.effects_player.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.effects_player.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — DECLARES_PROPERTY → tutorial.gui.Scaleform.effects_player.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.gui.Scaleform.effects_player.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.SetCriteriaEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.SetCriteriaEffect.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.SetCriteriaEffect — INHERITS → tutorial.gui.Scaleform.effects_player.ApplicationEffect (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.SetTriggerEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.SetTriggerEffect.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.SetTriggerEffect — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.SetTriggerEffect.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.SetTriggerEffect — INHERITS → tutorial.gui.Scaleform.effects_player.ApplicationEffect (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.ShowChainHint — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ShowChainHint.cancel (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowChainHint — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ShowChainHint.isStillRunning (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowChainHint — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ShowChainHint.play (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowChainHint — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ShowChainHint.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowChainHint — INHERITS → tutorial.gui.Scaleform.effects_player.ApplicationEffect (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint — DECLARES_METHOD → tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint.stop (Runtime class dictionary)
- tutorial.gui.Scaleform.effects_player.ShowOnceOnlyHint — INHERITS → tutorial.gui.Scaleform.effects_player.ShowChainHint (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.TUTORIAL_TRIGGER_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- tutorial.gui.Scaleform.effects_player — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- tutorial.gui.Scaleform.effects_player — IMPORTS → helpers.dependency (Runtime module namespace reference)
- tutorial.gui.Scaleform.effects_player — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:48Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 51 relationships.
