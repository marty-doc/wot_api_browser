# gui.battle_control.controllers runtime API

- Module: gui.battle_control.controllers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:58Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "BattleSessionSetup", 
    "ClassicControllersRepository", 
    "DynamicControllersLocator", 
    "SharedControllersLocator", 
    "SharedControllersRepository", 
    "_ControllersRepository", 
    "absolute_import", 
    "aiming_sounds_ctrl", 
    "anonymizer_fakes_ctrl", 
    "appearance_cache_ctrls", 
    "area_marker_ctrl", 
    "arena_border_ctrl", 
    "arena_load_ctrl", 
    "auto_shoot_guns", 
    "avatar_stats_ctrl", 
    "battle_field_ctrl", 
    "battle_hints", 
    "battle_notifier_ctrl", 
    "callout_ctrl", 
    "chat_cmd_ctrl", 
    "collectBattleControllerRepo", 
    "collectDynamicBattleControllerRepo", 
    "collectSharedControllerRepo", 
    "commendations_messages_ctrl", 
    "consumables", 
    "createDynamic", 
    "createShared", 
    "crosshair_proxy", 
    "deathzones_ctrl", 
    "debug_ctrl", 
    "default_maps_ctrl", 
    "dog_tags_ctrl", 
    "drr_scale_ctrl", 
    "dyn_squad_functional", 
    "epic_maps_ctrl", 
    "epic_missions_ctrl", 
    "epic_team_bases_ctrl", 
    "feedback_adaptor", 
    "feedback_events", 
    "game_messages_ctrl", 
    "game_notification_ctrl", 
    "game_restrictions_msgs_ctrl", 
    "hit_direction_ctrl", 
    "ingame_help_ctrl", 
    "interfaces", 
    "kill_cam_ctrl", 
    "map_zones_ctrl", 
    "msgs_ctrl", 
    "period_ctrl", 
    "perk_ctrl", 
    "personal_death_zones_gui_ctrl", 
    "personal_efficiency_ctrl", 
    "points_of_interest_ctrl", 
    "prebattle_highlights", 
    "prebattle_setup_ctrl", 
    "prebattle_setups_ctrl", 
    "prefab_effects_availability_ctrl", 
    "progress_circle_ctrl", 
    "quest_progress", 
    "repositories", 
    "sound_ctrls", 
    "spam_protection", 
    "spectator_ctrl", 
    "spotting_indicators_ctrl", 
    "team_bases_ctrl", 
    "team_health_bar_ctrl", 
    "vehicle_passenger", 
    "vehicle_state_ctrl", 
    "vehicles_tracking", 
    "view_points_ctrl", 
    "vse_hud_settings_ctrl", 
    "w2gt"
  ]
}

### gui.battle_control.controllers.BattleSessionSetup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "arenaDP", 
    "arenaEntity", 
    "arenaVisitor", 
    "avatar", 
    "battleCtx", 
    "clear", 
    "gasAttackMgr", 
    "isReplayPlaying", 
    "isReplayRecording", 
    "registerArenaCtrl", 
    "registerViewComponentsCtrl", 
    "replayCtrl", 
    "sessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.BattleSessionSetup.arenaDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

### gui.battle_control.controllers.BattleSessionSetup.arenaEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

### gui.battle_control.controllers.BattleSessionSetup.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

### gui.battle_control.controllers.BattleSessionSetup.battleCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

### gui.battle_control.controllers.BattleSessionSetup.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.BattleSessionSetup.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

### gui.battle_control.controllers.BattleSessionSetup.isReplayRecording

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup"
}

### gui.battle_control.controllers.BattleSessionSetup.registerArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.BattleSessionSetup.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.BattleSessionSetup", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.ClassicControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getAppearanceCacheController", 
    "create"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses"
  ]
}

### gui.battle_control.controllers.ClassicControllersRepository._getAppearanceCacheController

- Kind: method
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.ClassicControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.ClassicControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.ClassicControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.DynamicControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "appearanceCache", 
    "battleField", 
    "battleHints", 
    "battleNotifier", 
    "commendationsMessagesController", 
    "deathScreen", 
    "debug", 
    "dogTags", 
    "dynSquads", 
    "gameNotifications", 
    "getControllerByID", 
    "maps", 
    "missions", 
    "overrideSettingsController", 
    "perks", 
    "playerGameModeData", 
    "pointsOfInterest", 
    "prebattleHighlightsController", 
    "prebattleSetup", 
    "progressTimer", 
    "progression", 
    "radar", 
    "repair", 
    "respawn", 
    "shotsResultSound", 
    "soundPlayers", 
    "spawn", 
    "teamBases", 
    "teamHealthBar", 
    "vehicleCount", 
    "vseHUDSettings", 
    "w2GTBattleController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersLocator", 
    "skeletons.gui.battle_session.IDynamicControllersLocator"
  ]
}

