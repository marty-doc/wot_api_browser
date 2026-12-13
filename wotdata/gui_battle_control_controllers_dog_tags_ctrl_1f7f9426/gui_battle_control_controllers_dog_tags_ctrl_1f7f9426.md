# gui.battle_control.controllers.dog_tags_ctrl runtime API

- Module: gui.battle_control.controllers.dog_tags_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:06Z
- Symbols: 159
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.dog_tags_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentViewType", 
    "DogTagsController", 
    "Event", 
    "GAME", 
    "GamefaceMarkerComponent", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "ILobbyContext", 
    "ISettingsCore", 
    "Math", 
    "PlayerDogTag", 
    "_MARKER_HEIGHT_", 
    "_MARKER_INITIAL_DELAY_", 
    "_MARKER_INTERVAL_", 
    "_MARKER_VISIBLE_DISTANCE_", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "cameras", 
    "dependency", 
    "logging", 
    "weakref"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.battle_control.controllers.dog_tags_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

### gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer"
}

### gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getTabIdx"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType.getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_DogTagsController__addDogTagMarker", 
    "_DogTagsController__canShowMarkers", 
    "_DogTagsController__clearMarkers", 
    "_DogTagsController__onArenaPeriodChange", 
    "_DogTagsController__onVehicleEnterWorld", 
    "_DogTagsController__onVehicleLeaveWorld", 
    "_DogTagsController__processVehicles", 
    "_DogTagsController__removeDogTagMarker", 
    "_extendDogTagInfo", 
    "_initDogTagsInfo", 
    "_onPrebattleStateReached", 
    "_updateArenaVehicleVictimsDogTags", 
    "getControllerID", 
    "guiSessionProvider", 
    "lobbyContext", 
    "setKillerDogTag", 
    "setVictimsDogTags", 
    "settingsCore", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__addDogTagMarker

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__canShowMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__clearMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onArenaPeriodChange

- Kind: method
- Signature: (self, period, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onVehicleEnterWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__processVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__removeDogTagMarker

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._extendDogTagInfo

- Kind: method
- Signature: (self, dogTagsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._initDogTagsInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._onPrebattleStateReached

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._updateArenaVehicleVictimsDogTags

- Kind: method
- Signature: (self, victimsDogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.setKillerDogTag

- Kind: method
- Signature: (self, killerDogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.setVictimsDogTags

- Kind: method
- Signature: (self, victimsDogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.DogTagsController"
}

### gui.battle_control.controllers.dog_tags_ctrl.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "viewKey", 
    "viewName", 
    "viewPath", 
    "visibleDistance", 
    "windowID"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.visibleDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

### gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.windowID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleController"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleController"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleController"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore"
}

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "fromDict", 
    "getComponentByType", 
    "getComponentIter", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.fromDict

- Kind: method
- Signature: (dtDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag"
}

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.getComponentByType

- Kind: method
- Signature: (self, viewType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag"
}

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.getComponentIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag"
}

### gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag"
}

### gui.battle_control.controllers.dog_tags_ctrl._MARKER_HEIGHT_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.dog_tags_ctrl._MARKER_INITIAL_DELAY_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.dog_tags_ctrl._MARKER_INTERVAL_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.dog_tags_ctrl._MARKER_VISIBLE_DISTANCE_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.dog_tags_ctrl._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.dog_tags_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType.getTabIdx (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ComponentViewType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__addDogTagMarker (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__canShowMarkers (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__clearMarkers (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onArenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onVehicleEnterWorld (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__onVehicleLeaveWorld (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__processVehicles (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._DogTagsController__removeDogTagMarker (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._extendDogTagInfo (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._initDogTagsInfo (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._onPrebattleStateReached (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController._updateArenaVehicleVictimsDogTags (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.setKillerDogTag (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.setVictimsDogTags (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.DogTagsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.DogTagsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewKey (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewName (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.viewPath (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.visibleDistance (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent.windowID (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.GamefaceMarkerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.update (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.init (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.options (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — DECLARES_PROPERTY → gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_control.controllers.dog_tags_ctrl.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.fromDict (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.getComponentByType (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.getComponentIter (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag — DECLARES_METHOD → gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag.toDict (Runtime class dictionary)
- gui.battle_control.controllers.dog_tags_ctrl.PlayerDogTag — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.dog_tags_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → CGF (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.dog_tags_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:06Z | runtime_introspection | Read-only REPL inventory: 159 symbols and 162 relationships.
