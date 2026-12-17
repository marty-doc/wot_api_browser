# comp7_light.gui.impl.lobby.comp7_light_event_banner runtime API

- Module: comp7_light.gui.impl.lobby.comp7_light_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:07Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.comp7_light_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMP7_LIGHT_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "COMP7_LIGHT_ENTRY_POINT_ALIAS", 
    "Comp7CoreEventBanner", 
    "Comp7LightEntryPointTooltip", 
    "Comp7LightEventBanner", 
    "Comp7LightSeasonState", 
    "IComp7LightController", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "selectComp7Light", 
    "weakref"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.COMP7_LIGHT_BANNER_FIRST_APPEARANCE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.COMP7_LIGHT_ENTRY_POINT_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_Comp7CoreEventBanner__eventsService", 
    "_Comp7CoreEventBanner__onUpdate", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "_vehicleLevel", 
    "bannerState", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "isEntryPointAvailable", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._selectMode

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._selectorBattleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._vehicleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.isEntryPointAvailable

- Kind: method
- Signature: (modeCtrl=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modeCtrl"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/event_banner.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Comp7LightEntryPointTooltip__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController", 
    "_seasonNameClazz", 
    "_seasonStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip.Comp7CoreEntryPointTooltip"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "NAME", 
    "_Comp7LightEventBanner__comp7LightController", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isEntryPointAvailable"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._accountSettingsTimestampFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._selectMode

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_event_banner.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._selectorBattleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_event_banner.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.isEntryPointAvailable

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightSeasonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_event_banner.selectComp7Light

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._selectMode (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onAppear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onDisappear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._selectorBattleType (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._vehicleLevel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.bannerState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.eventEndDate (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.eventStartDate (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.isMode (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.playAppearAnim (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.timerValue (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip — INHERITS → comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip.Comp7CoreEntryPointTooltip (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._selectMode (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._selectorBattleType (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.borderColor (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.inProgressDescription (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.introDescription (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner — INHERITS → comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightSeasonState — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_event_banner — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:07Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 63 relationships.
