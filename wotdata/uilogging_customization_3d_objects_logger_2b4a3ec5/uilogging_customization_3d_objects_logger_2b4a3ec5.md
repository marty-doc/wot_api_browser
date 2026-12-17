# uilogging.customization_3d_objects.logger runtime API

- Module: uilogging.customization_3d_objects.logger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:57Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### uilogging.customization_3d_objects.logger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ATTACHMENT_TYPE_MAPPING", 
    "CUSTOMIZATION_CAROUSEL_MODE_MAPPING", 
    "CUSTOMIZATION_CAROUSEL_TAB_MAPPING", 
    "CustomizationActions", 
    "CustomizationAmmunitionPanelLogger", 
    "CustomizationBottomPanelLogger", 
    "CustomizationCarouselStates", 
    "CustomizationChamomileButtons", 
    "CustomizationFilterButtons", 
    "CustomizationFilterLogger", 
    "CustomizationFilterTypes", 
    "CustomizationHangarVehicleFilterLogger", 
    "CustomizationMainViewLogger", 
    "CustomizationMetricsLogger", 
    "CustomizationPropertySheetLogger", 
    "CustomizationRarityRewardViewLogger", 
    "CustomizationTabs", 
    "CustomizationTutorialStates", 
    "CustomizationViewKeys", 
    "FEATURE", 
    "FILTER_POPOVER_SECTION", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "MetricsLogger", 
    "REQ_CRITERIA", 
    "TYPE_CHECKING", 
    "VEHICLE_CUSTOMIZATION_FILTER_MAPPING", 
    "VehicleSidebarLogger", 
    "_TutorialMixin", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "ifUILoggingEnabled", 
    "isVehicleFilterNew", 
    "noexcept", 
    "vehicleHasSlot"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "OPEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationAmmunitionPanelLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CustomizationBottomPanelLogger__ctx", 
    "_CustomizationBottomPanelLogger__getCarouselState", 
    "_CustomizationBottomPanelLogger__needToLogFilterClick", 
    "_CustomizationBottomPanelLogger__service", 
    "onButtonClick", 
    "onHintButtonClick", 
    "onPrimaryFilterClick", 
    "onTabOpened", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__getCarouselState

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__needToLogFilterClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onButtonClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onHintButtonClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onPrimaryFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onTabOpened

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onViewClose

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationCarouselStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "NONE", 
    "NON_ZERO_STATE", 
    "TOTAL_ZERO_STATE", 
    "VEHICLE_ZERO_STATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationChamomileButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_SCALE", 
    "CLOSE", 
    "MOVE", 
    "REMOVE", 
    "ROTATE", 
    "SCALE_1X", 
    "SCALE_2X", 
    "SCALE_3X"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationFilterButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL_GROUPS", 
    "APPLIED", 
    "FANTASTICAL", 
    "GROUP_TEMPLATE", 
    "HISTORIC", 
    "IN_DEPOT", 
    "NON_HISTORIC", 
    "RARITY_TEMPLATE", 
    "RESET_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CustomizationFilterLogger__ctx", 
    "_CustomizationFilterLogger__needToLogFilterClick", 
    "_CustomizationFilterLogger__service", 
    "onFilterClick", 
    "onGroupFilterClick", 
    "onPrimaryFilterClick", 
    "onRarityFilterClick", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onGroupFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onPrimaryFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onRarityFilterClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onViewClose

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onViewOpen

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationFilterLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationFilterTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GROUPS", 
    "PRIMARY", 
    "RARITY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onFilterButtonClick"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger.onFilterButtonClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationMainViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onAnchorClick"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationMainViewLogger.onAnchorClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMainViewLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_logAction", 
    "_parentScreen", 
    "onClick", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger._logAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "itemState", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "item", 
      "itemState", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onViewClose

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "view", 
      "itemState", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "view", 
      "itemState", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_CustomizationPropertySheetLogger__needToLogForSlot", 
    "onChamomileClick", 
    "onScaleClick"
  ], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger._CustomizationPropertySheetLogger__needToLogForSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger.onChamomileClick

- Kind: method
- Signature: (self, button, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "button", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger.onScaleClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### uilogging.customization_3d_objects.logger.CustomizationRarityRewardViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ALL", 
    "ALWAYS_ENABLED", 
    "ATTACHMENTS", 
    "CAMOUFLAGES", 
    "DEFAULT", 
    "EMBLEMS", 
    "INSCRIPTIONS", 
    "ITEM_TYPES", 
    "MODES", 
    "MODIFICATIONS", 
    "PAINTS", 
    "PROJECTION_DECALS", 
    "REGIONS", 
    "SLOT_TYPES", 
    "STAT_TRACKERS", 
    "STYLES", 
    "STYLES_2D", 
    "STYLES_3D", 
    "TABS_WITH_RARITY", 
    "TAB_NAMES", 
    "TAB_TO_MODE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationTutorialStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IS_NOT_TUTORIAL", 
    "IS_TUTORIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.customization_3d_objects.logger.CustomizationViewKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ATTACHMENTS_VIDEO", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_HANGAR_3D_SCENE", 
    "CUSTOMIZATION_RARITY_REWARD_VIEW", 
    "EXTERIOR", 
    "HANGAR", 
    "VEHICLES_LIST", 
    "VEHICLE_CAROUSEL", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.customization_3d_objects.logger.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.customization_3d_objects.logger.FILTER_POPOVER_SECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "HIDDEN", 
    "LEVELS", 
    "NATIONS", 
    "PROGRESSIONS", 
    "ROLES", 
    "ROLES_WITH_EXTRA", 
    "SPECIALS", 
    "TEXT_SEARCH", 
    "VEHICLE_TYPES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### uilogging.customization_3d_objects.logger.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### uilogging.customization_3d_objects.logger.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.customization_3d_objects.logger.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

### uilogging.customization_3d_objects.logger.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService"
}

