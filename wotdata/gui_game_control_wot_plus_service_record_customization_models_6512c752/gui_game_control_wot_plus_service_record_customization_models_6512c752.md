# gui.game_control.wot_plus.service_record_customization.models runtime API

- Module: gui.game_control.wot_plus.service_record_customization.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:02Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus.service_record_customization.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BackgroundModel", 
    "BackgroundModelLocal", 
    "ConfigModel", 
    "Model", 
    "ResMgr", 
    "RibbonModel", 
    "RibbonUrls", 
    "RibbonUrlsLocal", 
    "_logger", 
    "absolute_import", 
    "backgroundLocalSchema", 
    "backgroundSchema", 
    "configSchema", 
    "createConfigModel", 
    "createLocalConfigModel", 
    "fields", 
    "generateKey", 
    "getClientLanguage", 
    "getGfImagePath", 
    "localConfigSchema", 
    "logging", 
    "ribbonLocalSchema", 
    "ribbonSchema", 
    "ribbonUrlsLocalSchema", 
    "ribbonUrlsSchema", 
    "schemas", 
    "typing", 
    "validate"
  ]
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_fileCache", 
    "_langCode", 
    "_loadLocalizationText", 
    "_localizationText", 
    "_urlHash", 
    "getAsset", 
    "getLocalization", 
    "id", 
    "isDownloaded", 
    "localization", 
    "name", 
    "setFileCache", 
    "url"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel._loadLocalizationText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.getAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.getLocalization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.isDownloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.setFileCache

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getAsset", 
    "getLocalization", 
    "isDownloaded", 
    "setFileCache"
  ], 
  "bases": [
    "gui.game_control.wot_plus.service_record_customization.models.BackgroundModel"
  ]
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.getAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.getLocalization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.isDownloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.setFileCache

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_backgroundIDsMap", 
    "_fileCache", 
    "_ribbonURLs", 
    "_ribbonsIDsMap", 
    "_setFileCacheForChildren", 
    "backgrounds", 
    "getBackground", 
    "getRibbon", 
    "ribbonURLs", 
    "ribbons", 
    "setFileCache"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel._setFileCacheForChildren

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel.ribbonURLs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel"
}

### gui.game_control.wot_plus.service_record_customization.models.ConfigModel.setFileCache

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.Model

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_reprArgs", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.service_record_customization.models.Model._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.Model", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/models.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.Model.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.Model", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/models.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_urls", 
    "allURLs", 
    "id", 
    "isDownloaded", 
    "name", 
    "setFileCache", 
    "urls"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonModel.allURLs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonModel"
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonModel.isDownloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonModel.setFileCache

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_fileCache", 
    "_getGFPath", 
    "_urlHashes", 
    "base", 
    "getBaseAsset", 
    "getIconAsset", 
    "getLargeAsset", 
    "getSmallAsset", 
    "icon", 
    "isDownloaded", 
    "large", 
    "setFileCache", 
    "small"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls._getGFPath

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getBaseAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getIconAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getLargeAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getSmallAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.isDownloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.setFileCache

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getBaseAsset", 
    "getIconAsset", 
    "getLargeAsset", 
    "getSmallAsset", 
    "isDownloaded", 
    "setFileCache"
  ], 
  "bases": [
    "gui.game_control.wot_plus.service_record_customization.models.RibbonUrls"
  ]
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getBaseAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getIconAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getLargeAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getSmallAsset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.isDownloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.setFileCache

- Kind: method
- Signature: (self, fileCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fileCache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models._logger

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

### gui.game_control.wot_plus.service_record_customization.models.createConfigModel

- Kind: function
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.createLocalConfigModel

- Kind: function
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/service_record_customization/models.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.generateKey

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "url", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/cache/web_cache.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.getClientLanguage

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.service_record_customization.models.getGfImagePath

- Kind: function
- Signature: (imgPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imgPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/__init__.py", 
    "first_line": 7, 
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

- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.getAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.getLocalization (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModelLocal — INHERITS → gui.game_control.wot_plus.service_record_customization.models.BackgroundModel (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModel._loadLocalizationText (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.getAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.getLocalization (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.BackgroundModel.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.BackgroundModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.ConfigModel._setFileCacheForChildren (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.ConfigModel.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.ConfigModel.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.ConfigModel.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.models.ConfigModel.ribbonURLs (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.models.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.Model — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.Model._reprArgs (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.Model — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.Model.toDict (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.Model — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.RibbonModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonModel.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonModel — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonModel.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonModel — DECLARES_PROPERTY → gui.game_control.wot_plus.service_record_customization.models.RibbonModel.allURLs (Runtime property descriptor)
- gui.game_control.wot_plus.service_record_customization.models.RibbonModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getBaseAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getIconAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getLargeAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.getSmallAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrlsLocal — INHERITS → gui.game_control.wot_plus.service_record_customization.models.RibbonUrls (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrls._getGFPath (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getBaseAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getIconAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getLargeAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.getSmallAsset (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.isDownloaded (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls — DECLARES_METHOD → gui.game_control.wot_plus.service_record_customization.models.RibbonUrls.setFileCache (Runtime class dictionary)
- gui.game_control.wot_plus.service_record_customization.models.RibbonUrls — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.game_control.wot_plus.service_record_customization.models — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.service_record_customization.models — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models — IMPORTS → dict2model.fields (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models — IMPORTS → dict2model.validate (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.wot_plus.service_record_customization.models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:02Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 46 relationships.
