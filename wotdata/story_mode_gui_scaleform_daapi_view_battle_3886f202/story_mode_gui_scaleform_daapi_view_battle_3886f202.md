# story_mode.gui.scaleform.daapi.view.battle runtime API

- Module: story_mode.gui.scaleform.daapi.view.battle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:17Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### story_mode.gui.scaleform.daapi.view.battle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BigWorld", 
    "ComponentSettings", 
    "ConditionalStoryModeViewSettings", 
    "EVENT_BUS_SCOPE", 
    "PackageBusinessHandler", 
    "SMConsumablesPanel", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_StoryModeBattlePackageBusinessHandler", 
    "absolute_import", 
    "app_settings", 
    "consumables_panel", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "markers_components", 
    "shared"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### story_mode.gui.scaleform.daapi.view.battle.ComponentSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.ConditionalStoryModeViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.ComponentSettings"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.EVENT_BUS_SCOPE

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

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "name", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getActiveItemGlowType", 
    "_isNormalDifficultyMission", 
    "_updateEquipmentGlow"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._getActiveItemGlowType

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._isNormalDifficultyMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._updateEquipmentGlow

- Kind: method
- Signature: (self, idx, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/consumables_panel.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_loadPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler._loadPage

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/__init__.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.getBusinessHandlers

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
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/__init__.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.getContextMenuHandlers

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
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.scaleform.daapi.view.battle.getViewSettings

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
    "filename": "story_mode/scripts/client/story_mode/gui/scaleform/daapi/view/battle/__init__.py", 
    "first_line": 28, 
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

- story_mode.gui.scaleform.daapi.view.battle.ComponentSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.ConditionalStoryModeViewSettings — INHERITS → gui.Scaleform.framework.ComponentSettings (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.fini (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.getScope (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.init (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadView (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler.setApp (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._getActiveItemGlowType (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._isNormalDifficultyMission (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel._updateEquipmentGlow (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle.SMConsumablesPanel — INHERITS → gui.Scaleform.daapi.view.battle.shared.consumables_panel.ConsumablesPanel (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler — DECLARES_METHOD → story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler._loadPage (Runtime class dictionary)
- story_mode.gui.scaleform.daapi.view.battle._StoryModeBattlePackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- story_mode.gui.scaleform.daapi.view.battle — IMPORTS → BigWorld (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle — IMPORTS → gui.Scaleform.daapi.view.battle.shared (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle — IMPORTS → story_mode.gui.scaleform.daapi.view.battle.consumables_panel (Runtime module namespace reference)
- story_mode.gui.scaleform.daapi.view.battle — IMPORTS → story_mode.gui.scaleform.daapi.view.battle.markers_components (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:17Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 33 relationships.
