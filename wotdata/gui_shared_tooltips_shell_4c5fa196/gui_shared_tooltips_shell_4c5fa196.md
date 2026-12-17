# gui.shared.tooltips.shell runtime API

- Module: gui.shared.tooltips.shell
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:02Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.shell

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BLOCKS_TOOLTIP_TYPES", 
    "BlocksTooltipData", 
    "CURRENCY_SETTINGS", 
    "CommonStatsBlockConstructor", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "HeaderBlockConstructor", 
    "ICompareStrategy", 
    "IItemsCache", 
    "MechanicsRank", 
    "ModuleTooltipBlockConstructor", 
    "NORMALIZATION_ANGLE", 
    "PENETRATION_LOSS", 
    "PriceBlockConstructor", 
    "R", 
    "RICOCHET_ANGLE", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_MECHANIC_ADDITIONAL_PARAMETERS", 
    "ShellBlockToolTipData", 
    "ShellCalibrationStatsBlockConstructor", 
    "ShellTooltipBlockConstructor", 
    "TOOLTIP_TYPE", 
    "TwoColumnsStatsBlockConstructor", 
    "VehicleMechanicKeys", 
    "_ASTERISK", 
    "_DASH", 
    "_LowChargeShotCompareStrategy", 
    "_MECHANICS_IMAGE_ROOT", 
    "_MECHANICS_TEXT_ROOT", 
    "_MECHANIC_ONLY_PARAMS", 
    "_MECHANIC_PARAMS_CONSTRUCTOR", 
    "_MECHANIC_PARAMS_WIDTH", 
    "_PARAM_VISIBILITY", 
    "_SHELL_TOOLTIP_FORMAT_SETTINGS", 
    "_SUPPORTED_MECHANICS", 
    "_ShellCalibrationCompareStrategy", 
    "_ShellParamsBustleFeedCompareStrategy", 
    "_ShellParamsSwitcherCompareStrategy", 
    "_TOOLTIP_MIN_WIDTH", 
    "_TOOLTIP_NORMAL_WIDTH", 
    "_TWO_COLUMNS_TOOLTIP_WIDTH", 
    "_isEmptyNormalizationAngleValid", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatters", 
    "getShellParamsSwitcherModifiedShells", 
    "getVehicleDescriptorWithoutMechanic", 
    "hasVehicleDescrMechanic", 
    "image", 
    "isItemBuyPriceAvailable", 
    "logging", 
    "makePriceBlock", 
    "params_formatters", 
    "params_helper", 
    "text_styles"
  ]
}

### gui.shared.tooltips.shell.BLOCKS_TOOLTIP_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "ALIGN_CENTER", 
    "ALIGN_LEFT", 
    "ALIGN_RIGHT", 
    "LAYOUT_HORIZONTAL", 
    "LAYOUT_VERTICAL", 
    "TOOLTIP_ABILITY_BATTLE_RANK_BLOCK", 
    "TOOLTIP_ABILITY_BATTLE_RANK_ITEM_BLOCK", 
    "TOOLTIP_ACTION_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_CLIP_BLOCK_LINKAGE", 
    "TOOLTIP_ADVANCED_KEY_BLOCK_LINKAGE", 
    "TOOLTIP_ATLASICON_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_BADGE_INFO_BLOCK_LINKAGE", 
    "TOOLTIP_BATTLE_ROYALE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_BLUEPRINT_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_COMPLEX_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_ELITE_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_LOCK_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_NORMAL_VEHICLE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WHITE_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_BIG_BG_LINKAGE", 
    "TOOLTIP_BUILDUP_BLOCK_WIDE_AWARD_SMALL_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_AWARD_BG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GOLD_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_GRAY_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_BIG_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_VIOLET_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LIGHT_LINKAGE", 
    "TOOLTIP_BUILD_BLOCK_YELLOW_LINKAGE", 
    "TOOLTIP_COMPOUND_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_COUNTER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_CREW_SKILLS_BLOCK_LINKAGE", 
    "TOOLTIP_CUSTOMIZATION_ITEM_PROPERTY_BLOCK_LINKAGE", 
    "TOOLTIP_DASHLINE_ITEM_PRICE_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_BATTLE_META_LEVEL_BLOCK_LINKAGE", 
    "TOOLTIP_EPIC_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_GROUP_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGETEXT_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_NON_HISTORICAL_LINKAGE", 
    "TOOLTIP_IMAGE_BLOCK_RARITY_HEADER_LINKAGE", 
    "TOOLTIP_IMAGE_TEXT_BLOCK_PROGRESSIVE_LINKAGE", 
    "TOOLTIP_ITEM_TITLE_DESC_BLOCK_LANKAGE", 
    "TOOLTIP_META_LEVEL_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_OPT_DEVICE_SLOT_BLOCK", 
    "TOOLTIP_QUEST_OR_CONDITION_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_PROGRESS_BLOCK_LINKAGE", 
    "TOOLTIP_QUEST_REWARD_ITEM_BLOCK_LINKAGE", 
    "TOOLTIP_RANK_BLOCK_LINKAGE", 
    "TOOLTIP_RENDERER_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_SALE_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_SESSION_STATS_EFFICIENCY_PARAM_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_EFFICIENCY_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_BATTLE_RESULTS_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_HEADER_BLOCK", 
    "TOOLTIP_SESSION_STATS_TANK_INFO_STATUS_BLOCK", 
    "TOOLTIP_STATUS_DELTA_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BETWEEN_LINE_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_BLOCK_TWO_COL_WITH_ICONS_LINKAGE", 
    "TOOLTIP_TEXT_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_TEXT_WITH_BG_BLOCK_LINKAGE", 
    "TOOLTIP_TILE_LIST_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_BLOCK_LINKAGE", 
    "TOOLTIP_TITLE_DESC_PARAMETER_WITH_ICON_BLOCK_LINKAGE", 
    "TOOLTIP_VEHICLE_HEADER_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.shell.BlocksTooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getContentMargin", 
    "_getHighLightType", 
    "_getWidth", 
    "_packBlocks", 
    "_setContentMargin", 
    "_setMargins", 
    "_setWidth", 
    "addAdvancedBlock", 
    "getDisplayableData"
  ], 
  "bases": [
    "gui.shared.tooltips.ToolTipBaseData"
  ]
}

