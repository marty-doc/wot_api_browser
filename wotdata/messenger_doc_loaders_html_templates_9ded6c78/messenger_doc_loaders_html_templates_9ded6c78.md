# messenger.doc_loaders.html_templates runtime API

- Module: messenger.doc_loaders.html_templates
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:03Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### messenger.doc_loaders.html_templates

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "LOG_WARNING", 
    "MessageTemplates", 
    "NotificationGroup", 
    "NotificationPriorityLevel", 
    "_MessageTemplate", 
    "absolute_import", 
    "html_translation", 
    "loadForMessage", 
    "loadForOthers", 
    "templates", 
    "viewitems"
  ]
}

### messenger.doc_loaders.html_templates.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.html_templates.MessageTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_make", 
    "_makeBgIconsData", 
    "_makeButtonData", 
    "format", 
    "groupID", 
    "lifeTime", 
    "priority"
  ], 
  "bases": [
    "helpers.html.templates.XMLCollection"
  ]
}

### messenger.doc_loaders.html_templates.MessageTemplates._make

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

### messenger.doc_loaders.html_templates.MessageTemplates._makeBgIconsData

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

### messenger.doc_loaders.html_templates.MessageTemplates._makeButtonData

- Kind: method
- Signature: (self, sourceID, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

### messenger.doc_loaders.html_templates.MessageTemplates.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

### messenger.doc_loaders.html_templates.MessageTemplates.groupID

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

### messenger.doc_loaders.html_templates.MessageTemplates.lifeTime

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

### messenger.doc_loaders.html_templates.MessageTemplates.priority

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.MessageTemplates"
}

### messenger.doc_loaders.html_templates.NotificationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.doc_loaders.html_templates.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.doc_loaders.html_templates.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates.NotificationPriorityLevel"
}

### messenger.doc_loaders.html_templates._MessageTemplate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "format", 
    "lifeTime"
  ], 
  "bases": [
    "helpers.html.templates.Template"
  ]
}

### messenger.doc_loaders.html_templates._MessageTemplate.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.doc_loaders.html_templates._MessageTemplate"
}

### messenger.doc_loaders.html_templates._MessageTemplate.lifeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.doc_loaders.html_templates._MessageTemplate"
}

### messenger.doc_loaders.html_templates.html_translation

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.html_templates.loadForMessage

- Kind: function
- Signature: (_, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.html_templates.loadForOthers

- Kind: function
- Signature: (_, section, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.doc_loaders.html_templates.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates._make (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates._makeBgIconsData (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates._makeButtonData (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates.format (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates.groupID (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates.lifeTime (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — DECLARES_METHOD → messenger.doc_loaders.html_templates.MessageTemplates.priority (Runtime class dictionary)
- messenger.doc_loaders.html_templates.MessageTemplates — INHERITS → helpers.html.templates.XMLCollection (Runtime class __bases__)
- messenger.doc_loaders.html_templates.NotificationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.html_templates.NotificationPriorityLevel — DECLARES_METHOD → messenger.doc_loaders.html_templates.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- messenger.doc_loaders.html_templates.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.doc_loaders.html_templates._MessageTemplate — DECLARES_METHOD → messenger.doc_loaders.html_templates._MessageTemplate.format (Runtime class dictionary)
- messenger.doc_loaders.html_templates._MessageTemplate — DECLARES_PROPERTY → messenger.doc_loaders.html_templates._MessageTemplate.lifeTime (Runtime property descriptor)
- messenger.doc_loaders.html_templates._MessageTemplate — INHERITS → helpers.html.templates.Template (Runtime class __bases__)
- messenger.doc_loaders.html_templates — IMPORTS → helpers.html.templates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:03Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 15 relationships.
