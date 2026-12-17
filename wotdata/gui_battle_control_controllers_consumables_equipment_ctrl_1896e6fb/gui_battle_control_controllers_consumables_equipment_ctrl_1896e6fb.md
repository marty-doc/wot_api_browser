# gui.battle_control.controllers.consumables.equipment_ctrl runtime API

- Module: gui.battle_control.controllers.consumables.equipment_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:10Z
- Symbols: 416
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.consumables.equipment_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 129, 
  "attribute_names": [
    "ANIMATION_TYPES", 
    "ARENA_BONUS_TYPE", 
    "BATTLE_CTRL_ID", 
    "BATTLE_MARKERS_CONSTS", 
    "BaseAbilityItem", 
    "BasePassiveAbilityItem", 
    "BaseReplayAbilityItem", 
    "BigWorld", 
    "CGFAbilityItem", 
    "CGFPassiveAbilityItem", 
    "CGFReplayAbilityItem", 
    "CGFReplayPassiveAbilityItem", 
    "CONST_CONTAINER", 
    "CTRL_MODE_NAME", 
    "DynComponentsGroupItem", 
    "DynComponentsGroupPassiveItem", 
    "DynComponentsGroupPassiveReplayItem", 
    "DynComponentsGroupReplayItem", 
    "EPIC_SOUND", 
    "EQUIPMENT_STAGES", 
    "EQUIPMENT_TYPES", 
    "EquipmentSound", 
    "EquipmentsController", 
    "EquipmentsReplayPlayer", 
    "Event", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ITEM_TYPES", 
    "IgnoreEntitySelection", 
    "InCooldownError", 
    "MethodsRules", 
    "NeedEntitySelection", 
    "NotApplyingError", 
    "NotReadyError", 
    "Optional", 
    "POI_EQUIPMENT_TAG", 
    "PoiTypesByPoiEquipmentName", 
    "PoiUnavailableError", 
    "R", 
    "ReprInjector", 
    "SoftException", 
    "SoundGroups", 
    "VEHICLE_COMPLEX_ITEMS", 
    "VEHICLE_SETTING", 
    "_ActivationError", 
    "_AfterburningItem", 
    "_ArcadeArtilleryItem", 
    "_ArcadeBomberItem", 
    "_ArcadeMineFieldEpicBattleItem", 
    "_ArcadeMineFieldItem", 
    "_ArcadeSmokeItem", 
    "_ArtilleryAOEFort", 
    "_ArtilleryItem", 
    "_AutoItem", 
    "_BattleRoyaleBomber", 
    "_BattleRoyaleSmokeItem", 
    "_BomberItem", 
    "_DAMAGE_PANEL_EQUIPMENT", 
    "_EQUIPMENT_TAG_TO_ITEM", 
    "_EpicArtilleryItem", 
    "_EquipmentItem", 
    "_EventArtilleryItem", 
    "_ExpandedItem", 
    "_ExtinguisherItem", 
    "_GameplayConsumableItem", 
    "_InspireItem", 
    "_MedKitItem", 
    "_OrderItem", 
    "_PoiArtilleryItem", 
    "_PoiEquipmentItemVS", 
    "_REPLAY_EQUIPMENT_TAG_TO_ITEM", 
    "_ReconItem", 
    "_RefillEquipmentItem", 
    "_RegenerationKitItem", 
    "_RepairCrewAndModules", 
    "_RepairKitItem", 
    "_RepairPointItem", 
    "_ReplayAfterburningItem", 
    "_ReplayArcadeArtilleryItem", 
    "_ReplayArtilleryAOEFort", 
    "_ReplayArtilleryItem", 
    "_ReplayBomberItem", 
    "_ReplayItem", 
    "_ReplayLargeRepairKitBattleRoyaleItem", 
    "_ReplayMedKitItem", 
    "_ReplayOrderItem", 
    "_ReplayPoiArtilleryItem", 
    "_ReplayPoiEquipmentItemVS", 
    "_ReplayPoiRadarItem", 
    "_ReplayReconItem", 
    "_ReplayRegenerationKitBattleRoyaleItem", 
    "_ReplayRepairKitItem", 
    "_ReplaySmokeItem", 
    "_SmokeItem", 
    "_StealthRadarItem", 
    "_TriggerItem", 
    "_VisualScriptItem", 
    "_getBomberItem", 
    "_getInitialTagsAndClass", 
    "_getSmokeItem", 
    "_isBattleRoyaleBattle", 
    "_logger", 
    "_poiItemFactory", 
    "_replayPoiItemFactory", 
    "_replayTriggerItemFactory", 
    "_triggerItemFactory", 
    "absolute_import", 
    "artefacts", 
    "avatar_getter", 
    "backport", 
    "collectEquipmentItem", 
    "collectEquipmentTrigger", 
    "dependency", 
    "division", 
    "findFirst", 
    "forEach", 
    "getShotTargetInfo", 
    "i18n", 
    "itertools", 
    "listvalues", 
    "logging", 
    "makeExtraName", 
    "namedtuple", 
    "partial", 
    "round", 
    "vehicle_getter", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ANIMATION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CENTER_COUNTER", 
    "DARK_COLOR_TRANSFORM", 
    "FILL_PARTIALLY", 
    "GREEN_GLOW_HIDE", 
    "GREEN_GLOW_SHOW", 
    "MOVE_GREEN_BAR_DOWN", 
    "MOVE_GREEN_BAR_UP", 
    "MOVE_ORANGE_BAR_DOWN", 
    "MOVE_ORANGE_BAR_UP", 
    "NONE", 
    "SHOW_COUNTER_GREEN", 
    "SHOW_COUNTER_ORANGE", 
    "TIMER_INVISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.BATTLE_MARKERS_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COLORS", 
    "COLOR_GREEN", 
    "COLOR_RED", 
    "COLOR_YELLOW", 
    "VEHICLE_TYPE_AT_SPG", 
    "VEHICLE_TYPE_HEAVY_AT_SPG", 
    "VEHICLE_TYPE_HEAVY_SPG", 
    "VEHICLE_TYPE_HEAVY_TANK", 
    "VEHICLE_TYPE_LIGHT_TANK", 
    "VEHICLE_TYPE_MEDIUM_AT_SPG", 
    "VEHICLE_TYPE_MEDIUM_SPG", 
    "VEHICLE_TYPE_MEDIUM_TANK", 
    "VEHICLE_TYPE_SPG"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCooldownSeconds", 
    "_getDurationSeconds", 
    "getEntitiesIterator", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem._getCooldownSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1036, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem._getDurationSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BaseReplayAbilityItem__cooldownTime", 
    "getCooldownPercents", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.getCooldownPercents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.getReplayTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CGFAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CGFPassiveAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CGFReplayAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CGFReplayPassiveAbilityItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.CTRL_MODE_NAME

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

### gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupPassiveItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupPassiveReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_soundMap", 
    "getSounds", 
    "playReady", 
    "playSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.getSounds

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.playReady

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.playSound

- Kind: method
- Signature: (ID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_EquipmentsController__arena", 
    "_EquipmentsController__equipmentCount", 
    "_EquipmentsController__preferredPosition", 
    "_doChangeSetting", 
    "_eManager", 
    "_equipments", 
    "_findExtendItem", 
    "_order", 
    "canActivate", 
    "cancel", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "consumePreferredPosition", 
    "createItem", 
    "getActivationCode", 
    "getControllerID", 
    "getEquipment", 
    "getEquipmentByIDx", 
    "getEquipmentByName", 
    "getEquipmentNameByID", 
    "getEquipments", 
    "getOrderedEquipments", 
    "getOrderedEquipmentsLayout", 
    "hasEquipment", 
    "hideMarker", 
    "iterEquipmentsByTag", 
    "notifyPlayerVehicleSet", 
    "onCombatEquipmentUsed", 
    "onEquipmentAdded", 
    "onEquipmentCooldownInPercent", 
    "onEquipmentCooldownTime", 
    "onEquipmentMarkerShown", 
    "onEquipmentReset", 
    "onEquipmentUpdated", 
    "onEquipmentsCleared", 
    "resetEquipment", 
    "setEquipment", 
    "setServerPrevStage", 
    "showMarker", 
    "startControl", 
    "stopControl", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.shared.utils.MethodsRules.MethodsRules", 
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController._doChangeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController._findExtendItem

- Kind: method
- Signature: (cls, isReplay, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "isReplay", 
      "name"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.changeSettingByTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tag", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.consumePreferredPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipment

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentByIDx

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentByName

- Kind: method
- Signature: (self, equipmentName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipmentName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentNameByID

- Kind: method
- Signature: (self, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getOrderedEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getOrderedEquipmentsLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.hasEquipment

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.hideMarker

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.iterEquipmentsByTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "condition"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.notifyPlayerVehicleSet

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.resetEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.setEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.setServerPrevStage

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.showMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "eq", 
      "pos", 
      "direction", 
      "time", 
      "team"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1403, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.updateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_EquipmentsReplayPlayer__callbackID", 
    "_EquipmentsReplayPlayer__callbackTimeID", 
    "_EquipmentsReplayPlayer__percentGetters", 
    "_EquipmentsReplayPlayer__percents", 
    "_EquipmentsReplayPlayer__tick", 
    "_EquipmentsReplayPlayer__tickInSeconds", 
    "_EquipmentsReplayPlayer__timeGetters", 
    "_EquipmentsReplayPlayer__timeLoop", 
    "_EquipmentsReplayPlayer__timeLoopInSeconds", 
    "_EquipmentsReplayPlayer__times", 
    "canActivate", 
    "changeSetting", 
    "changeSettingByTag", 
    "clear", 
    "createItem", 
    "getActivationCode", 
    "setEquipment"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.changeSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar", 
      "idx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tag", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.createItem

- Kind: method
- Signature: (cls, descriptor, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.setEquipment

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.IgnoreEntitySelection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.InCooldownError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.NeedEntitySelection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.NotApplyingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.NotReadyError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.POI_EQUIPMENT_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getPoiName"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError._getPoiName

- Kind: method
- Signature: (equipmentName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "equipmentName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.VEHICLE_SETTING

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVATE_EQUIPMENT", 
    "AUTOROTATION_ENABLED", 
    "CURRENT_SHELLS", 
    "NEXT_SHELLS", 
    "RELOAD_PARTIAL_CLIP", 
    "RESET_FULL_CLIP", 
    "SIEGE_MODE_ENABLED"
  ], 
  "bases": []
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActivationError(key, ctx)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "ctx", 
    "key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActivationError object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActivationError object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError", 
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

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError.ctx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError.key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ACTIVATED_SOUND_ID", 
    "_ALMOST_CHARGED_SOUND_ID", 
    "_AfterburningItem__almostChargedSound", 
    "_AfterburningItem__almostChargedSoundCbId", 
    "_AfterburningItem__cleanAlmostReadySound", 
    "_AfterburningItem__cleanFullReadySound", 
    "_AfterburningItem__createAndPlaySound", 
    "_AfterburningItem__fullyChargedSoundCbId", 
    "_AfterburningItem__playSoundOnce", 
    "_AfterburningItem__playingSoundObj", 
    "_AfterburningItem__processReadyStateSounds", 
    "_AfterburningItem__totalConsumingTime", 
    "_AfterburningItem__totalCooldownTime", 
    "_AfterburningItem__totalDeployingTime", 
    "_AfterburningItem__totalRechargingTime", 
    "_EXAUSTED_SOUND_ID", 
    "_FULL_CHARGE_DELAY_SOUND_TIME", 
    "_STOPPED_BY_USER_SOUND_ID", 
    "_cleanReadyStageSounds", 
    "_playAlmostChargedSound", 
    "_playChargedSound", 
    "_prevTimeRemaining", 
    "_soundUpdate", 
    "becomeReady", 
    "canActivate", 
    "clear", 
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__cleanAlmostReadySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__cleanFullReadySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__createAndPlaySound

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__playSoundOnce

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__processReadyStateSounds

- Kind: method
- Signature: (self, timeRemaining)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeRemaining"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._cleanReadyStageSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._playAlmostChargedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._playChargedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._soundUpdate

- Kind: method
- Signature: (self, prevQuantity, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevQuantity", 
      "quantity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.becomeReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAimingControlMode", 
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getErrorMsg", 
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getErrorMsg", 
    "getAimingControlMode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEnemyMarker", 
    "getEnemyMarkerColor", 
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getEnemyMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getEnemyMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getErrorMsg"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getErrorMsg"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAimingControlMode", 
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._DAMAGE_PANEL_EQUIPMENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EXTINGUISHER", 
    "MEDKIT", 
    "REPAIRKIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getAimingControlMode", 
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "_animationType", 
    "_descriptor", 
    "_getMarkerConfig", 
    "_getMarkerConfigName", 
    "_getMarkerConfigTextColor", 
    "_index", 
    "_isLocked", 
    "_prevQuantity", 
    "_prevStage", 
    "_quantity", 
    "_serverPrevStage", 
    "_soundUpdate", 
    "_stage", 
    "_tags", 
    "_timeRemaining", 
    "_totalTime", 
    "activate", 
    "alreadyReady", 
    "becomeAvailable", 
    "becomeReady", 
    "canActivate", 
    "canDeactivate", 
    "clear", 
    "deactivate", 
    "getActivationCode", 
    "getAnimationType", 
    "getDescriptor", 
    "getEnemyMarker", 
    "getEnemyMarkerColor", 
    "getEntitiesIterator", 
    "getEquipmentID", 
    "getMarker", 
    "getMarkerColor", 
    "getPrevQuantity", 
    "getPrevStage", 
    "getQuantity", 
    "getStage", 
    "getTags", 
    "getTimeRemaining", 
    "getTotalTime", 
    "index", 
    "isAvailableToUse", 
    "isAvatar", 
    "isInCooldown", 
    "isInPreparing", 
    "isLocked", 
    "isQuantityUsed", 
    "isReady", 
    "isReusable", 
    "isValid", 
    "setIndex", 
    "setLocked", 
    "setQuantity", 
    "setServerPrevStage", 
    "showMarker", 
    "showMinimapMarker", 
    "update", 
    "updateMapCase", 
    "wasPreparationCanceled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfig

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfigName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfigTextColor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enemy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._soundUpdate

- Kind: method
- Signature: (self, prevQuantity, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevQuantity", 
      "quantity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.alreadyReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.becomeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.becomeReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.canDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEnemyMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEnemyMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEquipmentID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getPrevQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getPrevStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isAvailableToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isInCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isInPreparing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isQuantityUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isReusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setLocked

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setQuantity

- Kind: method
- Signature: (self, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quantity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setServerPrevStage

- Kind: method
- Signature: (self, prevStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevStage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.showMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.showMinimapMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.wasPreparationCanceled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_canActivate", 
    "_canApplyForEntity", 
    "_getEntitiesAreSafeKey", 
    "_getEntityIsSafeKey", 
    "_getEntityUserString", 
    "canActivate", 
    "getActivationCode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._canApplyForEntity

- Kind: method
- Signature: (self, entityName, deviceStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "deviceStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntitiesAreSafeKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntityIsSafeKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntityUserString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "canActivate", 
    "getActivationCode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._InspireItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_canActivate", 
    "_canApplyForEntity", 
    "_getEntitiesAreSafeKey", 
    "_getEntityIsSafeKey", 
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._canApplyForEntity

- Kind: method
- Signature: (self, entityName, deviceStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "deviceStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._getEntitiesAreSafeKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._getEntityIsSafeKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ACTIVATION_COOLDOWN", 
    "_OrderItem__sessionProvider", 
    "_getErrorMsg", 
    "_lastActivationTime", 
    "_needActivateMapCase", 
    "activate", 
    "canActivate", 
    "deactivate", 
    "getAimingControlMode", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem._needActivateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getErrorMsg", 
    "canActivate", 
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getErrorMsg", 
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PRE_REFILL_TIME", 
    "_preRefill", 
    "_refillComplete", 
    "_sessionProvider", 
    "clear", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem._preRefill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem._refillComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canActivate", 
    "getActivationCode", 
    "getAnimationType"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getEntitiesAreSafeKey", 
    "_getEntityUserString", 
    "canActivate", 
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules._getEntitiesAreSafeKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules._getEntityUserString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_canActivate", 
    "_getEntitiesAreSafeKey", 
    "_getEntityIsSafeKey", 
    "_getEntityUserString", 
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntitiesAreSafeKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntityIsSafeKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntityUserString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getEntitiesIterator", 
    "getTags"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_ACTIVATED_SOUND_ID", 
    "_ALMOST_CHARGED_SOUND_ID", 
    "_EXAUSTED_SOUND_ID", 
    "_FULL_CHARGE_DELAY_SOUND_TIME", 
    "_ReplayAfterburningItem__almostChargedSound", 
    "_ReplayAfterburningItem__almostChargedSoundCbId", 
    "_ReplayAfterburningItem__cleanAlmostReadySound", 
    "_ReplayAfterburningItem__cleanFullReadySound", 
    "_ReplayAfterburningItem__createAndPlaySound", 
    "_ReplayAfterburningItem__fullyChargedSoundCbId", 
    "_ReplayAfterburningItem__playSoundOnce", 
    "_ReplayAfterburningItem__playingSoundObj", 
    "_ReplayAfterburningItem__processReadyStateSounds", 
    "_ReplayAfterburningItem__totalConsumingTime", 
    "_ReplayAfterburningItem__totalCooldownTime", 
    "_ReplayAfterburningItem__totalDeployingTime", 
    "_ReplayAfterburningItem__totalRechargingTime", 
    "_STOPPED_BY_USER_SOUND_ID", 
    "_cleanReadyStageSounds", 
    "_playAlmostChargedSound", 
    "_playChargedSound", 
    "_prevTimeRemaining", 
    "_soundUpdate", 
    "becomeReady", 
    "canActivate", 
    "clear", 
    "getEntitiesIterator", 
    "getTags", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__cleanAlmostReadySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__cleanFullReadySound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__createAndPlaySound

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__playSoundOnce

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sound"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__processReadyStateSounds

- Kind: method
- Signature: (self, timeRemaining)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeRemaining"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._cleanReadyStageSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._playAlmostChargedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._playChargedSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._soundUpdate

- Kind: method
- Signature: (self, prevQuantity, quantity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevQuantity", 
      "quantity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.becomeReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem"
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEnemyMarker", 
    "getEnemyMarkerColor", 
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getEnemyMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getEnemyMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMarker", 
    "getMarkerColor"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem.getMarkerColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAimingControlMode", 
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReplayItem__cooldownTime", 
    "canActivate", 
    "getCooldownPercents", 
    "getEntitiesIterator", 
    "getReplayTimeRemaining", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getCooldownPercents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getReplayTimeRemaining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ReplayLargeRepairKitBattleRoyaleItem__totalCooldownTime", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ReplayOrderItem__sessionProvider", 
    "_needActivateMapCase", 
    "deactivate", 
    "getAimingControlMode", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem._needActivateMapCase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getErrorMsg", 
    "canActivate"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getErrorMsg", 
    "getAnimationType", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem", 
    "gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_ReplayRegenerationKitBattleRoyaleItem__healTime", 
    "_ReplayRegenerationKitBattleRoyaleItem__totalCooldownTime", 
    "update"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getEntitiesIterator"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMarker"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem.getMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._StealthRadarItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getActivationCode"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem.getActivationCode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getAimingControlMode", 
    "_getComponent", 
    "_getErrorMsg", 
    "canActivate", 
    "canDeactivate", 
    "deactivate", 
    "getAnimationType", 
    "getEntitiesIterator", 
    "update", 
    "updateMapCase"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getAimingControlMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getErrorMsg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1069, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.canActivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entityName", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.canDeactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.getAnimationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.getEntitiesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.update

- Kind: method
- Signature: (self, quantity, stage, timeRemaining, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.updateMapCase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stage"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._getBomberItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime", 
      "tags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._getInitialTagsAndClass

- Kind: function
- Signature: (descriptor, tagsToItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descriptor", 
      "tagsToItems"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._getSmokeItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime", 
      "tags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._isBattleRoyaleBattle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._logger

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

### gui.battle_control.controllers.consumables.equipment_ctrl._poiItemFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime", 
      "tag"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._replayPoiItemFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime", 
      "tag"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._replayTriggerItemFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime", 
      "tags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 2184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl._triggerItemFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "descriptor", 
      "quantity", 
      "stage", 
      "timeRemaining", 
      "totalTime", 
      "tags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/consumables/equipment_ctrl.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.collectEquipmentItem

- Kind: function
- Signature: (equipmentName, isReplay, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "equipmentName", 
      "isReplay", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.collectEquipmentTrigger

- Kind: function
- Signature: (equipmentName, isReplay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "equipmentName", 
      "isReplay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.forEach

- Kind: function
- Signature: (function, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "function", 
      "sequence"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.getShotTargetInfo

- Kind: function
- Signature: (vehicle, preferredTargetPoint, gunRotator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "preferredTargetPoint", 
      "gunRotator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/__init__.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.makeExtraName

- Kind: function
- Signature: (entityName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entityName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.namedtuple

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

### gui.battle_control.controllers.consumables.equipment_ctrl.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.equipment_ctrl.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "ndigits"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.consumables.equipment_ctrl.viewitems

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

### gui.battle_control.controllers.consumables.equipment_ctrl.viewvalues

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
    "first_line": 296, 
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

- gui.battle_control.controllers.consumables.equipment_ctrl.ANIMATION_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BATTLE_MARKERS_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem._getCooldownSeconds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem._getDurationSeconds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.getCooldownPercents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.getReplayTimeRemaining (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.CGFAbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.CGFPassiveAbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.CGFReplayAbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.CGFReplayPassiveAbilityItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BaseAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupPassiveItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BasePassiveAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupPassiveReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.DynComponentsGroupReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.BaseReplayAbilityItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.getSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.playReady (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound.playSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentSound — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController._doChangeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController._findExtendItem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.cancel (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.changeSettingByTag (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.consumePreferredPosition (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.createItem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentByIDx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentByName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipmentNameByID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getEquipments (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getOrderedEquipments (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.getOrderedEquipmentsLayout (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.hasEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.hideMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.iterEquipmentsByTag (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.notifyPlayerVehicleSet (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.resetEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.setEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.setServerPrevStage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.showMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController.updateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tick (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__tickInSeconds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer._EquipmentsReplayPlayer__timeLoopInSeconds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.changeSetting (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.changeSettingByTag (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.createItem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer.setEquipment (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsReplayPlayer — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl.EquipmentsController (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.IgnoreEntitySelection — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.InCooldownError — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.delay (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.isSkipable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.processDelayer (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.skip (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules.skipListenerNotification (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.NeedEntitySelection — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.NotApplyingError — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.NotReadyError — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError._getPoiName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.PoiUnavailableError — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector.simple (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector.withParent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._asdict (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._make (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError._replace (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError.ctx (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError.key (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._ActivationError — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__cleanAlmostReadySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__cleanFullReadySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__createAndPlaySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__playSoundOnce (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._AfterburningItem__processReadyStateSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._cleanReadyStageSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._playAlmostChargedSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._playChargedSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem._soundUpdate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem.becomeReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._AfterburningItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeBomberItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldEpicBattleItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeMineFieldItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArcadeSmokeItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getEnemyMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getEnemyMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryAOEFort — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._AutoItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleBomber — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._BattleRoyaleSmokeItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._BomberItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._DAMAGE_PANEL_EQUIPMENT — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EpicArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfig (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfigName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._getMarkerConfigTextColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem._soundUpdate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.activate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.canDeactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.deactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getAnimationType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEnemyMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEnemyMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getEquipmentID (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getPrevQuantity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getPrevStage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getQuantity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getStage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTimeRemaining (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.getTotalTime (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isAvatar (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isInCooldown (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isInPreparing (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isLocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isQuantityUsed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isValid (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setIndex (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setLocked (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setQuantity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.setServerPrevStage (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.showMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.showMinimapMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.updateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.alreadyReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.becomeAvailable (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.becomeReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.index (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isAvailableToUse (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.isReusable (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem.wasPreparationCanceled (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._EventArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._canApplyForEntity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntitiesAreSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntityIsSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem._getEntityUserString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ExtinguisherItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._GameplayConsumableItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._InspireItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._canApplyForEntity (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._getEntitiesAreSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem._getEntityIsSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._MedKitItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem._needActivateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.activate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.deactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem.updateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReconItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem._preRefill (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem._refillComplete (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem.getAnimationType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RegenerationKitItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules._getEntitiesAreSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules._getEntityUserString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairCrewAndModules — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntitiesAreSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntityIsSafeKey (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem._getEntityUserString (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ExpandedItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairKitItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._RefillEquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._RepairPointItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__cleanAlmostReadySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__cleanFullReadySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__createAndPlaySound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__playSoundOnce (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._ReplayAfterburningItem__processReadyStateSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._cleanReadyStageSounds (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._playAlmostChargedSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._playChargedSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem._soundUpdate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.clear (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.getTags (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem.becomeReady (Runtime property descriptor)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayAfterburningItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArcadeArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getEnemyMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getEnemyMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryAOEFort — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem.getMarkerColor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayBomberItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getCooldownPercents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.getReplayTimeRemaining (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayLargeRepairKitBattleRoyaleItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayMedKitItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem._needActivateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.deactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._PoiArtilleryItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiArtilleryItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS.getAnimationType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._PoiEquipmentItemVS (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiRadarItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayPoiEquipmentItemVS (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayReconItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRegenerationKitBattleRoyaleItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplayRepairKitItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._ReplaySmokeItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._ReplayOrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem.getMarker (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._SmokeItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._StealthRadarItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._OrderItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem.getActivationCode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._EquipmentItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getAimingControlMode (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem._getErrorMsg (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.canActivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.canDeactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.deactivate (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.getAnimationType (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.getEntitiesIterator (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.update (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — DECLARES_METHOD → gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem.updateMapCase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.equipment_ctrl._VisualScriptItem — INHERITS → gui.battle_control.controllers.consumables.equipment_ctrl._TriggerItem (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.equipment_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.equipment_ctrl — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.equipment_ctrl — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → gui.battle_control.vehicle_getter (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → items.artefacts (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → itertools (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.equipment_ctrl — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:10Z | runtime_introspection | Read-only REPL inventory: 416 symbols and 410 relationships.