### gui.shared.tooltips.shell.BlocksTooltipData._getContentMargin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.BlocksTooltipData._getHighLightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.BlocksTooltipData._getWidth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.BlocksTooltipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.shell.BlocksTooltipData._setContentMargin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "top", 
      "left", 
      "bottom", 
      "right"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.BlocksTooltipData._setMargins

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "afterBlock", 
      "afterSeparator"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "10", 
      "17"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.BlocksTooltipData._setWidth

- Kind: method
- Signature: (self, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "width"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.BlocksTooltipData.addAdvancedBlock

- Kind: method
- Signature: (cls, data, disableAnim)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "data", 
      "disableAnim"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.BlocksTooltipData.getDisplayableData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.BlocksTooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.shell.CURRENCY_SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BUY_BPCOIN_PRICE", 
    "BUY_CREDITS_PRICE", 
    "BUY_CRYSTAL_PRICE", 
    "BUY_EVENT_COIN_PRICE", 
    "BUY_GOLD_PRICE", 
    "DECONSTRUCT_EQUIPCOINS_PRICE", 
    "REMOVAL_CREDITS_PRICE", 
    "REMOVAL_CRYSTAL_PRICE", 
    "REMOVAL_EQUIPCOINS_PRICE", 
    "REMOVAL_GOLD_PRICE", 
    "RENT_CREDITS_PRICE", 
    "RENT_GOLD_PRICE", 
    "RESTORE_PRICE", 
    "SELL_PRICE", 
    "UNLOCK_PRICE", 
    "UPGRADABLE_CREDITS_PRICE", 
    "UPGRADABLE_EQUIPCOINS_PRICE", 
    "_CURRENCY_SETTINGS__BUY_SETTINGS", 
    "_CURRENCY_SETTINGS__DECONSTRUCT_SETTINGS", 
    "_CURRENCY_SETTINGS__REMOVAL_SETTINGS", 
    "_CURRENCY_SETTINGS__RENT_SETTINGS", 
    "_CURRENCY_SETTINGS__UPGRADABLE_SETTINGS", 
    "getBuySetting", 
    "getDeconstracutSetting", 
    "getRemovalSetting", 
    "getRentSetting", 
    "getUpgradableSetting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.shell.CURRENCY_SETTINGS.getBuySetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CURRENCY_SETTINGS.getDeconstracutSetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CURRENCY_SETTINGS.getRemovalSetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CURRENCY_SETTINGS.getRentSetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CURRENCY_SETTINGS.getUpgradableSetting

- Kind: method
- Signature: (cls, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CURRENCY_SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_addFootNote", 
    "_applyParamMeta", 
    "_getHeaderBlock", 
    "_getValueBlock", 
    "_getValueComparator", 
    "_isSkippedParam", 
    "_iteratePiercingPowerTable", 
    "_packFootNotes", 
    "_packParamBlock", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.ShellTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._addFootNote

- Kind: method
- Signature: (container, note)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "container", 
      "note"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._applyParamMeta

- Kind: method
- Signature: (self, paramName, tableData, footNotes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "paramName", 
      "tableData", 
      "footNotes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._getHeaderBlock

- Kind: method
- Signature: (self, bottomPadding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bottomPadding"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._getValueBlock

- Kind: method
- Signature: (self, paramName, comparator, piercingPowerTable, colorScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "paramName", 
      "comparator", 
      "piercingPowerTable", 
      "colorScheme"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._getValueComparator

- Kind: method
- Signature: (self, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._isSkippedParam

- Kind: method
- Signature: (self, paramName, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "shell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._iteratePiercingPowerTable

- Kind: method
- Signature: (table, comparator, colorScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "table", 
      "comparator", 
      "colorScheme"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._packFootNotes

- Kind: method
- Signature: (footNotes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "footNotes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor._packParamBlock

- Kind: method
- Signature: (self, name, value, units)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "value", 
      "units"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.CommonStatsBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.CommonStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.DAMAGE_INTERPOLATION_DIST_FIRST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.tooltips.shell.DAMAGE_INTERPOLATION_DIST_LAST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.tooltips.shell.HeaderBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.ShellTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.shell.HeaderBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.HeaderBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ICompareStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildComparators", 
    "resolveDescriptors"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.shell.ICompareStrategy.buildComparators

- Kind: method
- Signature: (shell, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ICompareStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shell", 
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ICompareStrategy.resolveDescriptors

- Kind: method
- Signature: (vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ICompareStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.tooltips.shell.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.shell.IItemsCache"
}

### gui.shared.tooltips.shell.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.shell.IItemsCache"
}

### gui.shared.tooltips.shell.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.shell.IItemsCache"
}

### gui.shared.tooltips.shell.MechanicsRank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GOLD", 
    "SILVER", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.tooltips.shell.ModuleTooltipBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "AUTO_RELOAD_GUN_MODULE_PARAM", 
    "AUTO_SHOOT_GUN_MODULE_PARAM", 
    "CALIBER", 
    "CLIP_GUN_MODULE_PARAM", 
    "COOLDOWN_SECONDS", 
    "DEFAULT_PARAM", 
    "DUAL_ACCURACY_MODULE_PARAM", 
    "DUAL_GUN_MODULE_PARAM", 
    "HIGHLIGHT_MODULE_PARAMS", 
    "MAX_INSTALLED_LIST_LEN", 
    "MODULE_PARAMS", 
    "MUTABLE_DAMAGE_MODULE_PARAM", 
    "RELOAD_COOLDOWN_SECONDS", 
    "ROCKET_ACCELERATION_ENGINE_MODULE_PARAM", 
    "TURBOSHAFT_ENGINE_MODULE_PARAM", 
    "TWIN_GUN_MODULE_PARAM", 
    "WEIGHT_MODULE_PARAM", 
    "construct", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.shell.ModuleTooltipBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ModuleTooltipBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/module.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.NORMALIZATION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.shell.PENETRATION_LOSS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.shell.PriceBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.ShellTooltipBlockConstructor"
  ]
}

### gui.shared.tooltips.shell.PriceBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.PriceBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.RICOCHET_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.shell.SHELL_MECHANICS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

### gui.shared.tooltips.shell.ShellBlockToolTipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ShellBlockToolTipData__getActiveShellMechanic", 
    "_ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock", 
    "_ShellBlockToolTipData__getExtraStatusBlock", 
    "_ShellBlockToolTipData__getStatsBlockConstructor", 
    "_invalidateWidth", 
    "_packBlocks"
  ], 
  "bases": [
    "gui.shared.tooltips.common.BlocksTooltipData"
  ]
}

### gui.shared.tooltips.shell.ShellBlockToolTipData._ShellBlockToolTipData__getActiveShellMechanic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellBlockToolTipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ShellBlockToolTipData._ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellBlockToolTipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ShellBlockToolTipData._ShellBlockToolTipData__getExtraStatusBlock

- Kind: method
- Signature: (self, mechanicItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellBlockToolTipData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ShellBlockToolTipData._ShellBlockToolTipData__getStatsBlockConstructor

- Kind: method
- Signature: (self, shellMechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellBlockToolTipData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellMechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ShellBlockToolTipData._invalidateWidth

- Kind: method
- Signature: (self, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellBlockToolTipData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "width"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ShellBlockToolTipData._packBlocks

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellBlockToolTipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getHeaderBlock", 
    "_packParamBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor"
  ]
}

### gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor._getHeaderBlock

- Kind: method
- Signature: (self, bottomPadding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bottomPadding"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor._packParamBlock

- Kind: method
- Signature: (self, name, value, units)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "value", 
      "units"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.ShellTooltipBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "construct", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.shell.ShellTooltipBlockConstructor.construct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.ShellTooltipBlockConstructor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.TOOLTIP_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_ATTR", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_SELECTOR_INFO", 
    "BATTLE_ROYALE_WIDGET_INFO", 
    "BLUEPRINTS", 
    "BOOSTER", 
    "CLAN_PROFILE", 
    "CONTACT", 
    "CONTROL", 
    "CREW_BOOK", 
    "CREW_BUNDLE", 
    "CREW_SKIN", 
    "CYBER_SPORT", 
    "DEMOUNT_KIT", 
    "EFFICIENCY", 
    "EPIC_BATTLE_GIFT_TOKEN", 
    "EPIC_QUESTS", 
    "EPIC_RANK_UNLOCK", 
    "EPIC_SKILL_INFO", 
    "EQUIPMENT", 
    "FAKE", 
    "FORTIFICATIONS", 
    "FRONTLINE", 
    "HANGAR_TUTORIAL", 
    "IGR", 
    "MAP", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_SELECTOR_INFO", 
    "MARATHON", 
    "MODULE", 
    "NOT_RECRUITED_TANKMAN", 
    "PRIVATE_QUESTS", 
    "QUESTS", 
    "RANKED_CALENDAR_DAY", 
    "RANKED_CALENDAR_DAY_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_RANK", 
    "RANKED_SELECTABLE_REWARD", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_STEP", 
    "RANKED_YEAR_REWARD", 
    "REFERRAL_PROGRAMM", 
    "RESERVE", 
    "SESSION_STATS", 
    "SHELL", 
    "SKILL", 
    "SPECIAL_TANKMAN", 
    "TANKMAN", 
    "TECH_CUSTOMIZATION", 
    "TRADE_IN_INFO", 
    "TRADE_IN_INFO_NOT_AVAILABLE", 
    "TRADE_IN_STATE_NOT_AVAILABLE", 
    "VEHICLE", 
    "VEHICLE_COLLECTOR", 
    "VEHICLE_ELITE_BONUS", 
    "VEHICLE_FILTER", 
    "VEHICLE_HISTORICAL_REFERENCE", 
    "VEH_CMP_CUSTOMIZATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MECHANIC_DESCRIPTOR_RESOLVERS", 
    "_getHeaderBlock", 
    "_getValueBlock", 
    "_getValueComparator", 
    "_isSkippedParam", 
    "_packParamBlock"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.CommonStatsBlockConstructor"
  ]
}

### gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._getHeaderBlock

- Kind: method
- Signature: (self, bottomPadding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bottomPadding"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._getValueBlock

- Kind: method
- Signature: (self, paramName, comparator, piercingPowerTable, colorScheme)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "paramName", 
      "comparator", 
      "piercingPowerTable", 
      "colorScheme"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._getValueComparator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vDescr", 
      "dropMechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._isSkippedParam

- Kind: method
- Signature: (self, paramName, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "shell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._packParamBlock

- Kind: method
- Signature: (self, name, value, units)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "value", 
      "units"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.shell._ASTERISK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.shell._LowChargeShotCompareStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildComparators", 
    "resolveDescriptors"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.ICompareStrategy"
  ]
}

### gui.shared.tooltips.shell._LowChargeShotCompareStrategy.buildComparators

- Kind: method
- Signature: (shell, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell._LowChargeShotCompareStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shell", 
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._LowChargeShotCompareStrategy.resolveDescriptors

- Kind: method
- Signature: (vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell._LowChargeShotCompareStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._ShellCalibrationCompareStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildComparators", 
    "resolveDescriptors"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.ICompareStrategy"
  ]
}

### gui.shared.tooltips.shell._ShellCalibrationCompareStrategy.buildComparators

- Kind: method
- Signature: (shell, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell._ShellCalibrationCompareStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shell", 
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._ShellCalibrationCompareStrategy.resolveDescriptors

- Kind: method
- Signature: (vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell._ShellCalibrationCompareStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildComparators", 
    "resolveDescriptors"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.ICompareStrategy"
  ]
}

### gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy.buildComparators

- Kind: method
- Signature: (shell, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shell", 
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy.resolveDescriptors

- Kind: method
- Signature: (vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "buildComparators", 
    "resolveDescriptors"
  ], 
  "bases": [
    "gui.shared.tooltips.shell.ICompareStrategy"
  ]
}

### gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy.buildComparators

- Kind: method
- Signature: (shell, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shell", 
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy.resolveDescriptors

- Kind: method
- Signature: (vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._TOOLTIP_MIN_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.tooltips.shell._TOOLTIP_NORMAL_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.tooltips.shell._TWO_COLUMNS_TOOLTIP_WIDTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.tooltips.shell._isEmptyNormalizationAngleValid

- Kind: function
- Signature: (cfg, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cfg", 
      "shell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/shell.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell._logger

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

### gui.shared.tooltips.shell._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.shell.getShellParamsSwitcherModifiedShells

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.getVehicleDescriptorWithoutMechanic

- Kind: function
- Signature: (vDescr, mechanicToDrop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vDescr", 
      "mechanicToDrop"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.image

- Kind: function
- Signature: (resId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_r.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.isItemBuyPriceAvailable

- Kind: function
- Signature: (item, itemPrice, shop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "item", 
      "itemPrice", 
      "shop"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.shell.makePriceBlock

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "price", 
      "currencySetting", 
      "neededValue", 
      "oldPrice", 
      "percent", 
      "valueWidth", 
      "leftPadding", 
      "forcedText", 
      "iconRightOffset", 
      "gap"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "0", 
      "-1", 
      "61", 
      "", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/common.py", 
    "first_line": 1518, 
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

- gui.shared.tooltips.shell.BLOCKS_TOOLTIP_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData._getContentMargin (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData._getHighLightType (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData._getWidth (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData._setContentMargin (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData._setMargins (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData._setWidth (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData.addAdvancedBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — DECLARES_METHOD → gui.shared.tooltips.shell.BlocksTooltipData.getDisplayableData (Runtime class dictionary)
- gui.shared.tooltips.shell.BlocksTooltipData — INHERITS → gui.shared.tooltips.ToolTipBaseData (Runtime class __bases__)
- gui.shared.tooltips.shell.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.shell.CURRENCY_SETTINGS.getBuySetting (Runtime class dictionary)
- gui.shared.tooltips.shell.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.shell.CURRENCY_SETTINGS.getDeconstracutSetting (Runtime class dictionary)
- gui.shared.tooltips.shell.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.shell.CURRENCY_SETTINGS.getRemovalSetting (Runtime class dictionary)
- gui.shared.tooltips.shell.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.shell.CURRENCY_SETTINGS.getRentSetting (Runtime class dictionary)
- gui.shared.tooltips.shell.CURRENCY_SETTINGS — DECLARES_METHOD → gui.shared.tooltips.shell.CURRENCY_SETTINGS.getUpgradableSetting (Runtime class dictionary)
- gui.shared.tooltips.shell.CURRENCY_SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._addFootNote (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._applyParamMeta (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._getHeaderBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._getValueBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._getValueComparator (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._isSkippedParam (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._iteratePiercingPowerTable (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._packFootNotes (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor._packParamBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.CommonStatsBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.shell.CommonStatsBlockConstructor — INHERITS → gui.shared.tooltips.shell.ShellTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.shell.HeaderBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.HeaderBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.shell.HeaderBlockConstructor — INHERITS → gui.shared.tooltips.shell.ShellTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.shell.ICompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell.ICompareStrategy.buildComparators (Runtime class dictionary)
- gui.shared.tooltips.shell.ICompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell.ICompareStrategy.resolveDescriptors (Runtime class dictionary)
- gui.shared.tooltips.shell.ICompareStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.shell.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.shell.IItemsCache.fini (Runtime class dictionary)
- gui.shared.tooltips.shell.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.shell.IItemsCache.init (Runtime class dictionary)
- gui.shared.tooltips.shell.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.shell.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.tooltips.shell.IItemsCache — DECLARES_METHOD → gui.shared.tooltips.shell.IItemsCache.update (Runtime class dictionary)
- gui.shared.tooltips.shell.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.shell.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.tooltips.shell.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.shell.IItemsCache.items (Runtime property descriptor)
- gui.shared.tooltips.shell.IItemsCache — DECLARES_PROPERTY → gui.shared.tooltips.shell.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.tooltips.shell.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.tooltips.shell.MechanicsRank — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.shell.ModuleTooltipBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.ModuleTooltipBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.shell.ModuleTooltipBlockConstructor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.shell.PriceBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.PriceBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.shell.PriceBlockConstructor — INHERITS → gui.shared.tooltips.shell.ShellTooltipBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.shell.ShellBlockToolTipData — DECLARES_METHOD → gui.shared.tooltips.shell.ShellBlockToolTipData._ShellBlockToolTipData__getActiveShellMechanic (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellBlockToolTipData — DECLARES_METHOD → gui.shared.tooltips.shell.ShellBlockToolTipData._ShellBlockToolTipData__getBasicIsUsedInCalculationsInfoBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellBlockToolTipData — DECLARES_METHOD → gui.shared.tooltips.shell.ShellBlockToolTipData._ShellBlockToolTipData__getExtraStatusBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellBlockToolTipData — DECLARES_METHOD → gui.shared.tooltips.shell.ShellBlockToolTipData._ShellBlockToolTipData__getStatsBlockConstructor (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellBlockToolTipData — DECLARES_METHOD → gui.shared.tooltips.shell.ShellBlockToolTipData._invalidateWidth (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellBlockToolTipData — DECLARES_METHOD → gui.shared.tooltips.shell.ShellBlockToolTipData._packBlocks (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellBlockToolTipData — INHERITS → gui.shared.tooltips.common.BlocksTooltipData (Runtime class __bases__)
- gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor._getHeaderBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor._packParamBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellCalibrationStatsBlockConstructor — INHERITS → gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.shell.ShellTooltipBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.ShellTooltipBlockConstructor.construct (Runtime class dictionary)
- gui.shared.tooltips.shell.ShellTooltipBlockConstructor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.shell.TOOLTIP_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._getHeaderBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._getValueBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._getValueComparator (Runtime class dictionary)
- gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._isSkippedParam (Runtime class dictionary)
- gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor — DECLARES_METHOD → gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor._packParamBlock (Runtime class dictionary)
- gui.shared.tooltips.shell.TwoColumnsStatsBlockConstructor — INHERITS → gui.shared.tooltips.shell.CommonStatsBlockConstructor (Runtime class __bases__)
- gui.shared.tooltips.shell.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.shell._LowChargeShotCompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell._LowChargeShotCompareStrategy.buildComparators (Runtime class dictionary)
- gui.shared.tooltips.shell._LowChargeShotCompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell._LowChargeShotCompareStrategy.resolveDescriptors (Runtime class dictionary)
- gui.shared.tooltips.shell._LowChargeShotCompareStrategy — INHERITS → gui.shared.tooltips.shell.ICompareStrategy (Runtime class __bases__)
- gui.shared.tooltips.shell._ShellCalibrationCompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell._ShellCalibrationCompareStrategy.buildComparators (Runtime class dictionary)
- gui.shared.tooltips.shell._ShellCalibrationCompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell._ShellCalibrationCompareStrategy.resolveDescriptors (Runtime class dictionary)
- gui.shared.tooltips.shell._ShellCalibrationCompareStrategy — INHERITS → gui.shared.tooltips.shell.ICompareStrategy (Runtime class __bases__)
- gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy.buildComparators (Runtime class dictionary)
- gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy.resolveDescriptors (Runtime class dictionary)
- gui.shared.tooltips.shell._ShellParamsBustleFeedCompareStrategy — INHERITS → gui.shared.tooltips.shell.ICompareStrategy (Runtime class __bases__)
- gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy.buildComparators (Runtime class dictionary)
- gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy — DECLARES_METHOD → gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy.resolveDescriptors (Runtime class dictionary)
- gui.shared.tooltips.shell._ShellParamsSwitcherCompareStrategy — INHERITS → gui.shared.tooltips.shell.ICompareStrategy (Runtime class __bases__)
- gui.shared.tooltips.shell — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.tooltips.shell — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.shell — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.shell — IMPORTS → gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.shared.tooltips.shell — IMPORTS → gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.tooltips.shell — IMPORTS → gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.shared.tooltips.shell — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.shell — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:02Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 86 relationships.
