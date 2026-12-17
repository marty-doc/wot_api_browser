# vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations runtime API

- Module: vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:41Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ArmorFlashlightHideReason", 
    "AuxiliaryRocketLauncherCustomIntegrations", 
    "ContainersListener", 
    "IBattleSessionProvider", 
    "IMechanicStatesListenerLogic", 
    "absolute_import", 
    "dependency", 
    "eventHandler", 
    "ifPlayerVehicle", 
    "typing", 
    "weakref"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ArmorFlashlightHideReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HE_ROCKET_AIMING_MODE", 
    "USER_HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AuxiliaryRocketLauncherCustomIntegrations__sessionProvider", 
    "_AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility", 
    "isPlayerVehicle", 
    "onEventsContainerDestroy", 
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/auxiliary_rocket_launcher/custom_integrations.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider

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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider", 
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

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ifPlayerVehicle

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 20, 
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

- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ArmorFlashlightHideReason — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations._AuxiliaryRocketLauncherCustomIntegrations__updateArmorFlashlightVisibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.AuxiliaryRocketLauncherCustomIntegrations — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.custom_integrations — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:41Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 56 relationships.
