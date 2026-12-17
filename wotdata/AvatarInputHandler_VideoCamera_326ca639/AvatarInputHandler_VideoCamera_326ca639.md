# AvatarInputHandler.VideoCamera runtime API

- Module: AvatarInputHandler.VideoCamera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:21Z
- Symbols: 217
- Resources: 0

## Runtime symbols

### AvatarInputHandler.VideoCamera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AimingSystems", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "DetachedTurret", 
    "GUI", 
    "IBattleSessionProvider", 
    "ICamera", 
    "KeySensor", 
    "Keys", 
    "Math", 
    "Matrix", 
    "TimeDeltaMeter", 
    "Vector3", 
    "VideoCamera", 
    "_AlignerToLand", 
    "_Inertia", 
    "_InertiaScalar", 
    "_VehicleBounder", 
    "_VehiclePicker", 
    "absolute_import", 
    "collideDynamicAndStatic", 
    "dependency", 
    "division", 
    "gui_event_dispatcher", 
    "isPlayerAvatar", 
    "math", 
    "math_utils", 
    "time", 
    "viewitems"
  ]
}

### AvatarInputHandler.VideoCamera.CTRL_MODE_NAME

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

### AvatarInputHandler.VideoCamera.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### AvatarInputHandler.VideoCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.VideoCamera.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.VideoCamera.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_DetachedTurret__checkIsBeingPulled", 
    "_DetachedTurret__createAndAttachStickers", 
    "_DetachedTurret__getModels", 
    "_DetachedTurret__prepareModelAssembler", 
    "allTurrets", 
    "changeAppearanceVisibility", 
    "drawEdge", 
    "hide", 
    "isAlive", 
    "onActivated", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onStaticCollision", 
    "playDetachmentEffects", 
    "prerequisites", 
    "reload", 
    "removeEdge", 
    "set_isCollidingWithWorld", 
    "set_isUnderWater", 
    "show", 
    "showDamageFromShot", 
    "stopDetachmentEffects", 
    "update"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__checkIsBeingPulled

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__createAndAttachStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__getModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__prepareModelAssembler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.changeAppearanceVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.drawEdge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.onActivated

