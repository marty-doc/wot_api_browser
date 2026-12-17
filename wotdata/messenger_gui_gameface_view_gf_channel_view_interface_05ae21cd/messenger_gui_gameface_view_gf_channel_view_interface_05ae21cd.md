# messenger.gui.gameface.view.gf_channel_view_interface runtime API

- Module: messenger.gui.gameface.view.gf_channel_view_interface
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:20Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### messenger.gui.gameface.view.gf_channel_view_interface

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "GFChannelViewInterface"
  ]
}

### messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addMessageToView", 
    "onChannelControllerInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isHistoryMessage"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/gui/gameface/view/gf_channel_view_interface.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelCtrl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/gameface/view/gf_channel_view_interface.py", 
    "first_line": 2, 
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

- messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface — DECLARES_METHOD → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface.addMessageToView (Runtime class dictionary)
- messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface — DECLARES_METHOD → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface.onChannelControllerInited (Runtime class dictionary)
- messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:20Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
