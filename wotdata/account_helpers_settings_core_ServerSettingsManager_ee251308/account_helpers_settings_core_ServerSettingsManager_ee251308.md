# account_helpers.settings_core.ServerSettingsManager runtime API

- Module: account_helpers.settings_core.ServerSettingsManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:25Z
- Symbols: 124
- Resources: 0

## Runtime symbols

### account_helpers.settings_core.ServerSettingsManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE_KEYS", 
    "BATTLE_MATTERS_KEYS", 
    "CONST_CONTAINER", 
    "CONTOUR", 
    "GAME_EXTENDED_2", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "HINT_STORAGE_KEY_MAPPING", 
    "ISettingsCache", 
    "LIMITED_UI_KEY", 
    "LIMITED_UI_SPAM_OFF", 
    "LIMITED_UI_STORAGES", 
    "LIMITED_UI_STORAGES_ALL", 
    "LIMITED_UI_STORAGES_BY_TYPE", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LuiRuleTypes", 
    "NewYearStorageKeys", 
    "OnceOnlyHints", 
    "PM_TUTOR_FIELDS", 
    "PersonalMission3", 
    "PersonalMission4", 
    "ReferralProgram", 
    "SETTINGS_SECTIONS", 
    "SPGAim", 
    "ServerSettingsManager", 
    "UI_STORAGE_KEYS", 
    "VERSION", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "chain", 
    "dependency", 
    "longToInt32", 
    "migrateToVersion", 
    "namedtuple", 
    "settings_constants", 
    "updateBattlePassSettings", 
    "viewitems", 
    "weakref"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.ADVANCED_ACHIEVEMENTS_STORAGE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EARNING_TIMESTAMP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.BATTLE_MATTERS_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "QUESTS_SHOWN", 
    "QUEST_PROGRESS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER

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

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER", 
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

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER", 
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

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER", 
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

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER", 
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

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER", 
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

### account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER", 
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

### account_helpers.settings_core.ServerSettingsManager.CONTOUR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONTOUR_IMPENETRABLE_ZONE", 
    "CONTOUR_PENETRABLE_ZONE", 
    "ENHANCED_CONTOUR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.GAME_EXTENDED_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.settings_core.ServerSettingsManager.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.settings_core.ServerSettingsManager.GuiSettingsBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache", 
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
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ISettingsCache"
}

### account_helpers.settings_core.ServerSettingsManager.LIMITED_UI_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.settings_core.ServerSettingsManager.LIMITED_UI_SPAM_OFF

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AP_ZONE_HINT", 
    "BLUEPRINTS_BUTTON", 
    "C11N_PROGRESSION_HINT", 
    "DOG_TAG_HINT", 
    "LOBBY_HEADER_COUNTERS_MISSIONS", 
    "LOBBY_HEADER_COUNTERS_PM_OPERATIONS", 
    "LOBBY_HEADER_COUNTERS_PROFILE", 
    "LOBBY_HEADER_COUNTERS_STORE", 
    "MISSIONS_MARATHON_VIEW", 
    "MODERNIZE_SETUP_HINT", 
    "MODE_SELECTOR_WIDGET_BTN_HINT", 
    "OFFER_BANNER_WINDOW", 
    "ORDER", 
    "PROFILE_HOF", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PR_HANGAR_HINT", 
    "REFERRAL_BTN_COUNTER", 
    "SESSION_STATS", 
    "TECH_TREE_EVENTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.ServerSettingsManager.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.ServerSettingsManager.LuiRuleTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMMON", 
    "NOVICE", 
    "PERMANENT", 
    "VERSIONED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.NewYearStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BOOL_FLAGS", 
    "NY_INTRO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.PM_TUTOR_FIELDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FIRST_ENTRY_AWARDS_SHOWN", 
    "INITIAL_FAL_COUNT", 
    "MULTIPLE_FAL_SHOWN", 
    "ONE_FAL_SHOWN", 
    "PM2_MULTIPLE_FAL_SHOWN", 
    "PM2_ONE_FAL_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.PersonalMission3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CHECKED_PM3_POINTS", 
    "INTRO", 
    "INTRO_OP_10", 
    "INTRO_OP_8", 
    "INTRO_OP_9", 
    "LAST_FULL_COMPLETED_OP", 
    "PART_NO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.PersonalMission4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHECKED_PM4_POINTS", 
    "INTRO_OP_11", 
    "OPERATION_SHOWN", 
    "PART_NO", 
    "PM_BANNER_ANIMATION_KEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.ReferralProgram

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VIEWED_REFERRAL_PROGRAM_SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.SETTINGS_SECTIONS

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

