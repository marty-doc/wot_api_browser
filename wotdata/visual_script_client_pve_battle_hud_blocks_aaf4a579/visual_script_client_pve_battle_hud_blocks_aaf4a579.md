# visual_script_client.pve_battle_hud_blocks runtime API

- Module: visual_script_client.pve_battle_hud_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:12Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### visual_script_client.pve_battle_hud_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ClientBattleHUDWidgetSettings", 
    "PropertySlotSpec", 
    "SLOT_TYPE", 
    "SetAllyListSettings", 
    "SetBattleCommunicationsSettings", 
    "SetChatSettings", 
    "SetEnemyListSettings", 
    "SetMinimapSettings", 
    "SetPrebattleCountdownSettings", 
    "SetPrimaryObjectiveSettings", 
    "SetProgressCounterSettings", 
    "SetRespawnHUDSetting", 
    "SetSecondaryObjectiveSettings", 
    "SettingType", 
    "WidgetType", 
    "_logger", 
    "absolute_import", 
    "arrayOf", 
    "dependencyImporter", 
    "getPveHudLogger", 
    "settings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClientBattleHUDWidgetSettings__getSettingValue", 
    "_ClientBattleHUDWidgetSettings__makeSettingsSlot", 
    "_ID_SLOT", 
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE", 
    "_execute", 
    "blockAspects", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta"
  ]
}

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__getSettingValue

- Kind: method
- Signature: (slot, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slot", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/pve_common.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__makeSettingsSlot

- Kind: method
- Signature: (self, slotSpec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotSpec"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/pve_common.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/pve_common.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/pve_common.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/visual_script_client/pve_common.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.pve_battle_hud_blocks.PropertySlotSpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "defaultValue", 
    "editorData", 
    "required", 
    "slotName", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetAllyListSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetChatSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetEnemyListSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetMinimapSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetPrebattleCountdownSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetPrimaryObjectiveSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ICONS", 
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetProgressCounterSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetRespawnHUDSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SetSecondaryObjectiveSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ICONS", 
    "_SETTINGS_CONFIG", 
    "_SETTINGS_MODEL", 
    "_SETTING_TYPE", 
    "_WIDGET_TYPE"
  ], 
  "bases": [
    "visual_script_client.pve_common.ClientBattleHUDWidgetSettings"
  ]
}

### visual_script_client.pve_battle_hud_blocks.SettingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "GENERAL", 
    "ITEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script_client.pve_battle_hud_blocks.WidgetType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALLY_LIST", 
    "BATTLE_COMMUNICATION", 
    "CHAT", 
    "COUNTDOWN", 
    "ENEMY_LIST", 
    "MINIMAP", 
    "PRIMARY_OBJECTIVE", 
    "PROGRESS_COUNTER", 
    "RESPAWN_HUD", 
    "SECONDARY_OBJECTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### visual_script_client.pve_battle_hud_blocks._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### visual_script_client.pve_battle_hud_blocks.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/slot_types.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script_client.pve_battle_hud_blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/dependency.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### visual_script_client.pve_battle_hud_blocks.getPveHudLogger

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pve_battle_hud.py", 
    "first_line": 11, 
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

- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__getSettingValue (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._ClientBattleHUDWidgetSettings__makeSettingsSlot (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings._execute (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings.blockAspects (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings — DECLARES_METHOD → visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings.validate (Runtime class dictionary)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.ClientBattleHUDWidgetSettings — INHERITS → visual_script.pve_battle_hud_blocks.PVEBattleHUDMeta (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.PropertySlotSpec — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetAllyListSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetBattleCommunicationsSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetChatSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetEnemyListSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetMinimapSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetPrebattleCountdownSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetPrimaryObjectiveSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetProgressCounterSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetRespawnHUDSetting — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SetSecondaryObjectiveSettings — INHERITS → visual_script_client.pve_common.ClientBattleHUDWidgetSettings (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.SettingType — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks.WidgetType — INHERITS → enum.IntEnum (Runtime class __bases__)
- visual_script_client.pve_battle_hud_blocks — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- visual_script_client.pve_battle_hud_blocks — IMPORTS → gui.battle_control.controllers.vse_hud_settings_ctrl.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:12Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 23 relationships.
