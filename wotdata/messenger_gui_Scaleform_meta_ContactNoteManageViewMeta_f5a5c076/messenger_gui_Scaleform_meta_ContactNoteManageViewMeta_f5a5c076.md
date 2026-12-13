# messenger.gui.Scaleform.meta.ContactNoteManageViewMeta runtime API

- Module: messenger.gui.Scaleform.meta.ContactNoteManageViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:14Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseManageContactViewMeta", 
    "ContactNoteManageViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setInputTextS", 
    "as_setLabelS", 
    "checkText"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.as_setInputTextS

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta"
}

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.as_setLabelS

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta"
}

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.checkText

- Kind: method
- Signature: (self, txt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta"
}

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setUserPropsS", 
    "sendData"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta.as_setUserPropsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta"
}

### messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta.sendData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.as_setInputTextS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.as_setLabelS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta.checkText (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.BaseManageContactViewMeta — INHERITS → messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta.as_setUserPropsS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta.sendData (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta — INHERITS → messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:14Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
