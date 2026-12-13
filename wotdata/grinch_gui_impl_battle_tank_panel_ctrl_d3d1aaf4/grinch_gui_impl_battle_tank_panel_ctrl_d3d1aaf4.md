# grinch.gui.impl.battle.tank_panel_ctrl runtime API

- Module: grinch.gui.impl.battle.tank_panel_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:34Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### grinch.gui.impl.battle.tank_panel_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BigWorld", 
    "EQUIPMENT_STAGES", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "EventsHandler", 
    "GrinchAbilities", 
    "IBattleSessionProvider", 
    "RageAbilityEvent", 
    "TankPanelCtrl", 
    "VEHICLE_VIEW_STATE", 
    "VehicleRespawnComponent", 
    "_LEFT_TRACK_DEVICE_NAME", 
    "_RIGHT_TRACK_DEVICE_NAME", 
    "_WATCHED_STATES", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES"
}

### grinch.gui.impl.battle.tank_panel_ctrl.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.EventPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler"
}

### grinch.gui.impl.battle.tank_panel_ctrl.GrinchAbilities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "GRINCH_BLIZZARD", 
    "GRINCH_DART", 
    "GRINCH_HEAL", 
    "GRINCH_JUMP", 
    "GRINCH_MISSILES", 
    "GRINCH_RAGE", 
    "GRINCH_RAM", 
    "GRINCH_REPAIR_KIT", 
    "GRINCH_SONAR", 
    "GRINCH_STEALTH", 
    "GRINCH_TURRET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider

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

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider"
}

### grinch.gui.impl.battle.tank_panel_ctrl.RageAbilityEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "VEHICLE_STATUS_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_TankPanelCtrl__onEquipmentUpdated", 
    "_TankPanelCtrl__onRageVehicleStatusUpdate", 
    "_TankPanelCtrl__onVehicleStateUpdated", 
    "_TankPanelCtrl__updateMaxHealth", 
    "_TankPanelCtrl__vehicleRespawnHandler", 
    "_getListeners", 
    "_sessionProvider", 
    "_updateDeviceState", 
    "_updateHealth", 
    "_updateHealthFromServer", 
    "_updateSpeed", 
    "dispose", 
    "updateVehicleParams", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onRageVehicleStatusUpdate

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__updateMaxHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__vehicleRespawnHandler

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateDeviceState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateHealth

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateHealthFromServer

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateSpeed

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.updateVehicleParams

- Kind: method
- Signature: (self, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_explodeVehicleBeforeRespawn", 
    "_onVehicleAppeared", 
    "_respawnVehicle", 
    "chooseSpawnGroup", 
    "guiSessionProvider", 
    "onDestroy", 
    "onSetSpawnTime", 
    "onVehicleRespawned", 
    "set_respawnState", 
    "set_spawnTime", 
    "waitForRespawnReadiness"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._explodeVehicleBeforeRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._onVehicleAppeared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._respawnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.chooseSpawnGroup

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.set_respawnState

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.set_spawnTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

### grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.waitForRespawnReadiness

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent"
}

### grinch.gui.impl.battle.tank_panel_ctrl._LEFT_TRACK_DEVICE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.impl.battle.tank_panel_ctrl._RIGHT_TRACK_DEVICE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.EventPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getCallbacks (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._getRestrictions (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._subscribe (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler._unsubscribe (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.GrinchAbilities — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.RageAbilityEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onRageVehicleStatusUpdate (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__updateMaxHealth (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._TankPanelCtrl__vehicleRespawnHandler (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateDeviceState (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateHealth (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateHealthFromServer (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl._updateSpeed (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.updateVehicleParams (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — DECLARES_PROPERTY → grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.tank_panel_ctrl.TankPanelCtrl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._explodeVehicleBeforeRespawn (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._onVehicleAppeared (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent._respawnVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.chooseSpawnGroup (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.onDestroy (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.set_respawnState (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.set_spawnTime (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — DECLARES_METHOD → grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent.waitForRespawnReadiness (Runtime class dictionary)
- grinch.gui.impl.battle.tank_panel_ctrl.VehicleRespawnComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- grinch.gui.impl.battle.tank_panel_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.impl.battle.tank_panel_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.tank_panel_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:59Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 75 relationships.
