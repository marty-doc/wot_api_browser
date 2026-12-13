# messenger.gui.Scaleform.meta.ContactsSettingsViewMeta runtime API

- Module: messenger.gui.Scaleform.meta.ContactsSettingsViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:15Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseContactView", 
    "ContactsSettingsViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultInitData", 
    "_getInitDataObject", 
    "_populate", 
    "onCancel"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._getDefaultInitData

- Kind: method
- Signature: (self, mainLbl, btOkLbl, btnCancelLbl, btOkTooltip, btnCancelTooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView"
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._getInitDataObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView"
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView"
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView.onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView"
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "messagesNotFromContacts", 
    "showOfflineUsers", 
    "showOthers"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.messagesNotFromContacts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta"
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.showOfflineUsers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta"
}

### messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.showOthers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._getDefaultInitData (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.BaseContactView — INHERITS → messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.messagesNotFromContacts (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.showOfflineUsers (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta.showOthers (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactsSettingsViewMeta.ContactsSettingsViewMeta — INHERITS → messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:15Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
