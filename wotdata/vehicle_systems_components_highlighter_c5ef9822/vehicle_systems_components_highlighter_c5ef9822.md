# vehicle_systems.components.highlighter runtime API

- Module: vehicle_systems.components.highlighter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:18Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### vehicle_systems.components.highlighter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "EdgeHighlightComponent", 
    "EdgeHighlightComponentArgs", 
    "Highlighter", 
    "HighlighterSystem", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "registerComponent", 
    "weakref"
  ]
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "colorIndex", 
    "drawMode", 
    "isFilled", 
    "playersTank"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent.colorIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent.drawMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent.isFilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent.playersTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EdgeHighlightComponentArgs(colorIndex, drawMode, filled, isPlayer)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "colorIndex", 
    "drawMode", 
    "filled", 
    "isPlayer"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EdgeHighlightComponentArgs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EdgeHighlightComponentArgs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.colorIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.drawMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.filled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.Highlighter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "HIGHLIGHT_DISABLED", 
    "HIGHLIGHT_OFF", 
    "HIGHLIGHT_ON", 
    "HIGHLIGHT_SIMPLE", 
    "HIGHLIGHT_SUSPENDED", 
    "_Highlighter__doHighlightOperation", 
    "_Highlighter__getVehicle", 
    "_Highlighter__removeHighlightComponent", 
    "_Highlighter__updateHighlightComponent", 
    "activate", 
    "deactivate", 
    "destroy", 
    "domain", 
    "highlight", 
    "isDisabled", 
    "isOn", 
    "isSimpleEdge", 
    "removeHighlight", 
    "resumeHighlight", 
    "sessionProvider", 
    "setVehicle", 
    "setVehicleOwnership", 
    "status", 
    "suspendHighlight", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.highlighter.Highlighter._Highlighter__doHighlightOperation

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "status", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter._Highlighter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter._Highlighter__removeHighlightComponent

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter._Highlighter__updateHighlightComponent

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "status", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.activate

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.highlight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "enable", 
      "forceSimpleEdge", 
      "afterSuspend"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.isSimpleEdge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.removeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.resumeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.setVehicleOwnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.Highlighter.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.suspendHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.HighlighterSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.highlighter.HighlighterSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.HighlighterSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/highlighter.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.highlighter.IBattleSessionProvider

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

### vehicle_systems.components.highlighter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider", 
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

### vehicle_systems.components.highlighter.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicle_systems.components.highlighter.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_METHOD → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._asdict (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_METHOD → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._make (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_METHOD → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._replace (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.colorIndex (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.drawMode (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.filled (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.isPlayer (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponent.colorIndex (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponent.drawMode (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponent.isFilled (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponent.playersTank (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.highlighter.HighlighterSystem — DECLARES_METHOD → vehicle_systems.components.highlighter.HighlighterSystem.update (Runtime class dictionary)
- vehicle_systems.components.highlighter.HighlighterSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.activate (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.deactivate (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.destroy (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.highlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_PROPERTY → vehicle_systems.components.highlighter.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_PROPERTY → vehicle_systems.components.highlighter.Highlighter.isOn (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_PROPERTY → vehicle_systems.components.highlighter.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_PROPERTY → vehicle_systems.components.highlighter.Highlighter.status (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.start (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.highlighter — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.highlighter — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.highlighter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicle_systems.components.highlighter — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:18Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 73 relationships.
