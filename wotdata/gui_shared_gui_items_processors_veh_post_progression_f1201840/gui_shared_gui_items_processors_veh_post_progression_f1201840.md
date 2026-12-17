# gui.shared.gui_items.processors.veh_post_progression runtime API

- Module: gui.shared.gui_items.processors.veh_post_progression
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:49Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.processors.veh_post_progression

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BigWorld", 
    "CallbackDelayer", 
    "ChangeVehicleSetupEquipments", 
    "DiscardPairsProcessor", 
    "EXT_MONEY_ZERO", 
    "FEATURE_BY_GROUP_ID", 
    "PostProgressionProcessor", 
    "Processor", 
    "PurchasePairProcessor", 
    "PurchaseStepsProcessor", 
    "PurchaseVehSkillTreeStepsProcessor", 
    "R", 
    "SM_TYPE", 
    "SetEquipmentSlotTypeProcessor", 
    "Sounds", 
    "SwitchPrebattleAmmoPanelAvailability", 
    "absolute_import", 
    "backport", 
    "getFullXPFromXPPrice", 
    "makeBuyPairMsg", 
    "makeChangeSlotCategoryMsg", 
    "makeDiscardPairsMsg", 
    "makeModificationErrorMsg", 
    "makePurchasePerksMsg", 
    "makePurchaseStepsMsg", 
    "makeSetSlotCategoryMsg", 
    "makeSuccess", 
    "playSound", 
    "plugins", 
    "pushMessage", 
    "showResearchConfirmDialog", 
    "text_styles", 
    "typing"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ChangeVehicleSetupEquipments__groupID", 
    "_ChangeVehicleSetupEquipments__layoutIdx", 
    "_request", 
    "_skipRentalIsOver"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._skipRentalIsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DiscardPairsProcessor__modIDs", 
    "_DiscardPairsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.EXT_MONEY_ZERO

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.ext_money.ExtendedMoney"
}

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IS_GAMEFACE_SUPPORTED", 
    "_PostProgressionProcessor__setupPlugins", 
    "_getVehicle", 
    "_skipRentalIsOver", 
    "_vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._PostProgressionProcessor__setupPlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._skipRentalIsOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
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

### gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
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

### gui.shared.gui_items.processors.veh_post_progression.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "baseHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.Processor", 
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

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PurchasePairProcessor__discardMod", 
    "_PurchasePairProcessor__modID", 
    "_PurchasePairProcessor__stepID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PurchaseStepsProcessor__getPrice", 
    "_PurchaseStepsProcessor__price", 
    "_PurchaseStepsProcessor__stepIDs", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PurchaseVehSkillTreeStepsProcessor__getPrice", 
    "_PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText", 
    "_errorHandler", 
    "_request", 
    "_response", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SetEquipmentSlotTypeProcessor__isChange", 
    "_SetEquipmentSlotTypeProcessor__slotID", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.Sounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMMON_SOUND_SPACE", 
    "ENTER", 
    "ENTER_ELITE_VIEW", 
    "GAMEPLAY_SETUP_SWITCH", 
    "MODIFICATION_DESTROY", 
    "MODIFICATION_MOUNT", 
    "SETUP_SWITCH", 
    "STATE_PLACE", 
    "STATE_PLACE_PP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SwitchPrebattleAmmoPanelAvailability__enabled", 
    "_SwitchPrebattleAmmoPanelAvailability__groupID", 
    "_SwitchPrebattleAmmoPanelAvailability__vehName", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor"
  ]
}

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/veh_post_progression.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.getFullXPFromXPPrice

- Kind: function
- Signature: (balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.makeBuyPairMsg

- Kind: function
- Signature: (vehicle, stepID, modID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "stepID", 
      "modID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/messages.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.makeChangeSlotCategoryMsg

- Kind: function
- Signature: (vehicle, slot, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "slot", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/messages.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.makeDiscardPairsMsg

- Kind: function
- Signature: (vehicle, modifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "modifications"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/messages.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.makeModificationErrorMsg

- Kind: function
- Signature: (msgKey=ResAccessor(resId=111646, path=R.strings.system_messages.vehiclePostProgression.)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msgKey"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/messages.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.makePurchasePerksMsg

- Kind: function
- Signature: (vehicle, stepIDs, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "stepIDs", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/messages.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.makePurchaseStepsMsg

- Kind: function
- Signature: (vehicle, stepIDs, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "stepIDs", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/messages.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.makeSetSlotCategoryMsg

- Kind: function
- Signature: (vehicle, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "slot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/messages.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.makeSuccess

- Kind: function
- Signature: (userMsg=, msgType=Information, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/sounds.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.pushMessage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.processors.veh_post_progression.showResearchConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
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

- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.destroy (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments._skipRentalIsOver (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.ChangeVehicleSetupEquipments — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.DiscardPairsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._PostProgressionProcessor__setupPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._getVehicle (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor._skipRentalIsOver (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__confirm (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._Processor__validate (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._getResCodeHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugin (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor.addPlugins (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor.getPluginsByType (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.Processor.request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchasePairProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._PurchaseStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseStepsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getPrice (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._PurchaseVehSkillTreeStepsProcessor__getResearchedPerksText (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._response (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.PurchaseVehSkillTreeStepsProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._errorHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SetEquipmentSlotTypeProcessor — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.Sounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._request (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability — DECLARES_METHOD → gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability._successHandler (Runtime class dictionary)
- gui.shared.gui_items.processors.veh_post_progression.SwitchPrebattleAmmoPanelAvailability — INHERITS → gui.shared.gui_items.processors.veh_post_progression.PostProgressionProcessor (Runtime class __bases__)
- gui.shared.gui_items.processors.veh_post_progression — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.ext_money.ExtendedMoney (Instance found in module global namespace)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.shared.gui_items.processors.veh_post_progression — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:49Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 61 relationships.
