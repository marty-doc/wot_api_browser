# Static script analysis

- Source: scripts/client/gui/shared/formatters/plain_text.pyc
- Source type: loose
- Package: 
- SHA-1: f4d1baf51657e5165cc644530eee45e205363d9b
- Status: **BYTECODE_DECOMPILED**
- Module: plain_text

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- getDefaultPlainTextFormatters — function (line 7)
- PlainTextFormatter — class (line 16)
  - Bases: object
- PlainTextFormatter._formatters — assignment (line 17)
- PlainTextFormatter.getPlainTextFromFormattedField — classmethod (line 19)
  - Arguments: cls; formattableField
  - Decorators: Name(id='classmethod', ctx=Load())
- PlainTextFormatter.getPlainTextFromFormattedField.formatterName — assignment (line 21)
- PlainTextFormatter.getPlainTextFromFormattedField.formatter — assignment (line 22)
- PlainTextFormatter.getPlainTextFromFormattedField.text — assignment (line 23)

## Imports and inheritance

- plain_text -> __future__ (IMPORTS, line 2)
- plain_text -> gui.server_events.cond_formatters (IMPORTS, line 3)
- plain_text -> gui.server_events (IMPORTS, line 4)
- plain_text -> gui.shared.formatters (IMPORTS, line 5)
- plain_text.PlainTextFormatter -> object (INHERITS, line 16)

## Function and method calls

- PlainTextFormatter -> getDefaultPlainTextFormatters (line 17)
- PlainTextFormatter.getPlainTextFromFormattedField -> cls._formatters.get (line 22)
- PlainTextFormatter.getPlainTextFromFormattedField -> formatter (line 23)

## Attribute access

- FORMATTER_IDS.SIMPLE_TITLE [LOAD] (line 8)
- FORMATTER_IDS.CUMULATIVE [LOAD] (line 9)
- FORMATTER_IDS.COMPLEX [LOAD] (line 10)
- FORMATTER_IDS.RELATION [LOAD] (line 11)
- FORMATTER_IDS.DESCRIPTION [LOAD] (line 12)
- FORMATTER_IDS.COMPLEX_RELATION [LOAD] (line 13)
- formatters.titleFormatPlain [LOAD] (line 8)
- formatters.titleCumulativeFormatPlain [LOAD] (line 9)
- formatters.titleComplexFormatPlain [LOAD] (line 10)
- formatters.titleRelationFormatPlain [LOAD] (line 11)
- text_styles.highlightTextPlain [LOAD] (line 12)
- formatters.titleComplexRelationFormatPlain [LOAD] (line 13)
- formattableField.formatterID [LOAD] (line 21)
- cls._formatters.get [LOAD] (line 22)
- cls._formatters [LOAD] (line 22)
- formattableField.args [LOAD] (line 23)

## Control flow and exception handling

- RETURN in getDefaultPlainTextFormatters (line 8)
- RETURN in PlainTextFormatter.getPlainTextFromFormattedField (line 24)

## Name references

- FORMATTER_IDS in getDefaultPlainTextFormatters (line 8)
- FORMATTER_IDS in getDefaultPlainTextFormatters (line 9)
- FORMATTER_IDS in getDefaultPlainTextFormatters (line 10)
- FORMATTER_IDS in getDefaultPlainTextFormatters (line 11)
- FORMATTER_IDS in getDefaultPlainTextFormatters (line 12)
- FORMATTER_IDS in getDefaultPlainTextFormatters (line 13)
- formatters in getDefaultPlainTextFormatters (line 8)
- formatters in getDefaultPlainTextFormatters (line 9)
- formatters in getDefaultPlainTextFormatters (line 10)
- formatters in getDefaultPlainTextFormatters (line 11)
- text_styles in getDefaultPlainTextFormatters (line 12)
- formatters in getDefaultPlainTextFormatters (line 13)
- getDefaultPlainTextFormatters in PlainTextFormatter (line 17)
- formattableField in PlainTextFormatter.getPlainTextFromFormattedField (line 21)
- cls in PlainTextFormatter.getPlainTextFromFormattedField (line 22)
- formatterName in PlainTextFormatter.getPlainTextFromFormattedField (line 22)
- formatter in PlainTextFormatter.getPlainTextFromFormattedField (line 23)
- formattableField in PlainTextFormatter.getPlainTextFromFormattedField (line 23)
- text in PlainTextFormatter.getPlainTextFromFormattedField (line 24)
