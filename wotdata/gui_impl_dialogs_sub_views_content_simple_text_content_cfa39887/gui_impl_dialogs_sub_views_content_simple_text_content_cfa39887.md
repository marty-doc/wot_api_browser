# gui.impl.dialogs.sub_views.content.simple_text_content runtime API

- Module: gui.impl.dialogs.sub_views.content.simple_text_content
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:38Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.content.simple_text_content

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "R", 
    "SimpleText", 
    "SimpleTextContent", 
    "absolute_import"
  ]
}

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "updateText"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText._onLoading

- Kind: method
- Signature: (self, text, imageSubstitutions, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText"
}

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText.updateText

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText"
}

### gui.impl.dialogs.sub_views.content.simple_text_content.SimpleTextContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleTextContent — INHERITS → gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText — DECLARES_METHOD → gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText.updateText (Runtime class dictionary)
- gui.impl.dialogs.sub_views.content.simple_text_content.SimpleText — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:39Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
