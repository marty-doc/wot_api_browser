# gui.battle_control.controllers.map_zones_ctrl runtime API

- Module: gui.battle_control.controllers.map_zones_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:08Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.map_zones_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DestroyTimerViewState", 
    "Event", 
    "IBattleSessionProvider", 
    "IMapZonesController", 
    "MapZonesController", 
    "RandomEventZoneUINotificationType", 
    "SoundGroups", 
    "SoundNotifications", 
    "TIMER_VIEW_STATE", 
    "VEHICLE_VIEW_STATE", 
    "WeatherZoneUINotificationType", 
    "_randomEventsNotificationMapping", 
    "_weatherNotificationMapping", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.battle_control.controllers.map_zones_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "code", 
    "level", 
    "makeCloseAllState", 
    "makeCloseTimerState", 
    "needToCloseAll", 
    "needToCloseTimer", 
    "needToShow", 
    "startTime", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.makeCloseAllState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.makeCloseTimerState

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToCloseAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToCloseTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

### gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "addMarkerToZone", 
    "addTransformedZone", 
    "enterRandomEventZone", 
    "enterWeatherZone", 
    "exitRandomEventZone", 
    "exitWeatherZone", 
    "getTransformedZones", 
    "getZoneMarkers", 
    "onMarkerFromZoneRemoved", 
    "onMarkerProgressUpdated", 
    "onMarkerToZoneAdded", 
    "onTransformedZoneRemoved", 
    "onZoneTransformed", 
    "removeMarkerFromZone", 
    "removeRandomEventZone", 
    "removeTransformedZone", 
    "removeWeatherZone"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.addMarkerToZone

- Kind: method
- Signature: (self, zoneMarkerAccess, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.addTransformedZone

- Kind: method
- Signature: (self, zoneAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.enterRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.enterWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.exitRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.exitWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.getTransformedZones

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.getZoneMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeMarkerFromZone

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeTransformedZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.IMapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "addMarkerToZone", 
    "addTransformedZone", 
    "enterRandomEventZone", 
    "enterWeatherZone", 
    "exitRandomEventZone", 
    "exitWeatherZone", 
    "getControllerID", 
    "getTransformedZones", 
    "getZoneMarkers", 
    "removeMarkerFromZone", 
    "removeRandomEventZone", 
    "removeTransformedZone", 
    "removeWeatherZone", 
    "sessionProvider", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IMapZonesController"
  ]
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.addMarkerToZone

- Kind: method
- Signature: (self, zoneMarkerAccess, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.addTransformedZone

- Kind: method
- Signature: (self, zoneAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.enterRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.enterWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.exitRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.exitWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getTransformedZones

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getZoneMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeMarkerFromZone

- Kind: method
- Signature: (self, zoneMarker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeRandomEventZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeTransformedZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeWeatherZone

- Kind: method
- Signature: (self, zone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.MapZonesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.map_zones_ctrl.MapZonesController"
}

### gui.battle_control.controllers.map_zones_ctrl.RandomEventZoneUINotificationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DANGER_ZONE", 
    "MAP_DEATH_ZONE", 
    "WARNING_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.map_zones_ctrl.SoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DANGER_ZONE_ENTER", 
    "DANGER_ZONE_EXIT", 
    "DANGER_ZONE_MARKER_START", 
    "DANGER_ZONE_MARKER_STOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.map_zones_ctrl.TIMER_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.map_zones_ctrl.VEHICLE_VIEW_STATE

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

### gui.battle_control.controllers.map_zones_ctrl.WeatherZoneUINotificationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BLIZZARD_ZONE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "RAIN_ZONE", 
    "SANDSTORM_ZONE", 
    "SMOKE_ZONE", 
    "TORNADO_ZONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.map_zones_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.makeCloseAllState (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.makeCloseTimerState (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToCloseAll (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToCloseTimer (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState.needToShow (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.DestroyTimerViewState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.map_zones_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.addMarkerToZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.addTransformedZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.enterRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.enterWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.exitRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.exitWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.getTransformedZones (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.getZoneMarkers (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeMarkerFromZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeTransformedZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.IMapZonesController.removeWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.IMapZonesController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.addMarkerToZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.addTransformedZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.enterRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.enterWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.exitRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.exitWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getTransformedZones (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.getZoneMarkers (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeMarkerFromZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeRandomEventZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeTransformedZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.removeWeatherZone (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — DECLARES_METHOD → gui.battle_control.controllers.map_zones_ctrl.MapZonesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.map_zones_ctrl.MapZonesController — INHERITS → gui.battle_control.arena_info.interfaces.IMapZonesController (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.RandomEventZoneUINotificationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.SoundNotifications — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.TIMER_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl.WeatherZoneUINotificationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.map_zones_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.map_zones_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.map_zones_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:08Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 80 relationships.
