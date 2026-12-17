# story_mode.gui.battle_control.controllers.equipments_items runtime API

- Module: story_mode.gui.battle_control.controllers.equipments_items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:58Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_control.controllers.equipments_items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY", 
    "ANIMATION_TYPES", 
    "AbilityItem", 
    "AbilityReplayItem", 
    "BigWorld", 
    "CGF", 
    "CTRL_MODE_NAME", 
    "DISTRACTION_ABILITY", 
    "DISTRACTION_ABILITY_ACTIVATE_SOUND", 
    "DISTRACTION_ABILITY_CANCEL_SOUND", 
    "DISTRACTION_ABILITY_SET_SOUND", 
    "DistractionAbilityItem", 
    "IAppLoader", 
    "List", 
    "MapCaseMode", 
    "Math", 
    "RECON_ABILITY", 
    "RECON_ABILITY_ACTIVATE_SOUND", 
    "RECON_ABILITY_CANCEL_SOUND", 
    "RECON_ABILITY_DEACTIVATE_SOUND", 
    "RECON_ABILITY_ENGINE_START_SOUND", 
    "RECON_ABILITY_ENGINE_STOP_SOUND", 
    "RECON_ABILITY_SET_SOUND", 
    "ReconAbilityItem", 
    "SCC_AIRSTRIKE_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY_HARD", 
    "SMN_ARCADE_ARTILLERY_ACTIVATE_SOUND", 
    "SMN_ARCADE_ARTILLERY_DEACTIVATE_SOUND", 
    "SMN_ARCADE_ARTILLERY_DESTROYER_SOUND", 
    "SMN_ARCADE_ARTILLERY_SET_SOUND", 
    "SMN_ARCADE_ARTILLERY_STATE_GROUP", 
    "SMN_ARCADE_ARTILLERY_STATE_IN", 
    "SMN_ARCADE_ARTILLERY_STATE_OUT", 
    "SMReconAbilityEntityComponent", 
    "SMStrategicAbilityItem", 
    "SMStrategicMapCaseControlMode", 
    "STAGES", 
    "SccAirstrikeAbilityItem", 
    "SccReplayAirstrikeAbilityItem", 
    "SoundGroups", 
    "StoryModeArcadeMinefieldControlMode", 
    "VIEW_ALIAS", 
    "ViewKey", 
    "_EQUIPMENT_STAGE_DESTROYER_SHOOTING", 
    "_SMN_ARCADE_ARTILLERY_DESTROYER_ITEMS", 
    "_SMN_ARCADE_ARTILLERY_ITEMS", 
    "_SmnArcadeArtilleryBaseItem", 
    "_SmnArcadeArtilleryDestroyerItem", 
    "_SmnArcadeArtilleryItem", 
    "_SmnRefillEquipmentItem", 
    "_SmnReplayArcadeArtilleryDestroyerItem", 
    "_SmnReplayArcadeArtilleryItem", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "equipment_ctrl", 
    "math", 
    "partial", 
    "register", 
    "registerEquipmentItem", 
    "typing"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.ABILITY_ON_COOLDOWN_ACTIVATION_ERROR_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.ANIMATION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CENTER_COUNTER", 
    "DARK_COLOR_TRANSFORM", 
    "FILL_PARTIALLY", 
    "GREEN_GLOW_HIDE", 
    "GREEN_GLOW_SHOW", 
    "MOVE_GREEN_BAR_DOWN", 
    "MOVE_GREEN_BAR_UP", 
    "MOVE_ORANGE_BAR_DOWN", 
    "MOVE_ORANGE_BAR_UP", 
    "NONE", 
    "SHOW_COUNTER_GREEN", 
    "SHOW_COUNTER_ORANGE", 
    "TIMER_INVISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_playSoundAndChangeState", 
    "canActivate", 
    "getAimingControlMode", 
    "getTimeRemaining"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem._playSoundAndChangeState

- Kind: method
- Signature: (self, sound, final)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sound", 
      "final"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.getTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.DISTRACTION_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.DISTRACTION_ABILITY_ACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.DISTRACTION_ABILITY_CANCEL_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.DISTRACTION_ABILITY_SET_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_PREFAB_URL", 
    "update"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_ACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_CANCEL_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_DEACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_ENGINE_START_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_ENGINE_STOP_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.RECON_ABILITY_SET_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PREFAB_URL", 
    "_activateMapCase", 
    "_changeControlMode", 
    "_onSMReconEntityCreated", 
    "_turnOffMapCase", 
    "appLoader", 
    "becomeReady", 
    "canDeactivate", 
    "clear", 
    "getAnimationType", 
    "isInCooldown", 
    "isInPreparing", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._activateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._changeControlMode

