# gui.impl.lobby.tank_setup.intro_ammunition_setup_view runtime API

- Module: gui.impl.lobby.tank_setup.intro_ammunition_setup_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:44Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IGuiLoader", 
    "InfoView", 
    "R", 
    "TankSetupConstants", 
    "UI_STORAGE_KEYS", 
    "_IntroAmmunitionSetupView", 
    "_logger", 
    "createContentData", 
    "dependency", 
    "getInfoWindowProc", 
    "getIntroAmmunitionSetupWindowProc", 
    "logging", 
    "playEnterTankSetupView", 
    "playExitTankSetupView", 
    "showIntro", 
    "typing", 
    "wg_async"
  ]
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_InfoView__onClose", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._InfoView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/info_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/info_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/info_view.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView"
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.UI_STORAGE_KEYS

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

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_IntroAmmunitionSetupView__hasTankSetupView", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_guiLoader", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.common.info_view.InfoView"
  ]
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/intro_ammunition_setup_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/intro_ammunition_setup_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view._logger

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

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.createContentData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clazz", 
      "modelClazz"
    ], 
    "code_flags": 79, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/info_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.getInfoWindowProc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "layoutID", 
      "contentData", 
      "uiStorageKey", 
      "wndFlags"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:gui.impl.lobby.common.info_view.ContentData>", 
      "", 
      "1025"
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/info_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.getIntroAmmunitionSetupWindowProc

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/intro_ammunition_setup_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.playEnterTankSetupView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.playExitTankSetupView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.intro_ammunition_setup_view.showIntro

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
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

- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView — DECLARES_METHOD → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._InfoView__onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView — DECLARES_METHOD → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView — DECLARES_METHOD → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.InfoView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view.UI_STORAGE_KEYS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view._IntroAmmunitionSetupView — INHERITS → gui.impl.lobby.common.info_view.InfoView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view — IMPORTS → typing (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.intro_ammunition_setup_view — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:44Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 28 relationships.