### account_helpers.settings_core.ServerSettingsManager.SPGAim

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 99, 
  "attribute_names": [
    "AIM_MAPPING", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_PASS", 
    "CONTACTS", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "GAME", 
    "GRAPHICS", 
    "Offset", 
    "QUESTS_PROGRESS", 
    "SCORE_PANEL", 
    "SECTIONS", 
    "SENIORITY_AWARDS", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "Section", 
    "_MAX_AUTO_RELOAD_HIGHLIGHTS_COUNT", 
    "_MAX_AUTO_SHOOT_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_ACCURACY_HIGHLIGHTS_COUNT", 
    "_MAX_DUAL_GUN_HIGHLIGHTS_COUNT", 
    "_MAX_ROCKET_ACCELERATION_HIGHLIGHTS_COUNT", 
    "_MAX_TURBOSHAFT_HIGHLIGHTS_COUNT", 
    "_MAX_TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "_ServerSettingsManager__checkUIHighlights", 
    "_buildAimSettings", 
    "_buildMarkersSettings", 
    "_buildSectionSettings", 
    "_extractValue", 
    "_hasKeyInSection", 
    "_mapValues", 
    "_setSettingsSections", 
    "_updateToVersion", 
    "applySettings", 
    "checkAutoReloadHighlights", 
    "checkAutoShootHighlights", 
    "checkDualAccuracyHighlights", 
    "checkDualGunHighlights", 
    "checkRocketAccelerationHighlights", 
    "checkTurboshaftHighlights", 
    "checkTwinGunHighlights", 
    "getAdvancedAchievementsEarningTimestamp", 
    "getAimSetting", 
    "getBPStorage", 
    "getBattleMattersQuestProgress", 
    "getBattleMattersQuestWasShowed", 
    "getDisableAnimTooltipFlag", 
    "getLastFullCompletedPM3OperationID", 
    "getLimitedUIProgress", 
    "getMarkersSetting", 
    "getNewYearStorage", 
    "getOnceOnlyHintsSetting", 
    "getOnceOnlyHintsSettings", 
    "getPM3InstalledVehDetails", 
    "getPM4InstalledVehDetails", 
    "getPersonalMission3Data", 
    "getPersonalMission4Data", 
    "getSection", 
    "getSectionSettings", 
    "getSections", 
    "getSessionStatsSettings", 
    "getSetting", 
    "getUIStorage", 
    "getUIStorage2", 
    "getVersion", 
    "getViewedReferralProgramSeason", 
    "isLimitedUICompleted", 
    "saveInBPStorage", 
    "saveInNewYearStorage", 
    "saveInUIStorage", 
    "saveInUIStorage2", 
    "setAdvancedAchievementsEarningTimestamp", 
    "setAimSettings", 
    "setBattleMattersQuestProgress", 
    "setBattleMattersQuestWasShowed", 
    "setDisableAnimTooltipFlag", 
    "setHintTutorialState", 
    "setLimitedUICompleted", 
    "setLimitedUIGroupProgress", 
    "setMarkersSettings", 
    "setOnceOnlyHintsSettings", 
    "setPM3VehDetailInstalled", 
    "setPM4OperationFirstEntrance", 
    "setPM4VehDetailInstalled", 
    "setPersonalMission3Data", 
    "setPersonalMission4Data", 
    "setQuestProgressSettings", 
    "setSectionSettings", 
    "setSections", 
    "setSessionStatsSettings", 
    "setSettings", 
    "setViewedReferralProgramSeason", 
    "settingsCache", 
    "updateBPStorageData", 
    "updateIsHintTutorial", 
    "updateUIStorageCounter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._ServerSettingsManager__checkUIHighlights

- Kind: method
- Signature: (self, key, maxVal, increase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "maxVal", 
      "increase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 2574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildAimSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildMarkersSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildSectionSettings

- Kind: method
- Signature: (self, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 2051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._extractValue

- Kind: method
- Signature: (self, key, storedValue, default, masks, offsets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "key", 
      "storedValue", 
      "default", 
      "masks", 
      "offsets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 2062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._hasKeyInSection

- Kind: method
- Signature: (self, section, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 2099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._mapValues

- Kind: method
- Signature: (self, settings, storingValue, masks, offsets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "settings", 
      "storingValue", 
      "masks", 
      "offsets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 2073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._setSettingsSections

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._updateToVersion

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.applySettings

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkAutoReloadHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "increase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkAutoShootHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "increase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkDualAccuracyHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "increase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkDualGunHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "increase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkRocketAccelerationHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "increase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkTurboshaftHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "increase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkTwinGunHighlights

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "increase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getAimSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "section", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBPStorage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBattleMattersQuestProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBattleMattersQuestWasShowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getDisableAnimTooltipFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getLastFullCompletedPM3OperationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getLimitedUIProgress

- Kind: method
- Signature: (self, storageIdx, offset, ruleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "storageIdx", 
      "offset", 
      "ruleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getMarkersSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "section", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getNewYearStorage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getOnceOnlyHintsSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getOnceOnlyHintsSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPM3InstalledVehDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPM4InstalledVehDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPersonalMission3Data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPersonalMission4Data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "section", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sections", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSessionStatsSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getUIStorage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getUIStorage2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getVersion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getViewedReferralProgramSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.isLimitedUICompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInBPStorage

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInNewYearStorage

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInUIStorage

- Kind: method
- Signature: (self, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInUIStorage2

- Kind: method
- Signature: (self, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fields"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setAimSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setBattleMattersQuestProgress

- Kind: method
- Signature: (self, lastSeenProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lastSeenProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setBattleMattersQuestWasShowed

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setDisableAnimTooltipFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setHintTutorialState

- Kind: method
- Signature: (self, hint, hintSeen, tutorialSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "hint", 
      "hintSeen", 
      "tutorialSeen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setLimitedUICompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setLimitedUIGroupProgress

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setMarkersSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setOnceOnlyHintsSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM3VehDetailInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDetailNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM4OperationFirstEntrance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM4VehDetailInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDetailNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPersonalMission3Data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPersonalMission4Data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setQuestProgressSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSectionSettings

- Kind: method
- Signature: (self, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 2026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSections

- Kind: method
- Signature: (self, sections, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sections", 
      "settings"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSessionStatsSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setViewedReferralProgramSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateBPStorageData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "defaults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateIsHintTutorial

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateUIStorageCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/account_helpers/settings_core/ServerSettingsManager.py", 
    "first_line": 1682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.UI_STORAGE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.settings_core.ServerSettingsManager.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.settings_core.ServerSettingsManager.longToInt32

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
    "filename": "scripts/client/account_helpers/settings_core/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.settings_core.ServerSettingsManager.migrateToVersion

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
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.ServerSettingsManager.namedtuple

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

### account_helpers.settings_core.ServerSettingsManager.updateBattlePassSettings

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### account_helpers.settings_core.ServerSettingsManager.viewitems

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

- account_helpers.settings_core.ServerSettingsManager.ADVANCED_ACHIEVEMENTS_STORAGE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.BATTLE_MATTERS_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.ALL (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.getIterator (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.hasKey (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER.hasValue (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.CONTOUR — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.GuiSettingsBehavior — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.clear (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.delSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.fini (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.getVersion (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.init (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.isSynced (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.setVersion (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.update (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_PROPERTY → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.settings (Runtime property descriptor)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — DECLARES_PROPERTY → account_helpers.settings_core.ServerSettingsManager.ISettingsCache.waitForSync (Runtime property descriptor)
- account_helpers.settings_core.ServerSettingsManager.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.LIMITED_UI_SPAM_OFF — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.LuiRuleTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.NewYearStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.PM_TUTOR_FIELDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.PersonalMission3 — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.PersonalMission4 — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.ReferralProgram — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.SETTINGS_SECTIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.SPGAim — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._ServerSettingsManager__checkUIHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildAimSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildMarkersSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._buildSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._extractValue (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._hasKeyInSection (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._mapValues (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._setSettingsSections (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager._updateToVersion (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.applySettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkAutoReloadHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkAutoShootHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkDualAccuracyHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkDualGunHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkRocketAccelerationHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkTurboshaftHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.checkTwinGunHighlights (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getAimSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBPStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBattleMattersQuestProgress (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getBattleMattersQuestWasShowed (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getDisableAnimTooltipFlag (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getLastFullCompletedPM3OperationID (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getLimitedUIProgress (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getMarkersSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getNewYearStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getOnceOnlyHintsSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getOnceOnlyHintsSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPM3InstalledVehDetails (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPM4InstalledVehDetails (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPersonalMission3Data (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getPersonalMission4Data (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSection (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSections (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSessionStatsSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getSetting (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getUIStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getUIStorage2 (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getVersion (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.getViewedReferralProgramSeason (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.isLimitedUICompleted (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInBPStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInNewYearStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInUIStorage (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.saveInUIStorage2 (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setAdvancedAchievementsEarningTimestamp (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setAimSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setBattleMattersQuestProgress (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setBattleMattersQuestWasShowed (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setDisableAnimTooltipFlag (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setHintTutorialState (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setLimitedUICompleted (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setLimitedUIGroupProgress (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setMarkersSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setOnceOnlyHintsSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM3VehDetailInstalled (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM4OperationFirstEntrance (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPM4VehDetailInstalled (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPersonalMission3Data (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setPersonalMission4Data (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setQuestProgressSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSectionSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSections (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSessionStatsSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setSettings (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.setViewedReferralProgramSeason (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateBPStorageData (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateIsHintTutorial (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — DECLARES_METHOD → account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager.updateUIStorageCounter (Runtime class dictionary)
- account_helpers.settings_core.ServerSettingsManager.ServerSettingsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.UI_STORAGE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.settings_core.ServerSettingsManager — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- account_helpers.settings_core.ServerSettingsManager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.settings_core.ServerSettingsManager — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:25Z | runtime_introspection | Read-only REPL inventory: 124 symbols and 113 relationships.
