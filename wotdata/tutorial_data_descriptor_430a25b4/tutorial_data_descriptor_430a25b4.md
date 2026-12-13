# tutorial.data.descriptor runtime API

- Module: tutorial.data.descriptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:59Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### tutorial.data.descriptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DescriptorData"
  ]
}

### tutorial.data.descriptor.DescriptorData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "addChapter", 
    "getChapter", 
    "getGuiFilePath", 
    "getInitialChapterID", 
    "getNextChapterID", 
    "isChapterInitial", 
    "setGuiFilePath", 
    "setInitialChapterID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.descriptor.DescriptorData.addChapter

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

### tutorial.data.descriptor.DescriptorData.getChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

### tutorial.data.descriptor.DescriptorData.getGuiFilePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

### tutorial.data.descriptor.DescriptorData.getInitialChapterID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

### tutorial.data.descriptor.DescriptorData.getNextChapterID

- Kind: method
- Signature: (self, completed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

### tutorial.data.descriptor.DescriptorData.isChapterInitial

- Kind: method
- Signature: (self, chapter, completed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

### tutorial.data.descriptor.DescriptorData.setGuiFilePath

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

### tutorial.data.descriptor.DescriptorData.setInitialChapterID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.descriptor.DescriptorData"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.data.descriptor.DescriptorData — DECLARES_METHOD → tutorial.data.descriptor.DescriptorData.addChapter (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData — DECLARES_METHOD → tutorial.data.descriptor.DescriptorData.getChapter (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData — DECLARES_METHOD → tutorial.data.descriptor.DescriptorData.getGuiFilePath (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData — DECLARES_METHOD → tutorial.data.descriptor.DescriptorData.getInitialChapterID (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData — DECLARES_METHOD → tutorial.data.descriptor.DescriptorData.getNextChapterID (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData — DECLARES_METHOD → tutorial.data.descriptor.DescriptorData.isChapterInitial (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData — DECLARES_METHOD → tutorial.data.descriptor.DescriptorData.setGuiFilePath (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData — DECLARES_METHOD → tutorial.data.descriptor.DescriptorData.setInitialChapterID (Runtime class dictionary)
- tutorial.data.descriptor.DescriptorData — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:59Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
