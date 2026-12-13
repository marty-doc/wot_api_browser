# StationaryReloadController runtime API

- Module: StationaryReloadController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:21Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### StationaryReloadController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AmmoShootPossibility", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BigWorld", 
    "DefaultComponentAmmoState", 
    "GUN_LOCK_REASONS", 
    "IBattleSessionProvider", 
    "IGunMechanicComponent", 
    "IMechanicCommandsComponent", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "ReprInjector", 
    "STATIONARY_RELOAD_STATE", 
    "StationaryReloadAmmoState", 
    "StationaryReloadController", 
    "StationaryReloadModeState", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicStatesEvents", 
    "dependency", 
    "eventHandler", 
    "math", 
    "messageArgs", 
    "namedtuple", 
    "typing"
  ]
}

### StationaryReloadController.AmmoShootPossibility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALLOWED", 
    "DENIED", 
    "NOT_DEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### StationaryReloadController.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StationaryReloadController.DefaultComponentAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

### StationaryReloadController.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

### StationaryReloadController.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

### StationaryReloadController.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

### StationaryReloadController.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

### StationaryReloadController.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

### StationaryReloadController.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

### StationaryReloadController.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

### StationaryReloadController.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.DefaultComponentAmmoState"
}

### StationaryReloadController.GUN_LOCK_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEATH_ZONE", 
    "NONE", 
    "OVERTURN", 
    "TELEPORTING", 
    "TURRET_ROTATOR_DESTROYED", 
    "UNDER_PRESSURE", 
    "UNDER_WATER"
  ], 
  "bases": []
}

### StationaryReloadController.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### StationaryReloadController.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IBattleSessionProvider"
}

### StationaryReloadController.IGunMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### StationaryReloadController.IMechanicCommandsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StationaryReloadController.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IMechanicCommandsComponent"
}

### StationaryReloadController.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StationaryReloadController.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IMechanicState"
}

### StationaryReloadController.IMechanicStatesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StationaryReloadController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.IMechanicStatesComponent"
}

### StationaryReloadController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.IMechanicStatesComponent"
}

### StationaryReloadController.IMechanicStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

### StationaryReloadController.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StationaryReloadController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.ReprInjector"
}

### StationaryReloadController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.ReprInjector"
}

### StationaryReloadController.STATIONARY_RELOAD_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "FINISHING", 
    "FIXING_GUN", 
    "IDLE", 
    "PREPARING", 
    "RELOADING", 
    "TO_RELOADING_STATES", 
    "TRANSITION_STATES", 
    "toString"
  ], 
  "bases": []
}

### StationaryReloadController.STATIONARY_RELOAD_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.STATIONARY_RELOAD_STATE"
}

### StationaryReloadController.StationaryReloadAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_StationaryReloadAmmoState__sessionProvider", 
    "fromComponentStatus", 
    "getShootPossibility", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked", 
    "stationaryBaseTime", 
    "stationaryReloadState", 
    "stationaryTimeLeft"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### StationaryReloadController.StationaryReloadAmmoState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

### StationaryReloadController.StationaryReloadAmmoState.getShootPossibility

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

### StationaryReloadController.StationaryReloadAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

### StationaryReloadController.StationaryReloadAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

### StationaryReloadController.StationaryReloadAmmoState.stationaryBaseTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

### StationaryReloadController.StationaryReloadAmmoState.stationaryReloadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

### StationaryReloadController.StationaryReloadAmmoState.stationaryTimeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadAmmoState"
}

### StationaryReloadController.StationaryReloadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT_AMMO_STATE", 
    "DEFAULT_MODE_STATE", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getAmmoState", 
    "getMechanicState", 
    "onCollectAmmoStates", 
    "onDestroy", 
    "set_status", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### StationaryReloadController.StationaryReloadController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.getAmmoState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.set_status

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadController"
}

### StationaryReloadController.StationaryReloadModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "sequenceTimeLeft"
  ], 
  "bases": [
    "StationaryReloadController.StationaryReloadModeState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### StationaryReloadController.StationaryReloadModeState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadModeState"
}

### StationaryReloadController.StationaryReloadModeState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.StationaryReloadModeState"
}

### StationaryReloadController.StationaryReloadModeState.sequenceTimeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.StationaryReloadModeState"
}

### StationaryReloadController.VehicleDynamicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StationaryReloadController.VehicleDynamicComponent"
}

### StationaryReloadController.VehicleMechanicCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### StationaryReloadController.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### StationaryReloadController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StationaryReloadController.VehicleMechanicKey"
}

