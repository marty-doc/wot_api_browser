# fun_random.gui.feature.configs.modes.assets_pack runtime API

- Module: fun_random.gui.feature.configs.modes.assets_pack
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:18Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.configs.modes.assets_pack

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FunHangarEventBannerConfigModel", 
    "FunModeAssetsPackConfigurationModel", 
    "FunProgressionViewConfigModel", 
    "R", 
    "absolute_import", 
    "fields", 
    "funHangarEventBannerConfigurationSchema", 
    "funModeAssetsPackConfigurationSchema", 
    "funProgressionViewConfigurationSchema", 
    "models", 
    "schemas", 
    "typing"
  ]
}

### fun_random.gui.feature.configs.modes.assets_pack.FunHangarEventBannerConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "borderColor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "assetsPointer", 
    "getIconsResRoot", 
    "getLocalsResRoot", 
    "hangarEventBanner", 
    "progressionView"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel.getIconsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/modes/assets_pack.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel.getLocalsResRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/configs/modes/assets_pack.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.configs.modes.assets_pack.FunProgressionViewConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "pointsTitleFontColors", 
    "pointsValueFontColor", 
    "rewardCounterFontColor", 
    "stagesFontColors"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.configs.modes.assets_pack.FunHangarEventBannerConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel — DECLARES_METHOD → fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel.getIconsResRoot (Runtime class dictionary)
- fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel — DECLARES_METHOD → fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel.getLocalsResRoot (Runtime class dictionary)
- fun_random.gui.feature.configs.modes.assets_pack.FunModeAssetsPackConfigurationModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.assets_pack.FunProgressionViewConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- fun_random.gui.feature.configs.modes.assets_pack — IMPORTS → dict2model.fields (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.assets_pack — IMPORTS → dict2model.models (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.assets_pack — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- fun_random.gui.feature.configs.modes.assets_pack — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:18Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 9 relationships.
