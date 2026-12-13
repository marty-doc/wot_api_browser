# vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:45Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "CANT_SHOOT_ERROR", 
    "DefaultComponentAmmoState", 
    "IBattleSessionProvider", 
    "IOverheatGunComponentParams", 
    "IOverheatGunMechanicState", 
    "OVERHEAT_GUN_STATE", 
    "OverheatGunAmmoState", 
    "OverheatGunComponentParams", 
    "OverheatGunMechanicState", 
    "ReprInjector", 
    "absolute_import", 
    "dependency", 
    "division", 
    "math", 
    "messageArgs", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.BATTLE_CHAT_COMMAND_NAMES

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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.CANT_SHOOT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHARGE_SHOT_BLOCKING", 
    "EMPTY_AUTO_CLIP", 
    "EMPTY_CLIP", 
    "GUN_OVERHEATED", 
    "LOW_CHARGE_SHOT_BLOCKING", 
    "NO_AMMO", 
    "RELOADING", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState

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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider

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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatOffPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatOffThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatWarnPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, overheatState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.isOverheated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.overheatState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.overheatTimeLeft

- Kind: method
- Signature: (self, temperatureGunState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OVERHEAT_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IDLE", 
    "OVERHEATING", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_OverheatGunAmmoState__sessionProvider", 
    "canShootValidation", 
    "getSpecialReloadMessage"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatOffPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatOffThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatWarnPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "isTransition", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, overheatState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.isOverheated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.overheatState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.overheatTimeLeft

- Kind: method
- Signature: (self, temperatureGunState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector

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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.messageArgs

- Kind: function
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)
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

- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.CANT_SHOOT_ERROR — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.start (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.IOverheatGunMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OVERHEAT_GUN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models — IMPORTS → math (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:45Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 78 relationships.
