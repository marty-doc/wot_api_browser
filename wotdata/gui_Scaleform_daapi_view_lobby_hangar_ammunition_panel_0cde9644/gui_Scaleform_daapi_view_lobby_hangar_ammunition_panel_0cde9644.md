# gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:27Z
- Symbols: 455
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "AmmunitionPanel", 
    "AmmunitionPanelMeta", 
    "BuyAndInstallConsumables", 
    "BuyAndInstallShells", 
    "CustomizationAmmunitionPanelLogger", 
    "CustomizationButtons", 
    "CustomizationTabs", 
    "CustomizationViewKeys", 
    "ICustomizationService", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ISettingsCore", 
    "ItemsActionsFactory", 
    "LUI_RULES", 
    "NeedRepair", 
    "NeedRepairMainContent", 
    "OnceOnlyHints", 
    "R", 
    "ROLE_TYPE", 
    "Vehicle", 
    "VehicleAutoFillLayoutAction", 
    "VehicleRepairAction", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getItemTypesAvailableForVehicle", 
    "getRoleMessage", 
    "getVehicleConsumablesLayoutPrice", 
    "getVehicleShellsLayoutPrice", 
    "int2roman", 
    "makeHtmlString", 
    "renewableSubscriptionsConfigSchema", 
    "shared_events"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_AmmunitionPanel__applyCustomizationNewCounter", 
    "_AmmunitionPanel__filterAvailableCustomizations", 
    "_AmmunitionPanel__hangarMessage", 
    "_AmmunitionPanel__highlightEasyTankEquip", 
    "_AmmunitionPanel__inventoryUpdateCallBack", 
    "_AmmunitionPanel__itemsCache", 
    "_AmmunitionPanel__limitedUIController", 
    "_AmmunitionPanel__moneyUpdateCallback", 
    "_AmmunitionPanel__service", 
    "_AmmunitionPanel__settingsCore", 
    "_AmmunitionPanel__tryAutoResupplyConsumables", 
    "_AmmunitionPanel__tryAutoResupplyShells", 
    "_AmmunitionPanel__tryAutoResupplyShellsAndConsumables", 
    "_AmmunitionPanel__uiLogger", 
    "_AmmunitionPanel__updateMaintenanceWarning", 
    "_dispose", 
    "_onConfigModelUpdated", 
    "_populate", 
    "_update", 
    "showChangeNation", 
    "showCustomization", 
    "showEasyTankEquip", 
    "showModuleInfo", 
    "showRepairDialog", 
    "toRentContinue", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AmmunitionPanelMeta.AmmunitionPanelMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__applyCustomizationNewCounter

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__filterAvailableCustomizations

- Kind: method
- Signature: (item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__highlightEasyTankEquip

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__inventoryUpdateCallBack

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__moneyUpdateCallback

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyConsumables

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyShells

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyShellsAndConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__updateMaintenanceWarning

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyMoneyUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showChangeNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showEasyTankEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showModuleInfo

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showRepairDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.toRentContinue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_highlightEasyTankEquipS", 
    "as_setCustomizationBtnCounterS", 
    "as_setMaintenanceWarningStateS", 
    "as_updateVehicleStatusS", 
    "showChangeNation", 
    "showCustomization", 
    "showEasyTankEquip", 
    "showRepairDialog", 
    "toRentContinue"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_highlightEasyTankEquipS

- Kind: method
- Signature: (self, isHighlight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isHighlight"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_setCustomizationBtnCounterS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_setMaintenanceWarningStateS

- Kind: method
- Signature: (self, stateWarning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateWarning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_updateVehicleStatusS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showChangeNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showEasyTankEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showRepairDialog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.toRentContinue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AmmunitionPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_action"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BuyAndInstallShells__confirmOnlyExchange", 
    "_BuyAndInstallShells__itemsCache", 
    "_BuyAndInstallShells__price", 
    "_BuyAndInstallShells__vehicle", 
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationAmmunitionPanelLogger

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EXTERIOR", 
    "TO_EXTERIOR", 
    "TO_GARAGE", 
    "TO_THE_VIDEO", 
    "VEHICLES_LIST", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationTabs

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationViewKeys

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_NeedRepair__calculateRepairPercentage", 
    "_NeedRepair__getPrice", 
    "_NeedRepair__repairClazz", 
    "_NeedRepair__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onAccept", 
    "_onCancel", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._NeedRepair__calculateRepairPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._NeedRepair__getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._exchangeComplete

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onAccept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onInventoryResync

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._stateToContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/need_repair.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "repairPercentage"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/dialogs/main_content/main_contents.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_showResult", 
    "doAction"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.IGUIItemAction"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction._showResult

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/items_actions/actions.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction.doAction

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction._action

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction._confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.getItemTypesAvailableForVehicle

- Kind: function
- Signature: (vehicle=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.getRoleMessage

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.getVehicleConsumablesLayoutPrice

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.getVehicleShellsLayoutPrice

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_highlightEasyTankEquipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_setCustomizationBtnCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_setMaintenanceWarningStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_updateVehicleStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showChangeNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showEasyTankEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showRepairDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.toRentContinue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__applyCustomizationNewCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__filterAvailableCustomizations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__highlightEasyTankEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__inventoryUpdateCallBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__moneyUpdateCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyConsumables (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyShellsAndConsumables (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__updateMaintenanceWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showChangeNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showEasyTankEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showRepairDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.toRentContinue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — INHERITS → gui.Scaleform.daapi.view.meta.AmmunitionPanelMeta.AmmunitionPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables._action (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables — INHERITS → gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells._action (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells._confirm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationAmmunitionPanelLogger — INHERITS → uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationAmmunitionPanelLogger — INHERITS → uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationButtons — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationViewKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent.onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._NeedRepair__calculateRepairPercentage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._NeedRepair__getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._exchangeComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onAccept (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onCancel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onInventoryResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._stateToContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair — INHERITS → gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction._showResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction — INHERITS → gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction._action (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction._confirm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction — INHERITS → gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:27Z | runtime_introspection | Read-only REPL inventory: 455 symbols and 455 relationships.