- Kind: method
- Signature: (mode, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mode"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._onSMReconEntityCreated

- Kind: method
- Signature: (self, entityId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._turnOffMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.becomeReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem"
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.canDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.isInPreparing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SCC_AIRSTRIKE_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SCC_AIRSTRIKE_ABILITY_HARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_ACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_DEACTIVATE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_DESTROYER_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_SET_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_STATE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_STATE_IN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SMN_ARCADE_ARTILLERY_STATE_OUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onSMReconAbilitySpottedVehicles", 
    "onSMReconEntityCreated", 
    "set_spottedVehiclesIDs"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent.set_spottedVehiclesIDs

- Kind: method
- Signature: (self, prevValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevValues"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/SMReconAbilityEntityComponent.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PREFAB_URL", 
    "_cancelPreviousMode", 
    "_loadPrefab", 
    "_onPrefabLoaded", 
    "_removePrefab", 
    "_updateVisual", 
    "clear", 
    "getAimingControlMode", 
    "updateMapCase"
  ], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.AbilityItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._cancelPreviousMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._loadPrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._onPrefabLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._removePrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._updateVisual

- Kind: method
- Signature: (self, stage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "offset"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:Math.Vector2>"
    ], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/avatar_input_handler/control_modes.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.STAGES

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

### story_mode.gui.battle_control.controllers.equipments_items.SccAirstrikeAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem", 
    "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.SccReplayAirstrikeAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.StoryModeArcadeMinefieldControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items._EQUIPMENT_STAGE_DESTROYER_SHOOTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryDestroyerItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryDestroyerItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem"
  ]
}

### story_mode.gui.battle_control.controllers.equipments_items.partial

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

### story_mode.gui.battle_control.controllers.equipments_items.register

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
    "filename": "story_mode/scripts/client/story_mode/gui/battle_control/controllers/equipments_items.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_control.controllers.equipments_items.registerEquipmentItem

- Kind: function
- Signature: (equipmentName, itemCls, replayItemCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "equipmentName", 
      "itemCls", 
      "replayItemCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 197, 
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

- story_mode.gui.battle_control.controllers.equipments_items.ANIMATION_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.AbilityItem._playSoundAndChangeState (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.canActivate (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.getAimingControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.AbilityItem.getTimeRemaining (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem.getAimingControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.AbilityReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.DistractionAbilityItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.List — INHERITS → __builtin__.list (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._activateMapCase (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._changeControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._onSMReconEntityCreated (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem._turnOffMapCase (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.canDeactivate (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.clear (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.getAnimationType (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.isInCooldown (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.isInPreparing (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.updateMapCase (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — DECLARES_PROPERTY → story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem.becomeReady (Runtime property descriptor)
- story_mode.gui.battle_control.controllers.equipments_items.ReconAbilityItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent.set_spottedVehiclesIDs (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMReconAbilityEntityComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._cancelPreviousMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._loadPrefab (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._onPrefabLoaded (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._removePrefab (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem._updateVisual (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.clear (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.getAimingControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem.updateMapCase (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items.AbilityItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode._createCamera (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode.enable (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items.SMStrategicMapCaseControlMode — INHERITS → AvatarInputHandler.MapCaseMode.MapCaseControlMode (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.STAGES — INHERITS → constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.STAGES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SccAirstrikeAbilityItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items.SMStrategicAbilityItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SccAirstrikeAbilityItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SccReplayAirstrikeAbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.SccReplayAirstrikeAbilityItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.StoryModeArcadeMinefieldControlMode — INHERITS → AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryDestroyerItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryDestroyerItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem.getAimingControlMode (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem — DECLARES_METHOD → story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem.update (Runtime class dictionary)
- story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryDestroyerItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryDestroyerItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items._SmnArcadeArtilleryBaseItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items._SmnReplayArcadeArtilleryItem — INHERITS → story_mode.gui.battle_control.controllers.equipments_items._SmnRefillEquipmentItem (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → AvatarInputHandler.MapCaseMode (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → CGF (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → Math (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → SoundGroups (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → math (Runtime module namespace reference)
- story_mode.gui.battle_control.controllers.equipments_items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:58Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 94 relationships.
