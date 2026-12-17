# open_bundle.skeletons runtime API

- Module: open_bundle.skeletons
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:06Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### open_bundle.skeletons

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IOpenBundleController", 
    "OpenBundleController", 
    "absolute_import", 
    "open_bundle_controller", 
    "registerGameControllers", 
    "registerOpenBundleController"
  ]
}

### open_bundle.skeletons.IOpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### open_bundle.skeletons.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.IOpenBundleController"
}

### open_bundle.skeletons.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.IOpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/open_bundle_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_OpenBundleController__clear", 
    "_OpenBundleController__createConfig", 
    "_OpenBundleController__getTimeToStatusChange", 
    "_OpenBundleController__lobbyContext", 
    "_OpenBundleController__onClientUpdated", 
    "_OpenBundleController__onServerSettingsChanged", 
    "_OpenBundleController__startNotifiers", 
    "_OpenBundleController__stop", 
    "_getEvents", 
    "bundleIDs", 
    "config", 
    "fini", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "init", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "selectRandomBattle"
  ], 
  "bases": [
    "open_bundle.skeletons.open_bundle_controller.IOpenBundleController", 
    "helpers.events_handler.EventsHandler"
  ]
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__createConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__getTimeToStatusChange

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__startNotifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController._OpenBundleController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.skeletons.OpenBundleController"
}

### open_bundle.skeletons.OpenBundleController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bundleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bundleID", 
      "cellName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.onLobbyInited

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.OpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.skeletons.OpenBundleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/gui/game_control/open_bundle_controller.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.registerGameControllers

- Kind: function
- Signature: (controllersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "controllersList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.skeletons.registerOpenBundleController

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
    "filename": "open_bundle/scripts/client/open_bundle/skeletons/__init__.py", 
    "first_line": 8, 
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

- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_METHOD → open_bundle.skeletons.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.skeletons.IOpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.skeletons.IOpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.skeletons.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__clear (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__createConfig (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__getTimeToStatusChange (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__onClientUpdated (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__onServerSettingsChanged (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__startNotifiers (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._OpenBundleController__stop (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController._getEvents (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.fini (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.init (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.onAvatarBecomePlayer (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.onDisconnected (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.onLobbyInited (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_METHOD → open_bundle.skeletons.OpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.skeletons.OpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.OpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.skeletons.OpenBundleController — DECLARES_PROPERTY → open_bundle.skeletons.OpenBundleController.config (Runtime property descriptor)
- open_bundle.skeletons.OpenBundleController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.skeletons.OpenBundleController — INHERITS → open_bundle.skeletons.open_bundle_controller.IOpenBundleController (Runtime class __bases__)
- open_bundle.skeletons — IMPORTS → open_bundle.skeletons.open_bundle_controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:06Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