### StationaryReloadController.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StationaryReloadController.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StationaryReloadController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StationaryReloadController.createMechanicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StationaryReloadController.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StationaryReloadController.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### StationaryReloadController.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- StationaryReloadController.AmmoShootPossibility — INHERITS → enum.IntEnum (Runtime class __bases__)
- StationaryReloadController.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- StationaryReloadController.DefaultComponentAmmoState — DECLARES_METHOD → StationaryReloadController.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState — DECLARES_METHOD → StationaryReloadController.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState — DECLARES_METHOD → StationaryReloadController.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState — DECLARES_METHOD → StationaryReloadController.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState — DECLARES_METHOD → StationaryReloadController.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState — DECLARES_METHOD → StationaryReloadController.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState — DECLARES_METHOD → StationaryReloadController.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState — DECLARES_METHOD → StationaryReloadController.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- StationaryReloadController.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.exit (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.getCtx (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.start (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.stop (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_METHOD → StationaryReloadController.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- StationaryReloadController.IBattleSessionProvider — DECLARES_PROPERTY → StationaryReloadController.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider — DECLARES_PROPERTY → StationaryReloadController.IBattleSessionProvider.battleCache (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider — DECLARES_PROPERTY → StationaryReloadController.IBattleSessionProvider.dynamic (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider — DECLARES_PROPERTY → StationaryReloadController.IBattleSessionProvider.invitations (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider — DECLARES_PROPERTY → StationaryReloadController.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider — DECLARES_PROPERTY → StationaryReloadController.IBattleSessionProvider.shared (Runtime property descriptor)
- StationaryReloadController.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- StationaryReloadController.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- StationaryReloadController.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- StationaryReloadController.IMechanicCommandsComponent — DECLARES_PROPERTY → StationaryReloadController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- StationaryReloadController.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- StationaryReloadController.IMechanicStatesComponent — DECLARES_METHOD → StationaryReloadController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- StationaryReloadController.IMechanicStatesComponent — DECLARES_PROPERTY → StationaryReloadController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- StationaryReloadController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- StationaryReloadController.IMechanicStatesEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- StationaryReloadController.IMechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- StationaryReloadController.IMechanicState — DECLARES_METHOD → StationaryReloadController.IMechanicState.isTransition (Runtime class dictionary)
- StationaryReloadController.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- StationaryReloadController.ReprInjector — DECLARES_METHOD → StationaryReloadController.ReprInjector.simple (Runtime class dictionary)
- StationaryReloadController.ReprInjector — DECLARES_METHOD → StationaryReloadController.ReprInjector.withParent (Runtime class dictionary)
- StationaryReloadController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- StationaryReloadController.STATIONARY_RELOAD_STATE — DECLARES_METHOD → StationaryReloadController.STATIONARY_RELOAD_STATE.toString (Runtime class dictionary)
- StationaryReloadController.StationaryReloadAmmoState — DECLARES_METHOD → StationaryReloadController.StationaryReloadAmmoState.fromComponentStatus (Runtime class dictionary)
- StationaryReloadController.StationaryReloadAmmoState — DECLARES_METHOD → StationaryReloadController.StationaryReloadAmmoState.getShootPossibility (Runtime class dictionary)
- StationaryReloadController.StationaryReloadAmmoState — DECLARES_METHOD → StationaryReloadController.StationaryReloadAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- StationaryReloadController.StationaryReloadAmmoState — DECLARES_METHOD → StationaryReloadController.StationaryReloadAmmoState.isReloadingBlocked (Runtime class dictionary)
- StationaryReloadController.StationaryReloadAmmoState — DECLARES_PROPERTY → StationaryReloadController.StationaryReloadAmmoState.stationaryBaseTime (Runtime property descriptor)
- StationaryReloadController.StationaryReloadAmmoState — DECLARES_PROPERTY → StationaryReloadController.StationaryReloadAmmoState.stationaryReloadState (Runtime property descriptor)
- StationaryReloadController.StationaryReloadAmmoState — DECLARES_PROPERTY → StationaryReloadController.StationaryReloadAmmoState.stationaryTimeLeft (Runtime property descriptor)
- StationaryReloadController.StationaryReloadAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController._onAppearanceReady (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController._onComponentAppearanceUpdate (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController._onComponentAvatarUpdate (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController.getAmmoState (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController.getMechanicState (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController.onCollectAmmoStates (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController.onDestroy (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController.set_status (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_METHOD → StationaryReloadController.StationaryReloadController.tryActivate (Runtime class dictionary)
- StationaryReloadController.StationaryReloadController — DECLARES_PROPERTY → StationaryReloadController.StationaryReloadController.commandsEvents (Runtime property descriptor)
- StationaryReloadController.StationaryReloadController — DECLARES_PROPERTY → StationaryReloadController.StationaryReloadController.statesEvents (Runtime property descriptor)
- StationaryReloadController.StationaryReloadController — DECLARES_PROPERTY → StationaryReloadController.StationaryReloadController.vehicleMechanicKey (Runtime property descriptor)
- StationaryReloadController.StationaryReloadController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- StationaryReloadController.StationaryReloadController — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- StationaryReloadController.StationaryReloadController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- StationaryReloadController.StationaryReloadController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- StationaryReloadController.StationaryReloadModeState — DECLARES_METHOD → StationaryReloadController.StationaryReloadModeState.fromComponentStatus (Runtime class dictionary)
- StationaryReloadController.StationaryReloadModeState — DECLARES_METHOD → StationaryReloadController.StationaryReloadModeState.isTransition (Runtime class dictionary)
- StationaryReloadController.StationaryReloadModeState — DECLARES_PROPERTY → StationaryReloadController.StationaryReloadModeState.sequenceTimeLeft (Runtime property descriptor)
- StationaryReloadController.StationaryReloadModeState — INHERITS → StationaryReloadController.StationaryReloadModeState (Runtime class __bases__)
- StationaryReloadController.StationaryReloadModeState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_METHOD → StationaryReloadController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- StationaryReloadController.VehicleDynamicComponent — DECLARES_PROPERTY → StationaryReloadController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- StationaryReloadController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- StationaryReloadController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- StationaryReloadController.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- StationaryReloadController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- StationaryReloadController.VehicleMechanicKey — DECLARES_PROPERTY → StationaryReloadController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- StationaryReloadController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- StationaryReloadController — IMPORTS → BigWorld (Runtime module namespace reference)
- StationaryReloadController — IMPORTS → helpers.dependency (Runtime module namespace reference)
- StationaryReloadController — IMPORTS → math (Runtime module namespace reference)
- StationaryReloadController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:21Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 131 relationships.