### gui.battle_control.controllers.DynamicControllersLocator.appearanceCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.battleField

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.battleHints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.battleNotifier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.commendationsMessagesController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.deathScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.debug

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.dogTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.dynSquads

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.gameNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.getControllerByID

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.DynamicControllersLocator.maps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.missions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.overrideSettingsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.perks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.playerGameModeData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.pointsOfInterest

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.prebattleHighlightsController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.prebattleSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.progressTimer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.radar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.repair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.respawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.shotsResultSound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.soundPlayers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.spawn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.teamBases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.teamHealthBar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.vehicleCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.vseHUDSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.DynamicControllersLocator.w2GTBattleController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.DynamicControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "aimingSounds", 
    "ammo", 
    "anonymizerFakesCtrl", 
    "areaMarker", 
    "arenaBorder", 
    "arenaLoad", 
    "arenaPeriod", 
    "armorFlashlight", 
    "autoShootCtrl", 
    "battleSpamCtrl", 
    "calloutCtrl", 
    "chatCommands", 
    "crosshair", 
    "deathzones", 
    "drrScale", 
    "equipments", 
    "feedback", 
    "hitDirection", 
    "ingameHelp", 
    "killCamCtrl", 
    "mapZones", 
    "messages", 
    "optionalDevices", 
    "personalEfficiencyCtrl", 
    "prebattleSetups", 
    "privateStats", 
    "questProgress", 
    "spectator", 
    "spottingIndicatorsCtrl", 
    "vehiclePassenger", 
    "vehicleState", 
    "vehiclesTracking", 
    "viewPoints"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersLocator", 
    "skeletons.gui.battle_session.ISharedControllersLocator"
  ]
}

### gui.battle_control.controllers.SharedControllersLocator.aimingSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.ammo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.anonymizerFakesCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.areaMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.arenaBorder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.arenaLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.arenaPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.armorFlashlight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.autoShootCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.battleSpamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.calloutCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.chatCommands

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.crosshair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.deathzones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.drrScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.equipments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.feedback

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.hitDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.ingameHelp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.killCamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.mapZones

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.messages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.optionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.personalEfficiencyCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.prebattleSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.privateStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.questProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.spectator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.spottingIndicatorsCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.vehiclePassenger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.vehiclesTracking

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersLocator.viewPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.SharedControllersLocator"
}

### gui.battle_control.controllers.SharedControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "getAreaMarkersController", 
    "getArenaBorderController", 
    "getChatCommandsController", 
    "getMessagesController", 
    "getOptionalDevicesController"
  ], 
  "bases": [
    "gui.battle_control.controllers.repositories._ControllersRepository"
  ]
}

### gui.battle_control.controllers.SharedControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.SharedControllersRepository.getAreaMarkersController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.SharedControllersRepository.getArenaBorderController

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.SharedControllersRepository.getChatCommandsController

- Kind: method
- Signature: (cls, setup, feedback, ammo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "setup", 
      "feedback", 
      "ammo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.SharedControllersRepository.getMessagesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.SharedControllersRepository.getOptionalDevicesController

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.SharedControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers._ControllersRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ctrls", 
    "addArenaController", 
    "addArenaViewController", 
    "addController", 
    "addViewController", 
    "create", 
    "destroy", 
    "getController"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleControllersRepository"
  ]
}

### gui.battle_control.controllers._ControllersRepository.addArenaController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers._ControllersRepository.addArenaViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers._ControllersRepository.addController

