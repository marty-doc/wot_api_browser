# open_bundle.helpers.resources runtime API

- Module: open_bundle.helpers.resources
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:54Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### open_bundle.helpers.resources

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IOpenBundleController", 
    "OPEN_BUNDLE_ENTRY_POINT_NAME", 
    "R", 
    "_DEFAULT_BUNDLE_TYPE", 
    "_IMAGES_PATH_PREFIX", 
    "_TEXT_PATH_PREFIX", 
    "_getResourceFromPath", 
    "absolute_import", 
    "dependency", 
    "getBannerImagesPath", 
    "getDefaultTextResource", 
    "getTextResource", 
    "typing"
  ]
}

### open_bundle.helpers.resources.IOpenBundleController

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

### open_bundle.helpers.resources.IOpenBundleController.bundleIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

### open_bundle.helpers.resources.IOpenBundleController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController"
}

### open_bundle.helpers.resources.IOpenBundleController.getBonusPriority

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.getBundle

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.getBundleTimeLeft

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.getCellBonusInfo

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.getReceivedCells

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.isAllBundleCellsReceived

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.isBonusVisible

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.isBundleActive

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.isEnabled

- Kind: method
- Signature: (self, bundleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.isRandomPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.isRareCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.isUnicNotificationCell

- Kind: method
- Signature: (self, bundleID, cellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.IOpenBundleController.selectRandomBattle

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.resources.IOpenBundleController", 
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

### open_bundle.helpers.resources.OPEN_BUNDLE_ENTRY_POINT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.resources._DEFAULT_BUNDLE_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.resources._IMAGES_PATH_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.resources._TEXT_PATH_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.resources._getResourceFromPath

- Kind: function
- Signature: (resource, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resource", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/resources.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.resources.getBannerImagesPath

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

### open_bundle.helpers.resources.getDefaultTextResource

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/resources.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.resources.getTextResource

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_METHOD → open_bundle.helpers.resources.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_PROPERTY → open_bundle.helpers.resources.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.helpers.resources.IOpenBundleController — DECLARES_PROPERTY → open_bundle.helpers.resources.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.helpers.resources.IOpenBundleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.helpers.resources — IMPORTS → helpers.dependency (Runtime module namespace reference)
- open_bundle.helpers.resources — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:54Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 18 relationships.
