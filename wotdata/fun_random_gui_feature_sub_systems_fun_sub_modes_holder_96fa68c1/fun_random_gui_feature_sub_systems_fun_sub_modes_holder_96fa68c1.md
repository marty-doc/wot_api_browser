# fun_random.gui.feature.sub_systems.fun_sub_modes_holder runtime API

- Module: fun_random.gui.feature.sub_systems.fun_sub_modes_holder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:27Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FUN_EVENT_ID_KEY", 
    "FunEventScope", 
    "FunEventType", 
    "FunSelectionEvent", 
    "FunSubModeBroadcast", 
    "FunSubModesEvent", 
    "FunSubModesHolder", 
    "IFunRandomController", 
    "UNKNOWN_EVENT_ID", 
    "absolute_import", 
    "createByAvatar", 
    "createFunSubMode", 
    "operator", 
    "skipNoSubModesAction", 
    "typing", 
    "viewvalues"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FUN_EVENT_ID_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "DESIRABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSelectionEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModeBroadcast

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "START_NOTIFICATION", 
    "STOP_NOTIFICATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_FunSubModesHolder__createSubModes", 
    "_FunSubModesHolder__destroySubModes", 
    "_FunSubModesHolder__invalidateSubModes", 
    "_FunSubModesHolder__invokeSubModesEvent", 
    "_FunSubModesHolder__invokeSubModesMethod", 
    "_FunSubModesHolder__onSubModeEvent", 
    "_FunSubModesHolder__setDesiredSubMode", 
    "clear", 
    "fini", 
    "getBattleSubMode", 
    "getBattleSubModeID", 
    "getDesiredSubMode", 
    "getDesiredSubModeID", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesIDs", 
    "setDesiredSubModeID", 
    "startNotification", 
    "stopNotification", 
    "updateSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubModesHolder"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__createSubModes

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__destroySubModes

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invalidateSubModes

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invokeSubModesEvent

- Kind: method
- Signature: (controller, subModesToAction, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "controller", 
      "subModesToAction"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invokeSubModesMethod

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__onSubModeEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "subModeID", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__setDesiredSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "isFlush"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getBattleSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getDesiredSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getDesiredSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubMode

- Kind: method
- Signature: (self, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubModesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.updateSettings

- Kind: method
- Signature: (self, prevSettings, newSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevSettings", 
      "newSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_systems/fun_sub_modes_holder.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "desiredSubModeID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "trustedSource"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.UNKNOWN_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.createByAvatar

- Kind: function
- Signature: (avatar=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "avatar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/arena_visitor.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.createFunSubMode

- Kind: function
- Signature: (subModeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModeSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/sub_modes/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.skipNoSubModesAction

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.sub_systems.fun_sub_modes_holder.viewvalues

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

- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventScope — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunEventType — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSelectionEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModeBroadcast — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__createSubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__destroySubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invalidateSubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invokeSubModesEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__invokeSubModesMethod (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__onSubModeEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder._FunSubModesHolder__setDesiredSubMode (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getBattleSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubMode (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubModes (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.getSubModesIDs (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.startNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.stopNotification (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder.updateSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.FunSubModesHolder — INHERITS → skeletons.gui.game_control.IFunSubModesHolder (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder — IMPORTS → operator (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_sub_modes_holder — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:27Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 42 relationships.
