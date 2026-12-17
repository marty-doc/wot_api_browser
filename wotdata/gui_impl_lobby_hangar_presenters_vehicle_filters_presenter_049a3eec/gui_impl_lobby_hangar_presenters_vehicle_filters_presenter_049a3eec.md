# gui.impl.lobby.hangar.presenters.vehicle_filters_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_filters_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:21Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BattlePassFilterConsts", 
    "BigWorld", 
    "CarouselTypeSetting", 
    "FILTER_KEYS", 
    "FilterSection", 
    "GUI_NATIONS", 
    "ISettingsCore", 
    "RoleSection", 
    "SETTINGS_SECTIONS", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_LEVELS", 
    "VEHICLE_ROLES_LABELS_BY_CLASS", 
    "VEHICLE_TYPES_ORDER", 
    "VehicleFilterModel", 
    "VehicleFiltersDataProvider", 
    "ViewComponent", 
    "_CAROUSEL_ROW_COUNT_TYPE", 
    "_VEHICLE_LEVEL_FILTERS", 
    "absolute_import", 
    "dependency", 
    "json", 
    "level", 
    "settings_constants", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.BattlePassFilterConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FILTERS_KEYS", 
    "FILTER_KEY_COMMON", 
    "FILTER_KEY_SEASON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CAROUSEL_TYPES", 
    "OPTIONS", 
    "_getOptions", 
    "getDefaultValue", 
    "getRowCount"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageDumpSetting"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting._getOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.getRowCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FILTER_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FilterSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLEPASS", 
    "LEVELS", 
    "NATIONS", 
    "ROLES", 
    "SPECIALS", 
    "TEXTSEARCH", 
    "VEHICLETYPES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore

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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore", 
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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.RoleSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ATSPG", 
    "HEAVYTANK", 
    "LIGHTTANK", 
    "MEDIUMTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.SETTINGS_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VEHICLE_CLASS_NAME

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

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCarouselRowCount", 
    "getDefaultFilters", 
    "getFilters", 
    "getNationsOrder", 
    "getNationsOrderType", 
    "onCarouselTypeChange", 
    "onResetFilter", 
    "onSaveFilter", 
    "setCarouselRowCount", 
    "setDefaultFilters", 
    "setFilters", 
    "setNationsOrder"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getCarouselRowCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getDefaultFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getNationsOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getNationsOrderType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setCarouselRowCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setDefaultFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setFilters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setNationsOrder

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicle_filter_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleFiltersDataProvider__convertSection", 
    "_VehicleFiltersDataProvider__convertToModel", 
    "_VehicleFiltersDataProvider__onCarouselSettingsChange", 
    "_VehicleFiltersDataProvider__onCarouselTypeChanged", 
    "_VehicleFiltersDataProvider__onResetFilter", 
    "_VehicleFiltersDataProvider__onSaveFilter", 
    "_VehicleFiltersDataProvider__settingsCore", 
    "_VehicleFiltersDataProvider__updateCarousel", 
    "_VehicleFiltersDataProvider__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_generateMappings", 
    "_getBaseSpecialSection", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection

- Kind: method
- Signature: (self, sectionKey, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sectionKey", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._generateMappings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._getBaseSpecialSection

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.level

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.BattlePassFilterConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting._getOptions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.getDefaultValue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.getRowCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting — INHERITS → account_helpers.settings_core.options.StorageDumpSetting (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FILTER_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FilterSection — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.RoleSection — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.SETTINGS_SECTIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getCarouselRowCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getDefaultFilters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getFilters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getNationsOrder (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getNationsOrderType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setCarouselRowCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setDefaultFilters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setFilters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setNationsOrder (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._generateMappings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter — IMPORTS → json (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:21Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 84 relationships.