- Kind: method
- Signature: (self, collisions, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collisions", 
      "effects"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "energy", 
      "point", 
      "normal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.playDetachmentEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effect"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "static"
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.removeEdge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.set_isCollidingWithWorld

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.set_isUnderWater

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.showDamageFromShot

- Kind: method
- Signature: (self, points, effectsIndex, prefabEffectsIndex, shellVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "points", 
      "effectsIndex", 
      "prefabEffectsIndex", 
      "shellVelocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.stopDetachmentEffects

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "forceDelete", 
      "effects"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.DetachedTurret.update

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.DetachedTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effects"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/DetachedTurret.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.IBattleSessionProvider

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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider"
}

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.IBattleSessionProvider", 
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

### AvatarInputHandler.VideoCamera.ICamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "applyDistantImpulse", 
    "applyImpulse", 
    "autoUpdate", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getConfigValue", 
    "getReasonsAffectCameraDirectly", 
    "getUserConfigValue", 
    "setUserConfigValue", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VideoCamera.ICamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulseValue", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulse", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.autoUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.VideoCamera.ICamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.VideoCamera.ICamera.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.ICamera.update

- Kind: method
- Signature: (self, dx, dy, dz, updatedByKeyboard)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.ICamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz", 
      "updatedByKeyboard"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.KeySensor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addVelocity", 
    "evaluateSensitivityKeys", 
    "handleKeyEvent", 
    "reset", 
    "resetKeys", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VideoCamera.KeySensor.addVelocity

- Kind: method
- Signature: (self, velocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "velocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.KeySensor.evaluateSensitivityKeys

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.KeySensor.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.KeySensor.reset

- Kind: method
- Signature: (self, defaultVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultVelocity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.KeySensor.resetKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.KeySensor.update

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.KeySensor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### AvatarInputHandler.VideoCamera.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

### AvatarInputHandler.VideoCamera.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

### AvatarInputHandler.VideoCamera.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

### AvatarInputHandler.VideoCamera.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

### AvatarInputHandler.VideoCamera.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

### AvatarInputHandler.VideoCamera.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

### AvatarInputHandler.VideoCamera.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Matrix"
}

### AvatarInputHandler.VideoCamera.TimeDeltaMeter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VideoCamera.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.TimeDeltaMeter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AvatarInputHandler.VideoCamera.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

### AvatarInputHandler.VideoCamera.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

### AvatarInputHandler.VideoCamera.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

### AvatarInputHandler.VideoCamera.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

### AvatarInputHandler.VideoCamera.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.VideoCamera.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

### AvatarInputHandler.VideoCamera.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

### AvatarInputHandler.VideoCamera.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

### AvatarInputHandler.VideoCamera.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.VideoCamera.Vector3"
}

### AvatarInputHandler.VideoCamera.VideoCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_VideoCamera__calcCurrentDeltaAdjusted", 
    "_VideoCamera__calcFov", 
    "_VideoCamera__clampPR", 
    "_VideoCamera__clampYPR", 
    "_VideoCamera__getAlignedToPointPosition", 
    "_VideoCamera__getLookAtYPR", 
    "_VideoCamera__getMovementDirections", 
    "_VideoCamera__inertialMovement", 
    "_VideoCamera__processBindToVehicleKey", 
    "_VideoCamera__resetSenses", 
    "_VideoCamera__simpleMovement", 
    "_VideoCamera__switchBind", 
    "_VideoCamera__toggleView", 
    "_VideoCamera__updateSenses", 
    "_alignHeightUpdate", 
    "_checkSpaceBounds", 
    "_handleCollision", 
    "_handleKeySwitches", 
    "_handleMoveAndSensitivityKeys", 
    "_readCfg", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readZoomSettings", 
    "_setupCameraViewProvider", 
    "_update", 
    "applyImpulse", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "getBasisMProv", 
    "getCameraTransition", 
    "getReasonsAffectCameraDirectly", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "position", 
    "resetMovement", 
    "setViewMatrix"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__calcFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__clampPR

- Kind: method
- Signature: (self, ypr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ypr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__clampYPR

- Kind: method
- Signature: (self, ypr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ypr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getAlignedToPointPosition

- Kind: method
- Signature: (self, rotationMat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rotationMat"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getLookAtYPR

- Kind: method
- Signature: (self, lookAtPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lookAtPosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getMovementDirections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__inertialMovement

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__processBindToVehicleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__resetSenses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__simpleMovement

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__switchBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__toggleView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__updateSenses

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._alignHeightUpdate

- Kind: method
- Signature: (self, currentPosition, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentPosition", 
      "shift"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._checkSpaceBounds

- Kind: method
- Signature: (self, startPos, endPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPos", 
      "endPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._handleCollision

- Kind: method
- Signature: (self, vel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._handleKeySwitches

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._handleMoveAndSensitivityKeys

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._readCfg

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._readMovementSettings

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._readRotationSettings

- Kind: method
- Signature: (self, configDataSec, rotationMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "configDataSec", 
      "rotationMappings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._readZoomSettings

- Kind: method
- Signature: (self, configDataSec, zoomMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "configDataSec", 
      "zoomMappings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._setupCameraViewProvider

- Kind: method
- Signature: (self, yprRotation, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "yprRotation", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulse", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.getAlignerToLandClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.getBasisMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.getCameraTransition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera"
}

### AvatarInputHandler.VideoCamera.VideoCamera.resetMovement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.VideoCamera.setViewMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera.VideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._AlignerToLand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "MIN_HEIGHT", 
    "_getLandAt", 
    "desiredHeightShift", 
    "disable", 
    "enable", 
    "enableWithFixedHeight", 
    "enabled", 
    "getAlignedPosition", 
    "ignoreTerrain", 
    "setupLandFindingConfig", 
    "updateLandHeight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VideoCamera._AlignerToLand._getLandAt

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._AlignerToLand.desiredHeightShift

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

### AvatarInputHandler.VideoCamera._AlignerToLand.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._AlignerToLand.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "aboveSeaLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._AlignerToLand.enableWithFixedHeight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currentPos", 
      "height", 
      "ignoreTerrain"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._AlignerToLand.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

### AvatarInputHandler.VideoCamera._AlignerToLand.getAlignedPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._AlignerToLand.ignoreTerrain

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand"
}

### AvatarInputHandler.VideoCamera._AlignerToLand.setupLandFindingConfig

- Kind: method
- Signature: (self, upPointDistance, downPointDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "upPointDistance", 
      "downPointDistance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._AlignerToLand.updateLandHeight

- Kind: method
- Signature: (self, pos, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._AlignerToLand", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._Inertia

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "integrate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VideoCamera._Inertia.integrate

- Kind: method
- Signature: (self, thrust, velocity, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._Inertia", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "thrust", 
      "velocity", 
      "delta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._InertiaScalar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "integrate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VideoCamera._InertiaScalar.integrate

- Kind: method
- Signature: (self, thrustToAdd, currentVelocity, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._InertiaScalar", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "thrustToAdd", 
      "currentVelocity", 
      "delta"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._VehicleBounder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "SELECT_CHASSIS", 
    "SELECT_DETACHED_TURRET", 
    "SELECT_GUN", 
    "SELECT_LOOK_AT", 
    "SELECT_TURRET", 
    "_VehicleBounder__MAX_SELECT", 
    "_VehicleBounder__getLookAtPosition", 
    "bind", 
    "checkTurretDetachment", 
    "isBound", 
    "lookAtPosition", 
    "selectNextPlacement", 
    "selectPlacement"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VideoCamera._VehicleBounder._VehicleBounder__getLookAtPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._VehicleBounder.bind

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bindWorldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._VehicleBounder.checkTurretDetachment

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._VehicleBounder.isBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

### AvatarInputHandler.VideoCamera._VehicleBounder.lookAtPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder"
}

### AvatarInputHandler.VideoCamera._VehicleBounder.selectNextPlacement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._VehicleBounder.selectPlacement

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._VehicleBounder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placement"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera._VehiclePicker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.VideoCamera._VehiclePicker.pick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.VideoCamera._VehiclePicker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/VideoCamera.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.collideDynamicAndStatic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "startPoint", 
      "endPoint", 
      "exceptIDs", 
      "collisionFlags", 
      "skipGun"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "128", 
      "False"
    ], 
    "filename": "scripts/client/ProjectileMover.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.isPlayerAvatar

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.VideoCamera.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.VideoCamera.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.VideoCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.VideoCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.VideoCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.VideoCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.VideoCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.VideoCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__checkIsBeingPulled (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__createAndAttachStickers (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__getModels (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret._DetachedTurret__prepareModelAssembler (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.changeAppearanceVisibility (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.drawEdge (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.hide (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.isAlive (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.onActivated (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.onStaticCollision (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.playDetachmentEffects (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.prerequisites (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.reload (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.removeEdge (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.set_isCollidingWithWorld (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.set_isUnderWater (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.show (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.stopDetachmentEffects (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — DECLARES_METHOD → AvatarInputHandler.VideoCamera.DetachedTurret.update (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.DetachedTurret — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.VideoCamera.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.autoUpdate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.create (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.destroy (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.disable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.enable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.ICamera.update (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.ICamera — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.VideoCamera.KeySensor.addVelocity (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.VideoCamera.KeySensor.evaluateSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.VideoCamera.KeySensor.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.VideoCamera.KeySensor.reset (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.VideoCamera.KeySensor.resetKeys (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.VideoCamera.KeySensor.update (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.KeySensor — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.TimeDeltaMeter — DECLARES_METHOD → AvatarInputHandler.VideoCamera.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.isFinite (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.VideoCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__calcFov (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__clampPR (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__clampYPR (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getAlignedToPointPosition (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getLookAtYPR (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__getMovementDirections (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__inertialMovement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__processBindToVehicleKey (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__resetSenses (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__simpleMovement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__switchBind (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__toggleView (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._VideoCamera__updateSenses (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._alignHeightUpdate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._checkSpaceBounds (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._handleCollision (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._handleKeySwitches (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._handleMoveAndSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._readCfg (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._readMovementSettings (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._readRotationSettings (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._readZoomSettings (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._setupCameraViewProvider (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera._update (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.create (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.disable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.enable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.getAlignerToLandClass (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.getBasisMProv (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.getCameraTransition (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.resetMovement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.VideoCamera.VideoCamera.setViewMatrix (Runtime class dictionary)
- AvatarInputHandler.VideoCamera.VideoCamera — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera.VideoCamera.position (Runtime property descriptor)
- AvatarInputHandler.VideoCamera.VideoCamera — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.VideoCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.VideoCamera.VideoCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.VideoCamera._AlignerToLand._getLandAt (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.VideoCamera._AlignerToLand.disable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.VideoCamera._AlignerToLand.enable (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.VideoCamera._AlignerToLand.enableWithFixedHeight (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.VideoCamera._AlignerToLand.getAlignedPosition (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.VideoCamera._AlignerToLand.setupLandFindingConfig (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.VideoCamera._AlignerToLand.updateLandHeight (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera._AlignerToLand.desiredHeightShift (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera._AlignerToLand.enabled (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._AlignerToLand — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera._AlignerToLand.ignoreTerrain (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._AlignerToLand — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._InertiaScalar — DECLARES_METHOD → AvatarInputHandler.VideoCamera._InertiaScalar.integrate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._InertiaScalar — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._Inertia — DECLARES_METHOD → AvatarInputHandler.VideoCamera._Inertia.integrate (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._Inertia — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._VehicleBounder — DECLARES_METHOD → AvatarInputHandler.VideoCamera._VehicleBounder._VehicleBounder__getLookAtPosition (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder — DECLARES_METHOD → AvatarInputHandler.VideoCamera._VehicleBounder.bind (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder — DECLARES_METHOD → AvatarInputHandler.VideoCamera._VehicleBounder.checkTurretDetachment (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder — DECLARES_METHOD → AvatarInputHandler.VideoCamera._VehicleBounder.selectNextPlacement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder — DECLARES_METHOD → AvatarInputHandler.VideoCamera._VehicleBounder.selectPlacement (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehicleBounder — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera._VehicleBounder.isBound (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._VehicleBounder — DECLARES_PROPERTY → AvatarInputHandler.VideoCamera._VehicleBounder.lookAtPosition (Runtime property descriptor)
- AvatarInputHandler.VideoCamera._VehicleBounder — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera._VehiclePicker — DECLARES_METHOD → AvatarInputHandler.VideoCamera._VehiclePicker.pick (Runtime class dictionary)
- AvatarInputHandler.VideoCamera._VehiclePicker — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.VideoCamera — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → Keys (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → math_utils (Runtime module namespace reference)
- AvatarInputHandler.VideoCamera — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:21Z | runtime_introspection | Read-only REPL inventory: 217 symbols and 225 relationships.
