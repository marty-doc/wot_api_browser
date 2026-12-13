# items.writers.shared_writers runtime API

- Module: items.writers.shared_writers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:53Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### items.writers.shared_writers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ALLOWED_EMBLEM_SLOTS", 
    "ALLOWED_PROJECTION_DECALS_ANCHORS", 
    "ALLOWED_SLOTS_ANCHORS", 
    "LOG_ERROR", 
    "ResMgr", 
    "_xml", 
    "absolute_import", 
    "c11n_constants", 
    "component_constants", 
    "shared_components", 
    "typing", 
    "writeAnchorSlots", 
    "writeAttachmentSlots", 
    "writeBuilders", 
    "writeCustomizationSlots", 
    "writeEmblemSlots", 
    "writeLodDist", 
    "writeMiscSlots", 
    "writeModelsSets", 
    "writeObjectSlots", 
    "writeProjectionSlots", 
    "writeSlotPrefabs", 
    "writeSwingingSettings"
  ]
}

### items.writers.shared_writers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeAnchorSlots

- Kind: function
- Signature: (slotDS, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeAttachmentSlots

- Kind: function
- Signature: (slotDS, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeBuilders

- Kind: function
- Signature: (builders, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeCustomizationSlots

- Kind: function
- Signature: (slots, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeEmblemSlots

- Kind: function
- Signature: (slotDS, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeLodDist

- Kind: function
- Signature: (dist, section, subsectionName, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeMiscSlots

- Kind: function
- Signature: (slotDS, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeModelsSets

- Kind: function
- Signature: (item, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeObjectSlots

- Kind: function
- Signature: (objectSlots, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeProjectionSlots

- Kind: function
- Signature: (slotDS, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeSlotPrefabs

- Kind: function
- Signature: (slotPrefabs, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.writers.shared_writers.writeSwingingSettings

- Kind: function
- Signature: (item, section)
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

- items.writers.shared_writers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.writers.shared_writers — IMPORTS → items._xml (Runtime module namespace reference)
- items.writers.shared_writers — IMPORTS → items.components.c11n_constants (Runtime module namespace reference)
- items.writers.shared_writers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.writers.shared_writers — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- items.writers.shared_writers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:53Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 6 relationships.
