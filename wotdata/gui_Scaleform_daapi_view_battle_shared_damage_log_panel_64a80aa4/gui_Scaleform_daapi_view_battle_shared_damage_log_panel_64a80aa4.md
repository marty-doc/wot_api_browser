# gui.Scaleform.daapi.view.battle.shared.damage_log_panel runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.damage_log_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:51Z
- Symbols: 300
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_LOG_MECHANIC_SHOT", 
    "BATTLE_LOG_SHELL_TYPES", 
    "BOT_DISPLAY_CLASS_NAMES", 
    "BattleDamageLogPanelMeta", 
    "BattleReplay", 
    "BitmaskHelper", 
    "DAMAGE_LOG", 
    "DAMAGE_LOG_SHELL_BG_TYPES", 
    "DamageLogPanel", 
    "EVENT_BUS_SCOPE", 
    "GRAPHICS", 
    "HIDDEN_SHELL", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "INGAME_GUI", 
    "ISettingsCore", 
    "VEHICLE_CLASS_NAME", 
    "_ALL_EVENTS_MASK", 
    "_ActionImgVOBuilder", 
    "_ActionImgVOModel", 
    "_AssistActionImgVOBuilder", 
    "_BET", 
    "_CriticalHitValueVOBuilder", 
    "_CritsShellVOBuilder", 
    "_DAMAGE_VALUE_VO_BUILDER", 
    "_DEFAULT_VEHICLE_VO_BUILDER", 
    "_DISPLAYED_EVENT_TYPES", 
    "_DISPLAYED_EVENT_TYPES_TO_CONTENT_MASK", 
    "_DamageActionImgVOBuilder", 
    "_DamageEfficiencyInfo", 
    "_DamageShellVOBuilder", 
    "_DamageValueVOBuilder", 
    "_EMPTY_SHELL_VO_BUILDER", 
    "_ETYPE", 
    "_ETYPE_TO_RECORD_VO_BUILDER", 
    "_EVENT_POSITIONS", 
    "_EVENT_POSITIONS_TO_CONTENT_MASK", 
    "_EVENT_POSITIONS_TO_RECORD_STYLE", 
    "_EmptyShellVOBuilder", 
    "_EpicDeathZoneVOBuilder", 
    "_FireDamageZoneVOBuilder", 
    "_IMAGES", 
    "_IVOBuilder", 
    "_LOGS_SETTINGS", 
    "_LogRecordVOBuilder", 
    "_LogViewComponent", 
    "_MODE_IMAGES", 
    "_MinefieldZoneVOBuilder", 
    "_NEGATIVE_EVENTS_MASK", 
    "_POSITIVE_EVENTS_MASK", 
    "_RECORD_STYLE", 
    "_ReceivedHitVehicleVOBuilder", 
    "_SHELL_TYPES_TO_STR", 
    "_ShellModeImgVOBuilder", 
    "_ShellModeImgVOModel", 
    "_ShellVOBuilder", 
    "_ShellVOModel", 
    "_StaticDeathZoneVOBuilder", 
    "_TOTAL_DAMAGE_SETTINGS_TO_CONTENT_MASK", 
    "_VEHICLE_CLASS_TAGS_ICONS", 
    "_VIEW_MODE", 
    "_VOModel", 
    "_VOModelProperty", 
    "_ValueVOBuilder", 
    "_ValueVOModel", 
    "_VehicleVOBuilder", 
    "_VehicleVOModel", 
    "_formatTotalValue", 
    "absolute_import", 
    "backport", 
    "defaultdict", 
    "dependency", 
    "gui_events", 
    "i18n", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ARENA_BONUS_TYPE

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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_MECHANIC_SHOT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BUSTLE_FEED_ACTIVE", 
    "NOT_DEFINED", 
    "SHELL_SWITCHER_CHARGED", 
    "SHELL_SWITCHER_NOT_CHARGED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getIndex

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getShellType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellDescr", 
      "withGold"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getType

