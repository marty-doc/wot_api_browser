# visual_script_client.battle_hud_block runtime API

- Module: visual_script_client.battle_hud_block
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:08Z
- Symbols: 87
- Resources: 0

## Runtime symbols

### visual_script_client.battle_hud_block

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ASPECT", 
    "BattleHUDEventMeta", 
    "BattleHUDMeta", 
    "BigWorld", 
    "Block", 
    "IBattleSessionProvider", 
    "Math", 
    "Meta", 
    "OnShowMessage", 
    "SLOT_TYPE", 
    "ShowVehicleErrorMessage", 
    "absolute_import", 
    "dependency", 
    "dependencyImporter", 
    "errorVScript", 
    "helpers"
  ]
}

### visual_script_client.battle_hud_block.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hud_block.BattleHUDEventMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "blockIcon"
  ], 
  "bases": [
    "visual_script_client.battle_hud_block.BattleHUDMeta"
  ]
}

### visual_script_client.battle_hud_block.BattleHUDEventMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDEventMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.BattleHUDMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_avatar", 
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.battle_hud_block.BattleHUDMeta._avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta"
}

### visual_script_client.battle_hud_block.BattleHUDMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.BattleHUDMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.BattleHUDMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.BattleHUDMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.BattleHUDMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.battle_hud_block.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "editorType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "slotType", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "fun"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Block", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.IBattleSessionProvider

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

### visual_script_client.battle_hud_block.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider"
}

### visual_script_client.battle_hud_block.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.IBattleSessionProvider", 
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

### visual_script_client.battle_hud_block.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hud_block.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.Meta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/block.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.OnShowMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OnShowMessage__onShowPlayerMessageByCode", 
    "_OnShowMessage__onShowPlayerMessageByKey", 
    "_OnShowMessage__onShowVehicleErrorByKey", 
    "_OnShowMessage__onShowVehicleMessageByCode", 
    "_OnShowMessage__onShowVehicleMessageByKey", 
    "active", 
    "onFinishScript", 
    "onStartScript", 
    "validate"
  ], 
  "bases": [
    "visual_script_client.battle_hud_block.BattleHUDEventMeta", 
    "visual_script.block.Block"
  ]
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByCode

- Kind: method
- Signature: (self, code, postfix, targetID, attackerID, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "postfix", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "ignoreMessages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleErrorByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByCode

- Kind: method
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "postfix", 
      "entityID", 
      "extra", 
      "equipmentID", 
      "ignoreMessages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.OnShowMessage.active

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage"
}

### visual_script_client.battle_hud_block.OnShowMessage.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.OnShowMessage.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.OnShowMessage.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.OnShowMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.battle_hud_block.ShowVehicleErrorMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.battle_hud_block.BattleHUDEventMeta"
  ]
}

### visual_script_client.battle_hud_block.ShowVehicleErrorMessage._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.battle_hud_block.ShowVehicleErrorMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/battle_hud_block.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dependency.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.battle_hud_block.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "owner", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/misc.py", 
    "first_line": 75, 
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

- visual_script_client.battle_hud_block.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.BattleHUDEventMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDEventMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDEventMeta — INHERITS → visual_script_client.battle_hud_block.BattleHUDMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDMeta.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDMeta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDMeta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_METHOD → visual_script_client.battle_hud_block.BattleHUDMeta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.BattleHUDMeta — DECLARES_PROPERTY → visual_script_client.battle_hud_block.BattleHUDMeta._avatar (Runtime property descriptor)
- visual_script_client.battle_hud_block.BattleHUDMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._getInitParams (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._getSlots (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block._writeLog (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.blockId (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.captionText (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.planName (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.validate (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — DECLARES_METHOD → visual_script_client.battle_hud_block.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.battle_hud_block.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.exit (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.getCtx (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.start (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.stop (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_METHOD → visual_script_client.battle_hud_block.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.battleCache (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.dynamic (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.invitations (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — DECLARES_PROPERTY → visual_script_client.battle_hud_block.IBattleSessionProvider.shared (Runtime property descriptor)
- visual_script_client.battle_hud_block.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockColor (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockModule (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.blockName (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.initParams (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — DECLARES_METHOD → visual_script_client.battle_hud_block.Meta.mode (Runtime class dictionary)
- visual_script_client.battle_hud_block.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByCode (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowPlayerMessageByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleErrorByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByCode (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage._OnShowMessage__onShowVehicleMessageByKey (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage.onFinishScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage.onStartScript (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.OnShowMessage.validate (Runtime class dictionary)
- visual_script_client.battle_hud_block.OnShowMessage — DECLARES_PROPERTY → visual_script_client.battle_hud_block.OnShowMessage.active (Runtime property descriptor)
- visual_script_client.battle_hud_block.OnShowMessage — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hud_block.OnShowMessage — INHERITS → visual_script_client.battle_hud_block.BattleHUDEventMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage — DECLARES_METHOD → visual_script_client.battle_hud_block.ShowVehicleErrorMessage._execute (Runtime class dictionary)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.battle_hud_block.ShowVehicleErrorMessage — INHERITS → visual_script_client.battle_hud_block.BattleHUDEventMeta (Runtime class __bases__)
- visual_script_client.battle_hud_block — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.battle_hud_block — IMPORTS → Math (Runtime module namespace reference)
- visual_script_client.battle_hud_block — IMPORTS → helpers (Runtime module namespace reference)
- visual_script_client.battle_hud_block — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:08Z | runtime_introspection | Read-only REPL inventory: 87 symbols and 90 relationships.
