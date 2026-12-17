# gui.battle_control.controllers.hit_direction_ctrl.pulls runtime API

- Module: gui.battle_control.controllers.hit_direction_ctrl.pulls
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:20Z
- Symbols: 125
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.hit_direction_ctrl.pulls

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ARTY_HIT_PREDICTION_EPSILON_YAW", 
    "ArtyHitPredictionPull", 
    "BaseHitPull", 
    "BigWorld", 
    "DAMAGE_INDICATOR", 
    "GUI_SETTINGS", 
    "HIT_FLAGS", 
    "HIT_INDICATOR_MAX_ON_SCREEN", 
    "HitDamagePull", 
    "HitDirection", 
    "IBattleSessionProvider", 
    "ISettingsCore", 
    "PREDICTION_INDICATOR_MAX_ON_SCREEN", 
    "SoundGroups", 
    "_AGGREGATED_HIT_BITS", 
    "absolute_import", 
    "almostZero", 
    "avatar_getter", 
    "dependency", 
    "math", 
    "partial", 
    "range", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ARTY_HIT_PREDICTION_EPSILON_YAW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ArtyHitPredictionPull__angleDelta", 
    "_ArtyHitPredictionPull__hasHitNear", 
    "_ArtyHitPredictionPull__hitSounds", 
    "_ArtyHitPredictionPull__pollIsFull", 
    "_compareHits", 
    "_createPull", 
    "_hitShown", 
    "clear", 
    "hitNeedPostponed"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._ArtyHitPredictionPull__hasHitNear

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._ArtyHitPredictionPull__pollIsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._compareHits

- Kind: method
- Signature: (self, hitData, newHitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitData", 
      "newHitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._createPull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._hitShown

- Kind: method
- Signature: (self, hit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull.hitNeedPostponed

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_BaseHitPull__callbackIDs", 
    "_BaseHitPull__postponedHits", 
    "_BaseHitPull__tryShowPostponedHit", 
    "_compareHits", 
    "_createPull", 
    "_hitShown", 
    "_pull", 
    "_tickToHideHit", 
    "addHit", 
    "clear", 
    "clearHideCallback", 
    "clearHideCallbacks", 
    "findHit", 
    "findPostponedHit", 
    "getHit", 
    "getNextHit", 
    "hideAllHits", 
    "hideHit", 
    "hitNeedPostponed", 
    "invalidateSettings", 
    "isValidHit", 
    "postponedHit", 
    "redraw", 
    "removePostponedHit", 
    "setIndicator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._BaseHitPull__tryShowPostponedHit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._compareHits

- Kind: method
- Signature: (self, hitData, newHitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitData", 
      "newHitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._createPull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._hitShown

- Kind: method
- Signature: (self, hit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._tickToHideHit

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.addHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clearHideCallback

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clearHideCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.findHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.findPostponedHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.getHit

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.getNextHit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hideAllHits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hideHit

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hitNeedPostponed

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.isValidHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.postponedHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.redraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.removePostponedHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.setIndicator

- Kind: method
- Signature: (self, indicatorProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicatorProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.DAMAGE_INDICATOR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANIMATION", 
    "DAMAGE_VALUE", 
    "DYNAMIC_INDICATOR", 
    "PRESET_ALLIES", 
    "PRESET_CRITS", 
    "TYPE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HP_DAMAGE", 
    "IS_ALLAY", 
    "IS_BATTLE_CONSUMABLES", 
    "IS_BLOCKED", 
    "IS_CRITICAL", 
    "IS_HIGH_EXPLOSIVE", 
    "IS_NON_PLAYER_ATTACK_REASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HIT_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HitDamagePull__sessionProvider", 
    "_compareHits", 
    "_createPull", 
    "invalidateSettings", 
    "isValidHit", 
    "setIndicator", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull._compareHits

- Kind: method
- Signature: (self, hitData, newHitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitData", 
      "newHitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull._createPull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.invalidateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.isValidHit

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.setIndicator

- Kind: method
- Signature: (self, indicatorProxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicatorProxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/pulls.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HitDirection__hitData", 
    "_HitDirection__idx", 
    "_HitDirection__indicator", 
    "_HitDirection__isShown", 
    "_HitDirection__startTime", 
    "clear", 
    "getHitData", 
    "getIndex", 
    "getIndicator", 
    "getStartTime", 
    "getTimeLeft", 
    "hide", 
    "isShown", 
    "redraw", 
    "setIndicator", 
    "show"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getHitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getIndicator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.isShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.redraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.setIndicator

- Kind: method
- Signature: (self, indicator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indicator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hitData", 
      "extend"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/base.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.PREDICTION_INDICATOR_MAX_ON_SCREEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls._AGGREGATED_HIT_BITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.almostZero

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "val", 
      "epsilon"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0004"
    ], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.partial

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

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range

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

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.pulls.range"
}

### gui.battle_control.controllers.hit_direction_ctrl.pulls.viewvalues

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

- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._ArtyHitPredictionPull__hasHitNear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._ArtyHitPredictionPull__pollIsFull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull._hitShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull.hitNeedPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ArtyHitPredictionPull — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._BaseHitPull__tryShowPostponedHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._hitShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull._tickToHideHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.addHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clearHideCallback (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.clearHideCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.findHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.findPostponedHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.getHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.getNextHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hideAllHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hideHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.hitNeedPostponed (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.isValidHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.postponedHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.redraw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.removePostponedHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.DAMAGE_INDICATOR — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HIT_FLAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull._compareHits (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull._createPull (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.isValidHit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.pulls.BaseHitPull (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getHitData (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getStartTime (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.getTimeLeft (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.hide (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.isShown (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.redraw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.setIndicator (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection.show (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDirection — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.range.count (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.pulls.range.index (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.range.start (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.range.step (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range — DECLARES_PROPERTY → gui.battle_control.controllers.hit_direction_ctrl.pulls.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.pulls.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.pulls — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.battle_control.controllers.hit_direction_ctrl.pulls — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.pulls — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.pulls — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.pulls — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.pulls — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:20Z | runtime_introspection | Read-only REPL inventory: 125 symbols and 123 relationships.
