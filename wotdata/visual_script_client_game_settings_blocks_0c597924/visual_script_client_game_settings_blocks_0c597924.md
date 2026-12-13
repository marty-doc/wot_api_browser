# visual_script_client.game_settings_blocks runtime API

- Module: visual_script_client.game_settings_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:01Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### visual_script_client.game_settings_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ASPECT", 
    "Block", 
    "Dictionary", 
    "EDITOR_TYPE", 
    "GameSettingsMeta", 
    "GetGameSetting", 
    "IS_VS_EDITOR", 
    "ISettingsCore", 
    "InitParam", 
    "Meta", 
    "OnGameSettingsChanged", 
    "OnWindowAccessibilityChanged", 
    "SLOT_TYPE", 
    "TunableEventBlock", 
    "Windowing", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "dependency", 
    "errorVScript", 
    "viewitems"
  ]
}

### visual_script_client.game_settings_blocks.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.game_settings_blocks.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.game_settings_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Block"
}

### visual_script_client.game_settings_blocks.Dictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_fromString", 
    "vs_toString"
  ], 
  "bases": [
    "visual_script.type.VScriptType", 
    "__builtin__.dict"
  ]
}

### visual_script_client.game_settings_blocks.Dictionary.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Dictionary"
}

### visual_script_client.game_settings_blocks.Dictionary.vs_connectionColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Dictionary"
}

### visual_script_client.game_settings_blocks.Dictionary.vs_fromString

- Kind: method
- Signature: (cls, str_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Dictionary"
}

### visual_script_client.game_settings_blocks.Dictionary.vs_toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Dictionary"
}

### visual_script_client.game_settings_blocks.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.game_settings_blocks.GameSettingsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.game_settings_blocks.GameSettingsMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.GameSettingsMeta"
}

### visual_script_client.game_settings_blocks.GameSettingsMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.GameSettingsMeta"
}

### visual_script_client.game_settings_blocks.GameSettingsMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.GameSettingsMeta"
}

### visual_script_client.game_settings_blocks.GameSettingsMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.GameSettingsMeta"
}

### visual_script_client.game_settings_blocks.GetGameSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getValue", 
    "_settingTypes", 
    "initParams"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.game_settings_blocks.GameSettingsMeta"
  ]
}

### visual_script_client.game_settings_blocks.GetGameSetting._getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.GetGameSetting"
}

### visual_script_client.game_settings_blocks.GetGameSetting.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.GetGameSetting"
}

### visual_script_client.game_settings_blocks.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script_client.game_settings_blocks.ISettingsCore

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

### visual_script_client.game_settings_blocks.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.ISettingsCore"
}

### visual_script_client.game_settings_blocks.InitParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.game_settings_blocks.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.game_settings_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

### visual_script_client.game_settings_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

### visual_script_client.game_settings_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

### visual_script_client.game_settings_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

### visual_script_client.game_settings_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

### visual_script_client.game_settings_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

### visual_script_client.game_settings_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

### visual_script_client.game_settings_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.Meta"
}

### visual_script_client.game_settings_blocks.OnGameSettingsChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "_onSettingsChanged", 
    "onFinishScript", 
    "onStartScript", 
    "settingsCore"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.game_settings_blocks.GameSettingsMeta"
  ]
}

### visual_script_client.game_settings_blocks.OnGameSettingsChanged._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.OnGameSettingsChanged"
}

### visual_script_client.game_settings_blocks.OnGameSettingsChanged._onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.OnGameSettingsChanged"
}

### visual_script_client.game_settings_blocks.OnGameSettingsChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.OnGameSettingsChanged"
}

### visual_script_client.game_settings_blocks.OnGameSettingsChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.OnGameSettingsChanged"
}

### visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onWindowAccessibilityChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.game_settings_blocks.GameSettingsMeta"
  ]
}

### visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged._onWindowAccessibilityChanged

- Kind: method
- Signature: (self, isWindowAccessible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged"
}

### visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged"
}

### visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged"
}

### visual_script_client.game_settings_blocks.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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

### visual_script_client.game_settings_blocks.TunableEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script_client.game_settings_blocks.TunableEventBlock._isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.TunableEventBlock"
}

### visual_script_client.game_settings_blocks.TunableEventBlock._push

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.TunableEventBlock"
}

### visual_script_client.game_settings_blocks.TunableEventBlock.eventProcessor

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.TunableEventBlock"
}

### visual_script_client.game_settings_blocks.TunableEventBlock.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.game_settings_blocks.TunableEventBlock"
}

