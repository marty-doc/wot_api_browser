# messenger.gui.Scaleform.view.lobby.FAQWindow runtime API

- Module: messenger.gui.Scaleform.view.lobby.FAQWindow
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:06Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.view.lobby.FAQWindow

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FAQList", 
    "FAQWindow", 
    "FAQWindowMeta", 
    "FAQ_BATCH_SIZE", 
    "OpenLinkEvent", 
    "absolute_import", 
    "g_settings"
  ]
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FAQList__buildLinks", 
    "_FAQList__buildList", 
    "_FAQList__findAnswerWithSuffix", 
    "_FAQList__formatLinksInAnswer", 
    "clear", 
    "getItem", 
    "getIterator", 
    "gui"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList._FAQList__buildLinks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/faq_data.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList._FAQList__buildList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/faq_data.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList._FAQList__findAnswerWithSuffix

- Kind: method
- Signature: (self, answer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "answer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/faq_data.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList._FAQList__formatLinksInAnswer

- Kind: method
- Signature: (self, answer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "answer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/faq_data.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/faq_data.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList.getItem

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/faq_data.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList.getIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offset"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/messenger/gui/Scaleform/data/faq_data.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "onLinkClicked", 
    "onWindowClose", 
    "updateData"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta"
  ]
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/FAQWindow.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/FAQWindow.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow.onLinkClicked

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/FAQWindow.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/FAQWindow.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow.updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/FAQWindow.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_appendTextS", 
    "onLinkClicked"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta.as_appendTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/FAQWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta.onLinkClicked

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/FAQWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.FAQ_BATCH_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.gui.Scaleform.view.lobby.FAQWindow.OpenLinkEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList._FAQList__buildLinks (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList._FAQList__buildList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList._FAQList__findAnswerWithSuffix (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList._FAQList__formatLinksInAnswer (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList.getItem (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList.getIterator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQList — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta.as_appendTextS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta.onLinkClicked (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow.onLinkClicked (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow.onWindowClose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow — DECLARES_METHOD → messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow.updateData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.FAQWindow.FAQWindow — INHERITS → messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.FAQWindow.OpenLinkEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:06Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 18 relationships.