- Kind: method
- Signature: (cls, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BOT_DISPLAY_CLASS_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AT_SPG_ELITE", 
    "BOSS", 
    "HEAVY_TANK_ELITE", 
    "LIGHT_TANK_ELITE", 
    "MEDIUM_TANK_ELITE", 
    "SPG_ELITE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_addDetailMessageBottomS", 
    "as_addDetailMessageTopS", 
    "as_detailStatsBottomS", 
    "as_detailStatsTopS", 
    "as_isDownAltButtonS", 
    "as_isDownCtrlButtonS", 
    "as_setSettingsDamageLogComponentS", 
    "as_summaryStatsS", 
    "as_updateSummaryAssistValueS", 
    "as_updateSummaryBlockedValueS", 
    "as_updateSummaryDamageValueS", 
    "as_updateSummaryStunValueS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_addDetailMessageBottomS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "value", 
      "actionTypeImg", 
      "vehicleTypeImg", 
      "vehicleName", 
      "shellTypeStr", 
      "shellTypeBG", 
      "shellModeImg"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_addDetailMessageTopS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "value", 
      "actionTypeImg", 
      "vehicleTypeImg", 
      "vehicleName", 
      "shellTypeStr", 
      "shellTypeBG", 
      "shellModeImg"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_detailStatsBottomS

- Kind: method
- Signature: (self, isVisible, isShortMode, messages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isShortMode", 
      "messages"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_detailStatsTopS

- Kind: method
- Signature: (self, isVisible, isShortMode, messages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isShortMode", 
      "messages"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_isDownAltButtonS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_isDownCtrlButtonS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_setSettingsDamageLogComponentS

- Kind: method
- Signature: (self, isVisible, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isColorBlind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_summaryStatsS

- Kind: method
- Signature: (self, damage, blocked, assist, stun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "damage", 
      "blocked", 
      "assist", 
      "stun"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryAssistValueS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryBlockedValueS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryDamageValueS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryStunValueS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleDamageLogPanelMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "bitIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DAMAGE_LOG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "ASSIST_STUN", 
    "BLOCKED_DAMAGE", 
    "EVENT_POSITIONS", 
    "SHOW_DETAILS", 
    "SHOW_EVENT_TYPES", 
    "TOTAL_DAMAGE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DAMAGE_LOG_SHELL_BG_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "EMPTY", 
    "GOLD", 
    "SPG", 
    "SPG_HE_NO_STUN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_DamageLogPanel__handleShowFullStats", 
    "_DamageLogPanel__isDamageSettingEnabled", 
    "_DamageLogPanel__onWinnerScreen", 
    "_addToBottomLog", 
    "_addToTopLog", 
    "_dispose", 
    "_handleHideCursor", 
    "_handleShowCursor", 
    "_handleShowExtendedInfo", 
    "_invalidateContent", 
    "_invalidateLogs", 
    "_invalidatePanelVisibility", 
    "_invalidateTotalDamages", 
    "_onEfficiencyReceived", 
    "_onPersonalEfficiencyLogSynced", 
    "_onPostMortemSwitched", 
    "_onSettingsChanged", 
    "_onTotalEfficiencyUpdated", 
    "_onVehicleControlling", 
    "_populate", 
    "_setSettings", 
    "_setTotalValue", 
    "_updateBottomLog", 
    "_updateTopLog", 
    "_updateTotalAssistValue", 
    "_updateTotalBlockedDamageValue", 
    "_updateTotalDamageValue", 
    "_updateTotalStunValue", 
    "isSwitchToVehicle", 
    "lobbyContext", 
    "sessionProvider", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleDamageLogPanelMeta.BattleDamageLogPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__handleShowFullStats

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__isDamageSettingEnabled

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__onWinnerScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._addToBottomLog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "value", 
      "actionTypeImg", 
      "vehicleTypeImg", 
      "vehicleName", 
      "shellTypeStr", 
      "shellTypeBG", 
      "shellModeImg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._addToTopLog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "value", 
      "actionTypeImg", 
      "vehicleTypeImg", 
      "vehicleName", 
      "shellTypeStr", 
      "shellTypeBG", 
      "shellModeImg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleHideCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleShowCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateLogs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 975, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidatePanelVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateTotalDamages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onEfficiencyReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onPersonalEfficiencyLogSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onTotalEfficiencyUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._setSettings

- Kind: method
- Signature: (self, isVisible, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isColorBlind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._setTotalValue

- Kind: method
- Signature: (self, etype, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "etype", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateBottomLog

- Kind: method
- Signature: (self, isVisible, isShortMode, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isShortMode", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTopLog

- Kind: method
- Signature: (self, isVisible, isShortMode, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isVisible", 
      "isShortMode", 
      "records"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalAssistValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalBlockedDamageValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalDamageValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalStunValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 1190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel.isSwitchToVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getCustomColorSettings

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getScreenConstants

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.HIDDEN_SHELL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider", 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1091, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ALL_EVENTS_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getImage", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder._getImage

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "actionTypeImg"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getImage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder._getImage

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packCrits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "critsCount", 
      "attackReasonID", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "127", 
      "False", 
      "16", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "damage", 
      "attackReasonID", 
      "isBurst", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isRoleAction", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "127", 
      "False", 
      "16", 
      "False", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packVisibility

- Kind: method
- Signature: (isVisible, isDirect, isRoleAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isVisible", 
      "isDirect", 
      "isRoleAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackAttackReason

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackCrits

- Kind: method
- Signature: (packedCrits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedCrits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackEntityDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackVisibility

- Kind: method
- Signature: (packedVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedVisibility"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder._getValue

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DAMAGE_VALUE_VO_BUILDER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DEFAULT_VEHICLE_VO_BUILDER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "ONLY_NEGATIVE", 
    "ONLY_POSITIVE", 
    "_OPTIONS", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.GroupSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 3795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_DamageActionImgVOBuilder__airstrikeIcon", 
    "_DamageActionImgVOBuilder__airstrikeZoneIcon", 
    "_DamageActionImgVOBuilder__artilleryIcon", 
    "_DamageActionImgVOBuilder__battleshipIcon", 
    "_DamageActionImgVOBuilder__berserkerIcon", 
    "_DamageActionImgVOBuilder__clingBranderDmgIcon", 
    "_DamageActionImgVOBuilder__corrodingShotDmgIcon", 
    "_DamageActionImgVOBuilder__deathZoneIcon", 
    "_DamageActionImgVOBuilder__destroyerIcon", 
    "_DamageActionImgVOBuilder__fireCircleDmgIcon", 
    "_DamageActionImgVOBuilder__fireIcon", 
    "_DamageActionImgVOBuilder__heRocketIcon", 
    "_DamageActionImgVOBuilder__mineFieldIcon", 
    "_DamageActionImgVOBuilder__ramIcon", 
    "_DamageActionImgVOBuilder__shotIcon", 
    "_DamageActionImgVOBuilder__smokeDmgIcon", 
    "_DamageActionImgVOBuilder__spawnBotDmgIcon", 
    "_DamageActionImgVOBuilder__thunderStrikeIcon", 
    "_DamageActionImgVOBuilder__wcIcon", 
    "_getImage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder._getImage

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_DamageEfficiencyInfo__damage", 
    "getAttackReasonID", 
    "getAttackerMechanicShotMode", 
    "getDamage", 
    "getSecondaryAttackReasonID", 
    "getShellType", 
    "isArtilleryEqDamage", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEqDamage", 
    "isBombersDamage", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEqDamage", 
    "isHERocket", 
    "isHidden", 
    "isMineFieldDamage", 
    "isMinefield", 
    "isMinefieldZone", 
    "isProtectionZoneDamage", 
    "isRam", 
    "isShellGold", 
    "isShot", 
    "isSpawnedBotExplosion", 
    "isSpawnedBotRam", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getAttackReasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getAttackerMechanicShotMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getSecondaryAttackReasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isArtilleryEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBattleshipStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBerserker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBomberEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBombersDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isClingBrander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isClingBranderRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isCorrodingShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDamagingSmoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDestroyerStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFireCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFireDamageZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFortArtilleryEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isHERocket

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMineFieldDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMinefield

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMinefieldZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isProtectionZoneDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isShellGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isSpawnedBotExplosion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isSpawnedBotRam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isStaticDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isThunderStrike

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isWorldCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/personal_efficiency_ctrl.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder._getValue

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EMPTY_SHELL_VO_BUILDER

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ETYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_BOTTOM", 
    "NEGATIVE_AT_TOP", 
    "_OPTIONS", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.GroupSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 3816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder._getShellTypeBg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder._getShellTypeStr

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder._getShellTypeBg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder._getShellTypeStr

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder._getShellTypeBg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder._getShellTypeStr

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IMAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "DAMAGELOG_AIRSTRIKE_ENEMY_16X16", 
    "DAMAGELOG_AIRSTRIKE_EQ_16X16", 
    "DAMAGELOG_AIRSTRIKE_EQ_ENEMY_16X16", 
    "DAMAGELOG_ARTILLERY_16X16", 
    "DAMAGELOG_ARTILLERY_ENEMY_16X16", 
    "DAMAGELOG_ARTILLERY_EQ_16X16", 
    "DAMAGELOG_ARTILLERY_EQ_ENEMY_16X16", 
    "DAMAGELOG_ASSIST_16X16", 
    "DAMAGELOG_BERSERKER_16X16", 
    "DAMAGELOG_BURN_ENEMY_16X16", 
    "DAMAGELOG_BUSTLE_FEED_16X16", 
    "DAMAGELOG_BY_MINE_FIELD_16X16", 
    "DAMAGELOG_CLING_BRANDER_16X16", 
    "DAMAGELOG_CLING_BRANDER_ENEMY_16X16", 
    "DAMAGELOG_COORDINATE_16X16", 
    "DAMAGELOG_CORRODING_SHOT_16X16", 
    "DAMAGELOG_CORRODING_SHOT_ENEMY_16X16", 
    "DAMAGELOG_CORROSION_16X16", 
    "DAMAGELOG_CRITICAL_16X16", 
    "DAMAGELOG_CRITICAL_ENEMY_16X16", 
    "DAMAGELOG_DAMAGE_16X16", 
    "DAMAGELOG_DAMAGE_DETAIL", 
    "DAMAGELOG_DAMAGE_ENEMY_16X16", 
    "DAMAGELOG_DAMAGE_TOTAL", 
    "DAMAGELOG_DISCOVER_16X16", 
    "DAMAGELOG_DMG_BY_SMOKE_16X16", 
    "DAMAGELOG_DMG_BY_SPAWNED_BOT_16X16", 
    "DAMAGELOG_FIRE_16X16", 
    "DAMAGELOG_FIRE_CIRCLE_16X16", 
    "DAMAGELOG_FIRE_CIRCLE_ENEMY_16X16", 
    "DAMAGELOG_FORT_ARTILLERY_16X16", 
    "DAMAGELOG_HE_ROCKET_16X16", 
    "DAMAGELOG_HE_ROCKET_ENEMY_16X16", 
    "DAMAGELOG_ICON_WORLD_COLLISION", 
    "DAMAGELOG_IMMOBILIZED_16X16", 
    "DAMAGELOG_KILL_16X16", 
    "DAMAGELOG_MINE_FIELD_16X16", 
    "DAMAGELOG_RAM_16X16", 
    "DAMAGELOG_RAM_ENEMY_16X16", 
    "DAMAGELOG_REFLECT_16X16", 
    "DAMAGELOG_SHELL_SWITCHER_ALT_16X16", 
    "DAMAGELOG_SHELL_SWITCHER_DEF_16X16", 
    "DAMAGELOG_STATIC_DEATH_ZONE_16X16", 
    "DAMAGELOG_STUN_16X16", 
    "DAMAGELOG_THUNDER_STRIKE_16X16", 
    "DAMAGELOG_THUNDER_STRIKE_ENEMY_16X16", 
    "DAMAGELOG_YOUR_SPAWNED_BOT_DMG_16X16", 
    "DAMAGE_LOG_DETAIL_NO_BORDER", 
    "DAMAGE_LOG_DETAIL_TOP", 
    "WHITE_ICON_AT_SPG_16X16", 
    "WHITE_ICON_AT_SPG_ELITE_16X16", 
    "WHITE_ICON_BOSS_16X16", 
    "WHITE_ICON_BUNKER_16X16", 
    "WHITE_ICON_HEAVYTANK_16X16", 
    "WHITE_ICON_HEAVYTANK_ELITE_16X16", 
    "WHITE_ICON_LIGHTTANK_16X16", 
    "WHITE_ICON_LIGHTTANK_ELITE_16X16", 
    "WHITE_ICON_MEDIUM_TANK_16X16", 
    "WHITE_ICON_MEDIUM_TANK_ELITE_16X16", 
    "WHITE_ICON_SPG_16X16", 
    "WHITE_ICON_SPG_ELITE_16X16"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_buildLogMessageVO", 
    "_getLogMessages", 
    "addToLog", 
    "clear", 
    "dispose", 
    "initialize", 
    "invalidate", 
    "updateLog"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent._buildLogMessageVO

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent._getLogMessages

- Kind: method
- Signature: (self, contentMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contentMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.addToLog

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.initialize

- Kind: method
- Signature: (self, setListProxyMethod, addToListProxyMethod, efficiencyCtrl, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "setListProxyMethod", 
      "addToListProxyMethod", 
      "efficiencyCtrl", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.updateLog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "contentMask", 
      "viewMode", 
      "recordStyle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder._getShellTypeBg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder._getShellTypeStr

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._NEGATIVE_EVENTS_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._POSITIVE_EVENTS_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._RECORD_STYLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FULL", 
    "SHORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_populateVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder._populateVO

- Kind: method
- Signature: (self, vehicleVO, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleVO", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getShellModeImg", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder._getShellModeImg

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "shellModeImg"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder._getShellTypeBg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder._getShellTypeStr

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "shellTypeBG", 
    "shellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getShellTypeBg", 
    "_getShellTypeStr"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder._getShellTypeBg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder._getShellTypeStr

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIDE", 
    "SHOW_ALWAYS", 
    "SHOW_BY_ALT_PRESS", 
    "_OPTIONS", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.GroupSetting"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 3772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModelProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getValue", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder._getValue

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populateVO", 
    "buildVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder._populateVO

- Kind: method
- Signature: (self, vehicleVO, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleVO", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder.buildVO

- Kind: method
- Signature: (self, info, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "vehicleName", 
    "vehicleTypeImg"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel._formatTotalValue

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/damage_log_panel.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.damage_log_panel.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_MECHANIC_SHOT — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BATTLE_LOG_SHELL_TYPES — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BOT_DISPLAY_CLASS_NAMES — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_addDetailMessageBottomS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_addDetailMessageTopS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_detailStatsBottomS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_detailStatsTopS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_isDownAltButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_isDownCtrlButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_setSettingsDamageLogComponentS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_summaryStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryAssistValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryBlockedValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryDamageValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta.as_updateSummaryStunValueS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BattleDamageLogPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DAMAGE_LOG_SHELL_BG_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DAMAGE_LOG — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__handleShowFullStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__isDamageSettingEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._DamageLogPanel__onWinnerScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._addToBottomLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._addToTopLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleHideCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleShowCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._handleShowExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateLogs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidatePanelVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._invalidateTotalDamages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onEfficiencyReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onPersonalEfficiencyLogSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onTotalEfficiencyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._setTotalValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateBottomLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTopLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalAssistValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalBlockedDamageValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalDamageValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel._updateTotalStunValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel.isSwitchToVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.DamageLogPanel — INHERITS → gui.Scaleform.daapi.view.meta.BattleDamageLogPanelMeta.BattleDamageLogPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.GRAPHICS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder._getImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOModel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder._getImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._AssistActionImgVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packCrits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.packVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackAttackReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackCrits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackEntityDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._BET.unpackVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CriticalHitValueVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._CritsShellVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DISPLAYED_EVENT_TYPES — INHERITS → account_helpers.settings_core.options.GroupSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder._getImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageActionImgVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ActionImgVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getAttackReasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getSecondaryAttackReasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.getShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isArtilleryEqDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBattleshipStrike (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBerserker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBomberEqDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isBombersDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isClingBrander (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isClingBranderRam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isCorrodingShot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDamagingSmoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDeathZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isDestroyerStrike (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFire (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFireCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFireDamageZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isFortArtilleryEqDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isHERocket (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMineFieldDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMinefield (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isMinefieldZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isProtectionZoneDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isRam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isShellGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isShot (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isSpawnedBotExplosion (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isSpawnedBotRam (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isStaticDeathZone (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isThunderStrike (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo.isWorldCollision (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageEfficiencyInfo — INHERITS → gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageShellVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ETYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EVENT_POSITIONS — INHERITS → account_helpers.settings_core.options.GroupSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EpicDeathZoneVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._FireDamageZoneVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IMAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogRecordVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent._buildLogMessageVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent._getLogMessages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.addToLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent.updateLog (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._LogViewComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._MinefieldZoneVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._RECORD_STYLE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder._populateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ReceivedHitVehicleVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder._getShellModeImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellModeImgVOModel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOModel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder._getShellTypeBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder._getShellTypeStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._StaticDeathZoneVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ShellVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VIEW_MODE — INHERITS → account_helpers.settings_core.options.GroupSetting (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModelProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._ValueVOModel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder._populateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder.buildVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._IVOBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOModel — INHERITS → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VOModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._DamageValueVOBuilder (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._EmptyShellVOBuilder (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.battle.shared.damage_log_panel._VehicleVOBuilder (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.damage_log_panel — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:51Z | runtime_introspection | Read-only REPL inventory: 300 symbols and 296 relationships.