### visual_script_client.game_settings_blocks.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.game_settings_blocks.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.game_settings_blocks.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.game_settings_blocks.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- visual_script_client.game_settings_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — DECLARES_METHOD → visual_script_client.game_settings_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Dictionary — DECLARES_METHOD → visual_script_client.game_settings_blocks.Dictionary.vs_aspects (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Dictionary — DECLARES_METHOD → visual_script_client.game_settings_blocks.Dictionary.vs_connectionColor (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Dictionary — DECLARES_METHOD → visual_script_client.game_settings_blocks.Dictionary.vs_fromString (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Dictionary — DECLARES_METHOD → visual_script_client.game_settings_blocks.Dictionary.vs_toString (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Dictionary — INHERITS → __builtin__.dict (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Dictionary — INHERITS → visual_script.type.VScriptType (Runtime class __bases__)
- visual_script_client.game_settings_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.GameSettingsMeta — DECLARES_METHOD → visual_script_client.game_settings_blocks.GameSettingsMeta.blockAspects (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GameSettingsMeta — DECLARES_METHOD → visual_script_client.game_settings_blocks.GameSettingsMeta.blockCategory (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GameSettingsMeta — DECLARES_METHOD → visual_script_client.game_settings_blocks.GameSettingsMeta.blockColor (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GameSettingsMeta — DECLARES_METHOD → visual_script_client.game_settings_blocks.GameSettingsMeta.blockIcon (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GameSettingsMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.GetGameSetting — DECLARES_METHOD → visual_script_client.game_settings_blocks.GetGameSetting._getValue (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GetGameSetting — DECLARES_METHOD → visual_script_client.game_settings_blocks.GetGameSetting.initParams (Runtime class dictionary)
- visual_script_client.game_settings_blocks.GetGameSetting — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.game_settings_blocks.GetGameSetting — INHERITS → visual_script_client.game_settings_blocks.GameSettingsMeta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.applySetting (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.applySettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.applyStorages (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.clear (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.clearStorages (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.confirmChanges (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.fini (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.getApplyMethod (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.getSetting (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.init (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.isSettingChanged (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.packSettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.previewSetting (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.revertSettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_METHOD → visual_script_client.game_settings_blocks.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_PROPERTY → visual_script_client.game_settings_blocks.ISettingsCore.interfaceScale (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_PROPERTY → visual_script_client.game_settings_blocks.ISettingsCore.isReady (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_PROPERTY → visual_script_client.game_settings_blocks.ISettingsCore.options (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_PROPERTY → visual_script_client.game_settings_blocks.ISettingsCore.serverSettings (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore — DECLARES_PROPERTY → visual_script_client.game_settings_blocks.ISettingsCore.storages (Runtime property descriptor)
- visual_script_client.game_settings_blocks.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.Meta — DECLARES_METHOD → visual_script_client.game_settings_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta — DECLARES_METHOD → visual_script_client.game_settings_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta — DECLARES_METHOD → visual_script_client.game_settings_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta — DECLARES_METHOD → visual_script_client.game_settings_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta — DECLARES_METHOD → visual_script_client.game_settings_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta — DECLARES_METHOD → visual_script_client.game_settings_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta — DECLARES_METHOD → visual_script_client.game_settings_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta — DECLARES_METHOD → visual_script_client.game_settings_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.game_settings_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged — DECLARES_METHOD → visual_script_client.game_settings_blocks.OnGameSettingsChanged._callOutput (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged — DECLARES_METHOD → visual_script_client.game_settings_blocks.OnGameSettingsChanged._onSettingsChanged (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged — DECLARES_METHOD → visual_script_client.game_settings_blocks.OnGameSettingsChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged — DECLARES_METHOD → visual_script_client.game_settings_blocks.OnGameSettingsChanged.onStartScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnGameSettingsChanged — INHERITS → visual_script_client.game_settings_blocks.GameSettingsMeta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged — DECLARES_METHOD → visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged._onWindowAccessibilityChanged (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged — DECLARES_METHOD → visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged — DECLARES_METHOD → visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged.onStartScript (Runtime class dictionary)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.game_settings_blocks.OnWindowAccessibilityChanged — INHERITS → visual_script_client.game_settings_blocks.GameSettingsMeta (Runtime class __bases__)
- visual_script_client.game_settings_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.game_settings_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.game_settings_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.game_settings_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.game_settings_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.game_settings_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.game_settings_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.game_settings_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.game_settings_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.game_settings_blocks.TunableEventBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.game_settings_blocks — IMPORTS → Windowing (Runtime module namespace reference)
- visual_script_client.game_settings_blocks — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:01Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 85 relationships.
