# gui.hangar_cam_settings runtime API

- Module: gui.hangar_cam_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:25Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.hangar_cam_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HANGAR_CAM_PERIODS", 
    "HangarCamPeriodSetting", 
    "OPTIONS", 
    "absolute_import", 
    "convertSettingToFeatures"
  ]
}

### gui.hangar_cam_settings.HangarCamPeriodSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "OPTIONS", 
    "_getOptions", 
    "getDefaultValue"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageAccountSetting"
  ]
}

### gui.hangar_cam_settings.HangarCamPeriodSetting._getOptions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cam_settings.HangarCamPeriodSetting"
}

### gui.hangar_cam_settings.HangarCamPeriodSetting.getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cam_settings.HangarCamPeriodSetting"
}

### gui.hangar_cam_settings.OPTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HANGAR_CAM_TYPES", 
    "NEVER", 
    "TYPE0", 
    "TYPE1", 
    "TYPE2"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.hangar_cam_settings.convertSettingToFeatures

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_cam_settings.HangarCamPeriodSetting — DECLARES_METHOD → gui.hangar_cam_settings.HangarCamPeriodSetting._getOptions (Runtime class dictionary)
- gui.hangar_cam_settings.HangarCamPeriodSetting — DECLARES_METHOD → gui.hangar_cam_settings.HangarCamPeriodSetting.getDefaultValue (Runtime class dictionary)
- gui.hangar_cam_settings.HangarCamPeriodSetting — INHERITS → account_helpers.settings_core.options.StorageAccountSetting (Runtime class __bases__)
- gui.hangar_cam_settings.OPTIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:04Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 4 relationships.
