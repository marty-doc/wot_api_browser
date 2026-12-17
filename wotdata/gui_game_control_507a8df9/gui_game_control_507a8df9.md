# gui.game_control runtime API

- Module: gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:11Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "AOGAS", 
    "AwardController", 
    "BoostersController", 
    "BrowserController", 
    "ChinaController", 
    "GameSessionController", 
    "GraphicsOptimizationController", 
    "IChallengesController", 
    "IGR", 
    "NotifyController", 
    "PromoController", 
    "RentalsController", 
    "ServerStats", 
    "SoundEventChecker", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "account_completion", 
    "achievements20_controller", 
    "achievements_controller", 
    "achievements_earning_controller", 
    "anonymizer_controller", 
    "badges_controller", 
    "battle_matters_controller", 
    "battle_pass_controller", 
    "blueprints_convert_sale_controller", 
    "blur_controller", 
    "browser_filters", 
    "challenges_controller", 
    "clan_lock_controller", 
    "clan_notification_controller", 
    "collectGameControllers", 
    "collections_controller", 
    "commendations_controller", 
    "constants", 
    "craftmachine_controller", 
    "crew_controller", 
    "easy_tank_equip_controller", 
    "epic_meta_game_ctrl", 
    "event_battles_controller", 
    "events_notifications", 
    "exchange_rates_with_discounts", 
    "extension_stubs", 
    "fading_controller", 
    "gc_constants", 
    "getGameControllersConfig", 
    "gift_system_controller", 
    "hangar_loading_controller", 
    "hangar_switch_controller", 
    "hero_tank_controller", 
    "ingame_tournament_controller", 
    "links", 
    "links_handlers", 
    "live_ops_web_events_controller", 
    "loadout_controller", 
    "lootbox_system_controller", 
    "manual_controller", 
    "mapbox_controller", 
    "maps_training_controller", 
    "oit_availability_controller", 
    "overlay", 
    "platoon_controller", 
    "quests_controller", 
    "ranked_battles_controller", 
    "reactive_comm", 
    "referral_program_controller", 
    "relogin_controller", 
    "rest_bonus_controller", 
    "restore_contoller", 
    "rts_battles_controller", 
    "screencast_controller", 
    "season_provider", 
    "seasons_controller", 
    "seniority_awards_controller", 
    "skeletons", 
    "special_sound_ctrl", 
    "state_tracker", 
    "telecom_rentals_controller", 
    "trade_in", 
    "veh_comparison_basket", 
    "veh_post_progression_controller", 
    "vehicle_playlists_controller", 
    "w2gt_controller", 
    "wallet", 
    "winback_controller", 
    "wot_plus", 
    "wot_plus_controller", 
    "wotlda"
  ]
}

### gui.game_control.GraphicsOptimizationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_GraphicsOptimizationController__handleGuiVisibility", 
    "_GraphicsOptimizationController__onSettingsChanged", 
    "_GraphicsOptimizationController__settingsCore", 
    "fini", 
    "getConfig", 
    "getEnable", 
    "init", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateConfig", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGraphicsOptimizationController"
  ]
}

### gui.game_control.GraphicsOptimizationController._GraphicsOptimizationController__handleGuiVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController._GraphicsOptimizationController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.getEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.registerOptimizationArea

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.unregisterOptimizationArea

- Kind: method
- Signature: (self, optimizationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optimizationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.GraphicsOptimizationController.updateOptimizationArea

- Kind: method
- Signature: (self, optimizationID, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.GraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "optimizationID", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/optimization_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.IChallengesController"
}

### gui.game_control.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.IChallengesController"
}

### gui.game_control.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeID", 
      "isFree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.IChallengesController"
}

### gui.game_control.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.collectGameControllers

- Kind: function
- Signature: (configurator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "configurator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.getGameControllersConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/__init__.py", 
    "first_line": 16, 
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

- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController._GraphicsOptimizationController__handleGuiVisibility (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController._GraphicsOptimizationController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.fini (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.getConfig (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.getEnable (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.init (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.updateConfig (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — DECLARES_METHOD → gui.game_control.GraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- gui.game_control.GraphicsOptimizationController — INHERITS → skeletons.gui.game_control.IGraphicsOptimizationController (Runtime class __bases__)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.getChallenge (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_METHOD → gui.game_control.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.game_control.IChallengesController — DECLARES_PROPERTY → gui.game_control.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.game_control.IChallengesController — DECLARES_PROPERTY → gui.game_control.IChallengesController.isEnabled (Runtime property descriptor)
- gui.game_control.IChallengesController — DECLARES_PROPERTY → gui.game_control.IChallengesController.systemConfig (Runtime property descriptor)
- gui.game_control.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control — IMPORTS → constants (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.AOGAS (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.AwardController (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.BoostersController (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.BrowserController (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.ChinaController (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.GameSessionController (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.IGR (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.NotifyController (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.PromoController (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.RentalsController (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.ServerStats (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.SoundEventChecker (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.account_completion (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.achievements20_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.achievements_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.achievements_earning_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.anonymizer_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.badges_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.battle_matters_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.battle_pass_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.blueprints_convert_sale_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.blur_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.browser_filters (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.challenges_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.clan_lock_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.clan_notification_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.collections_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.commendations_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.craftmachine_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.crew_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.easy_tank_equip_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.epic_meta_game_ctrl (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.event_battles_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.events_notifications (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.exchange_rates_with_discounts (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.extension_stubs (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.fading_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.gc_constants (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.gift_system_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.hangar_loading_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.hangar_switch_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.hero_tank_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.ingame_tournament_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.links (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.links_handlers (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.live_ops_web_events_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.loadout_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.lootbox_system_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.manual_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.mapbox_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.maps_training_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.oit_availability_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.overlay (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.platoon_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.quests_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.ranked_battles_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.reactive_comm (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.referral_program_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.relogin_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.rest_bonus_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.restore_contoller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.rts_battles_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.screencast_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.season_provider (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.seasons_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.seniority_awards_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.special_sound_ctrl (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.state_tracker (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.telecom_rentals_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.trade_in (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.veh_comparison_basket (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.veh_post_progression_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.vehicle_playlists_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.w2gt_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.wallet (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.winback_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.wot_plus (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.wot_plus_controller (Runtime module namespace reference)
- gui.game_control — IMPORTS → gui.game_control.wotlda (Runtime module namespace reference)
- gui.game_control — IMPORTS → skeletons (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:11Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 115 relationships.