- Kind: method
- Signature: (self, ctrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers._ControllersRepository.addViewController

- Kind: method
- Signature: (self, ctrl, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers._ControllersRepository", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctrl", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers._ControllersRepository.create

- Kind: method
- Signature: (cls, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers._ControllersRepository.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers._ControllersRepository", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers._ControllersRepository.getController

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers._ControllersRepository", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/repositories.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.collectBattleControllerRepo

- Kind: function
- Signature: (guiType, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.collectDynamicBattleControllerRepo

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.collectSharedControllerRepo

- Kind: function
- Signature: (guiType, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.createDynamic

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.createShared

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/__init__.py", 
    "first_line": 26, 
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

- gui.battle_control.controllers.BattleSessionSetup — DECLARES_METHOD → gui.battle_control.controllers.BattleSessionSetup.clear (Runtime class dictionary)
- gui.battle_control.controllers.BattleSessionSetup — DECLARES_METHOD → gui.battle_control.controllers.BattleSessionSetup.registerArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.BattleSessionSetup — DECLARES_METHOD → gui.battle_control.controllers.BattleSessionSetup.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.BattleSessionSetup.arenaDP (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.BattleSessionSetup.arenaEntity (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.BattleSessionSetup.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.BattleSessionSetup.battleCtx (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.BattleSessionSetup.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup — DECLARES_PROPERTY → gui.battle_control.controllers.BattleSessionSetup.isReplayRecording (Runtime property descriptor)
- gui.battle_control.controllers.BattleSessionSetup — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.ClassicControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.ClassicControllersRepository._getAppearanceCacheController (Runtime class dictionary)
- gui.battle_control.controllers.ClassicControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.ClassicControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.ClassicControllersRepository — INHERITS → gui.battle_control.controllers.repositories.ControllersRepositoryByBonuses (Runtime class __bases__)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_METHOD → gui.battle_control.controllers.DynamicControllersLocator.getControllerByID (Runtime class dictionary)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.appearanceCache (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.battleField (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.battleHints (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.battleNotifier (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.commendationsMessagesController (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.deathScreen (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.debug (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.dogTags (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.dynSquads (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.gameNotifications (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.maps (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.missions (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.overrideSettingsController (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.perks (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.playerGameModeData (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.pointsOfInterest (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.prebattleHighlightsController (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.prebattleSetup (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.progressTimer (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.progression (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.radar (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.repair (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.respawn (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.shotsResultSound (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.soundPlayers (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.spawn (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.teamBases (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.teamHealthBar (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.vehicleCount (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.vseHUDSettings (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.DynamicControllersLocator.w2GTBattleController (Runtime property descriptor)
- gui.battle_control.controllers.DynamicControllersLocator — INHERITS → gui.battle_control.controllers.repositories._ControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.DynamicControllersLocator — INHERITS → skeletons.gui.battle_session.IDynamicControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.aimingSounds (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.ammo (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.anonymizerFakesCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.areaMarker (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.arenaBorder (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.arenaLoad (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.arenaPeriod (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.armorFlashlight (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.autoShootCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.battleSpamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.calloutCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.chatCommands (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.crosshair (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.deathzones (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.drrScale (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.equipments (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.feedback (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.hitDirection (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.ingameHelp (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.killCamCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.mapZones (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.messages (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.optionalDevices (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.personalEfficiencyCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.prebattleSetups (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.privateStats (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.questProgress (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.spectator (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.spottingIndicatorsCtrl (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.vehiclePassenger (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.vehicleState (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.vehiclesTracking (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — DECLARES_PROPERTY → gui.battle_control.controllers.SharedControllersLocator.viewPoints (Runtime property descriptor)
- gui.battle_control.controllers.SharedControllersLocator — INHERITS → gui.battle_control.controllers.repositories._ControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.SharedControllersLocator — INHERITS → skeletons.gui.battle_session.ISharedControllersLocator (Runtime class __bases__)
- gui.battle_control.controllers.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.SharedControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.SharedControllersRepository.getAreaMarkersController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.SharedControllersRepository.getArenaBorderController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.SharedControllersRepository.getChatCommandsController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.SharedControllersRepository.getMessagesController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository — DECLARES_METHOD → gui.battle_control.controllers.SharedControllersRepository.getOptionalDevicesController (Runtime class dictionary)
- gui.battle_control.controllers.SharedControllersRepository — INHERITS → gui.battle_control.controllers.repositories._ControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers._ControllersRepository.addArenaController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers._ControllersRepository.addArenaViewController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers._ControllersRepository.addController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers._ControllersRepository.addViewController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers._ControllersRepository.create (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers._ControllersRepository.destroy (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository — DECLARES_METHOD → gui.battle_control.controllers._ControllersRepository.getController (Runtime class dictionary)
- gui.battle_control.controllers._ControllersRepository — INHERITS → gui.battle_control.controllers.interfaces.IBattleControllersRepository (Runtime class __bases__)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.aiming_sounds_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.anonymizer_fakes_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.appearance_cache_ctrls (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.area_marker_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.arena_border_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.arena_load_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.auto_shoot_guns (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.avatar_stats_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.battle_field_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.battle_hints (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.battle_notifier_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.callout_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.chat_cmd_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.commendations_messages_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.consumables (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.crosshair_proxy (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.deathzones_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.debug_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.default_maps_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.dog_tags_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.drr_scale_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.dyn_squad_functional (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.epic_maps_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.epic_missions_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.epic_team_bases_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.feedback_adaptor (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.feedback_events (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.game_messages_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.game_notification_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.game_restrictions_msgs_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.hit_direction_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.ingame_help_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.interfaces (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.kill_cam_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.map_zones_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.msgs_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.period_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.perk_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.personal_death_zones_gui_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.personal_efficiency_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.points_of_interest_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.prebattle_highlights (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.prebattle_setup_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.prebattle_setups_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.prefab_effects_availability_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.progress_circle_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.quest_progress (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.repositories (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.sound_ctrls (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.spam_protection (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.spectator_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.spotting_indicators_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.team_bases_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.team_health_bar_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.vehicle_passenger (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.vehicle_state_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.vehicles_tracking (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.view_points_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.vse_hud_settings_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers — IMPORTS → gui.battle_control.controllers.w2gt (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:58Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 157 relationships.