### uilogging.customization_3d_objects.logger.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.customization_3d_objects.logger.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.MetricsLogger", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "action", 
      "item", 
      "parentScreen", 
      "itemState", 
      "info", 
      "partnerID", 
      "loglevel", 
      "timeLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "20", 
      "0.0"
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.customization_3d_objects.logger.VehicleSidebarLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger"
  ]
}

### uilogging.customization_3d_objects.logger._TutorialMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getTutorialState", 
    "onHintButtonClick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.customization_3d_objects.logger._TutorialMixin._getTutorialState

- Kind: method
- Signature: (self, isTutorial)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger._TutorialMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTutorial"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger._TutorialMixin.onHintButtonClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.customization_3d_objects.logger._TutorialMixin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "button", 
      "isTutorial", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/customization_3d_objects/logger.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### uilogging.customization_3d_objects.logger.ifUILoggingEnabled

- Kind: function
- Signature: (result=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/uilogging/base/logger.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.isVehicleFilterNew

- Kind: function
- Signature: (entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/shared.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.customization_3d_objects.logger.vehicleHasSlot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "slotType", 
      "vehicle", 
      "modelsSet"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 870, 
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

- uilogging.customization_3d_objects.logger.CustomizationActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationAmmunitionPanelLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationAmmunitionPanelLogger — INHERITS → uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__getCarouselState (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger._CustomizationBottomPanelLogger__needToLogFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onButtonClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onHintButtonClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onPrimaryFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onTabOpened (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onViewClose (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger.onViewOpen (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationBottomPanelLogger — INHERITS → uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationCarouselStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationChamomileButtons — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationFilterButtons — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationFilterLogger._CustomizationFilterLogger__needToLogFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onGroupFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onPrimaryFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onRarityFilterClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onViewClose (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationFilterLogger.onViewOpen (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationFilterLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationFilterTypes — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger.onFilterButtonClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationHangarVehicleFilterLogger — INHERITS → uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationMainViewLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationMainViewLogger.onAnchorClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMainViewLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger._logAction (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onViewClose (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationMetricsLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger._CustomizationPropertySheetLogger__needToLogForSlot (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger.onChamomileClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger.onScaleClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.CustomizationPropertySheetLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationRarityRewardViewLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationTutorialStates — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.CustomizationViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.FILTER_POPOVER_SECTION — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.buyItems (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.closeCustomization (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.createCtx (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.destroyCtx (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.fini (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getAnchorParams (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getCamouflages (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getCtx (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getHightlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getItemByCD (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getItemByID (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getItems (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getPaints (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getSelectionMode (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getStyles (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.highlightRegions (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.init (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.isRegionSelected (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.resetHighlighting (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.selectRegions (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.sellItem (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.setDOFenabled (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.setDOFparams (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.showCustomization (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.startHighlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.stopHighlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_METHOD → uilogging.customization_3d_objects.logger.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_PROPERTY → uilogging.customization_3d_objects.logger.ICustomizationService.isOver3dScene (Runtime property descriptor)
- uilogging.customization_3d_objects.logger.ICustomizationService — DECLARES_PROPERTY → uilogging.customization_3d_objects.logger.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- uilogging.customization_3d_objects.logger.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.MetricsLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.MetricsLogger.log (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.MetricsLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.MetricsLogger — DECLARES_METHOD → uilogging.customization_3d_objects.logger.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA — DECLARES_METHOD → uilogging.customization_3d_objects.logger.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA — DECLARES_METHOD → uilogging.customization_3d_objects.logger.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA — DECLARES_METHOD → uilogging.customization_3d_objects.logger.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA — DECLARES_METHOD → uilogging.customization_3d_objects.logger.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA — DECLARES_METHOD → uilogging.customization_3d_objects.logger.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA — DECLARES_METHOD → uilogging.customization_3d_objects.logger.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA — DECLARES_METHOD → uilogging.customization_3d_objects.logger.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- uilogging.customization_3d_objects.logger.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger.VehicleSidebarLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- uilogging.customization_3d_objects.logger._TutorialMixin — DECLARES_METHOD → uilogging.customization_3d_objects.logger._TutorialMixin._getTutorialState (Runtime class dictionary)
- uilogging.customization_3d_objects.logger._TutorialMixin — DECLARES_METHOD → uilogging.customization_3d_objects.logger._TutorialMixin.onHintButtonClick (Runtime class dictionary)
- uilogging.customization_3d_objects.logger._TutorialMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.customization_3d_objects.logger — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- uilogging.customization_3d_objects.logger — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:57Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 113 relationships.
