# gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type runtime API

- Module: gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:16:29Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BuyAndExchangeBottomContentType", 
    "NeedRepairBottomContentType"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.BuyAndExchangeBottomContentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEAL_PANEL", 
    "EXCHANGE_PANEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.BuyAndExchangeBottomContentType._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.BuyAndExchangeBottomContentType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/buy_and_exchange_bottom_content_type.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.NeedRepairBottomContentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "NOT_NEED_REPAIR", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.NeedRepairBottomContentType._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.NeedRepairBottomContentType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/dialogs/need_repair_bottom_content_type.py", 
    "first_line": 23, 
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

- gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.BuyAndExchangeBottomContentType — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.BuyAndExchangeBottomContentType._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.BuyAndExchangeBottomContentType — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.NeedRepairBottomContentType — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.NeedRepairBottomContentType._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.dialogs.need_repair_bottom_content_type.NeedRepairBottomContentType — INHERITS → gui.impl.gen.view_models.views.lobby.common.buy_and_exchange_bottom_content_type.BuyAndExchangeBottomContentType (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:16:29Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
