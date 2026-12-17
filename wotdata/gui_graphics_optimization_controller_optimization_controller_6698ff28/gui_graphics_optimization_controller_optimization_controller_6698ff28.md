# gui.graphics_optimization_controller.optimization_controller runtime API

- Module: gui.graphics_optimization_controller.optimization_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:35Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.graphics_optimization_controller.optimization_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GUI", 
    "GraphicsOptimizationController", 
    "IGraphicsOptimizationController", 
    "ISettingsCore", 
    "Int32IDGenerator", 
    "OPTIMIZED_VIEWS_SETTINGS", 
    "PERMANENT_SETTING_ID", 
    "_logger", 
    "collectOptimizedViews", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getRectBounds", 
    "getSettingsNames", 
    "logging", 
    "registerOptimizedViews"
  ]
}

### gui.graphics_optimization_controller.optimization_controller.EVENT_BUS_SCOPE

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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController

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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController._GraphicsOptimizationController__handleGuiVisibility

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController._GraphicsOptimizationController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.getEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.registerOptimizationArea

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.unregisterOptimizationArea

- Kind: method
- Signature: (self, optimizationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.updateOptimizationArea

- Kind: method
- Signature: (self, optimizationID, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController", 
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

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getConfig", 
    "getEnable", 
    "isOptimizationAvailable", 
    "isOptimizationEnabled", 
    "onSettingsChanged", 
    "onUiVisibilityToggled", 
    "registerOptimizationArea", 
    "switchOptimizationEnabled", 
    "unregisterOptimizationArea", 
    "updateConfig", 
    "updateOptimizationArea"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.getEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.isOptimizationAvailable

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.isOptimizationEnabled

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.registerOptimizationArea

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.switchOptimizationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.unregisterOptimizationArea

- Kind: method
- Signature: (self, optimizationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optimizationId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.updateOptimizationArea

- Kind: method
- Signature: (self, optimizationId, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "optimizationId", 
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore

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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore"
}

### gui.graphics_optimization_controller.optimization_controller.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.ISettingsCore", 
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

### gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator"
}

### gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.PERMANENT_SETTING_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.graphics_optimization_controller.optimization_controller._logger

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

### gui.graphics_optimization_controller.optimization_controller.collectOptimizedViews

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.getRectBounds

- Kind: function
- Signature: (x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "x", 
      "y", 
      "width", 
      "height"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/utils.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.getSettingsNames

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/graphics_optimization_controller/utils.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.graphics_optimization_controller.optimization_controller.registerOptimizedViews

- Kind: function
- Signature: (optimizedViewsSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optimizedViewsSettings"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 944, 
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

- gui.graphics_optimization_controller.optimization_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController._GraphicsOptimizationController__handleGuiVisibility (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController._GraphicsOptimizationController__onSettingsChanged (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.fini (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.getConfig (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.getEnable (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.init (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.updateConfig (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.GraphicsOptimizationController — INHERITS → skeletons.gui.game_control.IGraphicsOptimizationController (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.getConfig (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.getEnable (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.isOptimizationAvailable (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.isOptimizationEnabled (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.registerOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.switchOptimizationEnabled (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.unregisterOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.updateConfig (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController.updateOptimizationArea (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.IGraphicsOptimizationController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.init (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_PROPERTY → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_PROPERTY → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_PROPERTY → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.options (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_PROPERTY → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — DECLARES_PROPERTY → gui.graphics_optimization_controller.optimization_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator — DECLARES_METHOD → gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator.next (Runtime class dictionary)
- gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator — DECLARES_PROPERTY → gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.graphics_optimization_controller.optimization_controller.Int32IDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.graphics_optimization_controller.optimization_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.graphics_optimization_controller.optimization_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.graphics_optimization_controller.optimization_controller — IMPORTS → GUI (Runtime module namespace reference)
- gui.graphics_optimization_controller.optimization_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.graphics_optimization_controller.optimization_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.graphics_optimization_controller.optimization_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:35Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 56 relationships.
