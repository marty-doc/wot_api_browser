# Static script analysis

- Source: scripts/client/gui/game_loading/resources/models.pyc
- Source type: loose
- Package: 
- SHA-1: 63100ca06a40cd80ed6af0e74f7a902f26d09cf8
- Status: **BYTECODE_DECOMPILED**
- Module: models

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BaseResourceModel — class (line 7)
  - Bases: object
- BaseResourceModel.__slots__ — assignment (line 8)
- BaseResourceModel.__init__ — method (line 10)
  - Arguments: self; minShowTimeSec
- LocalImageModel — class (line 14)
  - Bases: BaseResourceModel
- LocalImageModel.__slots__ — assignment (line 15)
- LocalImageModel.__init__ — method (line 17)
  - Arguments: self; imageRelativePath; vfx; localizationText; descriptionText; minShowTimeSec; transition; imageAbsolutePath
  - Defaults: Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Name(id='None', ctx=Load()); Num(n=0); Num(n=0); Name(id='None', ctx=Load())
- LocalImageModel.__repr__ — method (line 26)
  - Arguments: self
- LocalImageModel.__repr__.string — assignment (line 27)
- LogoModel — class (line 31)
  - Bases: BaseResourceModel
- LogoModel.__slots__ — assignment (line 32)
- LogoModel.__init__ — method (line 34)
  - Arguments: self; logoType; minShowTimeSec; showCopyright; showVersion; transition; info; infoStyle
  - Defaults: Num(n=0); Name(id='True', ctx=Load()); Name(id='True', ctx=Load()); Num(n=0); Str(s=''); Attribute(value=Name(id='InfoStyles', ctx=Load()), attr='DEFAULT', ctx=Load())
- LogoModel.__repr__ — method (line 43)
  - Arguments: self
- StatusTextModel — class (line 47)
  - Bases: BaseResourceModel
- StatusTextModel.__slots__ — assignment (line 48)
- StatusTextModel.__init__ — method (line 50)
  - Arguments: self; text; minShowTimeSec
  - Defaults: Num(n=0)
- StatusTextModel.__repr__ — method (line 54)
  - Arguments: self

## Imports and inheritance

- models -> typing (IMPORTS, line 2)
- models -> gui.game_loading.resources.consts (IMPORTS, line 3)
- models -> gui.game_loading.resources.consts (IMPORTS, line 5)
- models.BaseResourceModel -> object (INHERITS, line 7)
- models.LocalImageModel -> BaseResourceModel (INHERITS, line 14)
- models.LogoModel -> BaseResourceModel (INHERITS, line 31)
- models.StatusTextModel -> BaseResourceModel (INHERITS, line 47)

## Function and method calls

- BaseResourceModel.__init__ -> max (line 11)
- LocalImageModel.__init__ -> super().__init__ (line 18)
- LocalImageModel.__init__ -> super (line 18)
- LocalImageModel.__repr__ -> string.format (line 28)
- LocalImageModel.__repr__ -> bool (line 28)
- LocalImageModel.__repr__ -> bool (line 28)
- LogoModel.__init__ -> super().__init__ (line 35)
- LogoModel.__init__ -> super (line 35)
- LogoModel.__repr__ -> format (line 44)
- StatusTextModel.__init__ -> super().__init__ (line 51)
- StatusTextModel.__init__ -> super (line 51)
- StatusTextModel.__repr__ -> format (line 55)

## Attribute access

- self.minShowTimeSec [STORE] (line 11)
- super().__init__ [LOAD] (line 18)
- self.imageRelativePath [STORE] (line 19)
- self.vfx [STORE] (line 20)
- self.localizationText [STORE] (line 21)
- self.descriptionText [STORE] (line 22)
- self.transition [STORE] (line 23)
- self.imageAbsolutePath [STORE] (line 24)
- string.format [LOAD] (line 28)
- self.__class__.__name__ [LOAD] (line 28)
- self.__class__ [LOAD] (line 28)
- self.imageRelativePath [LOAD] (line 28)
- self.vfx [LOAD] (line 28)
- self.localizationText [LOAD] (line 28)
- self.descriptionText [LOAD] (line 28)
- self.minShowTimeSec [LOAD] (line 28)
- self.transition [LOAD] (line 28)
- super().__init__ [LOAD] (line 35)
- self.type [STORE] (line 36)
- self.showCopyright [STORE] (line 37)
- self.showVersion [STORE] (line 38)
- self.transition [STORE] (line 39)
- self.info [STORE] (line 40)
- self.infoStyle [STORE] (line 41)
- format [LOAD] (line 44)
- self.type [LOAD] (line 44)
- self.minShowTimeSec [LOAD] (line 44)
- self.showCopyright [LOAD] (line 44)
- self.showVersion [LOAD] (line 44)
- self.transition [LOAD] (line 44)
- self.info [LOAD] (line 44)
- self.infoStyle [LOAD] (line 44)
- super().__init__ [LOAD] (line 51)
- self.text [STORE] (line 52)
- format [LOAD] (line 55)
- self.text [LOAD] (line 55)
- self.minShowTimeSec [LOAD] (line 55)

## Control flow and exception handling

- IF in models (line 4)
- ATTRIBUTE_ASSIGNMENT in BaseResourceModel.__init__ (line 11)
- ATTRIBUTE_ASSIGNMENT in LocalImageModel.__init__ (line 19)
- ATTRIBUTE_ASSIGNMENT in LocalImageModel.__init__ (line 20)
- ATTRIBUTE_ASSIGNMENT in LocalImageModel.__init__ (line 21)
- ATTRIBUTE_ASSIGNMENT in LocalImageModel.__init__ (line 22)
- ATTRIBUTE_ASSIGNMENT in LocalImageModel.__init__ (line 23)
- ATTRIBUTE_ASSIGNMENT in LocalImageModel.__init__ (line 24)
- RETURN in LocalImageModel.__repr__ (line 28)
- ATTRIBUTE_ASSIGNMENT in LogoModel.__init__ (line 36)
- ATTRIBUTE_ASSIGNMENT in LogoModel.__init__ (line 37)
- ATTRIBUTE_ASSIGNMENT in LogoModel.__init__ (line 38)
- ATTRIBUTE_ASSIGNMENT in LogoModel.__init__ (line 39)
- ATTRIBUTE_ASSIGNMENT in LogoModel.__init__ (line 40)
- ATTRIBUTE_ASSIGNMENT in LogoModel.__init__ (line 41)
- RETURN in LogoModel.__repr__ (line 44)
- ATTRIBUTE_ASSIGNMENT in StatusTextModel.__init__ (line 52)
- RETURN in StatusTextModel.__repr__ (line 55)

## Name references

- TYPE_CHECKING in models (line 4)
- self in BaseResourceModel.__init__ (line 11)
- max in BaseResourceModel.__init__ (line 11)
- minShowTimeSec in BaseResourceModel.__init__ (line 11)
- super in LocalImageModel.__init__ (line 18)
- LocalImageModel in LocalImageModel.__init__ (line 18)
- self in LocalImageModel.__init__ (line 18)
- minShowTimeSec in LocalImageModel.__init__ (line 18)
- self in LocalImageModel.__init__ (line 19)
- imageRelativePath in LocalImageModel.__init__ (line 19)
- self in LocalImageModel.__init__ (line 20)
- vfx in LocalImageModel.__init__ (line 20)
- self in LocalImageModel.__init__ (line 21)
- localizationText in LocalImageModel.__init__ (line 21)
- self in LocalImageModel.__init__ (line 22)
- descriptionText in LocalImageModel.__init__ (line 22)
- self in LocalImageModel.__init__ (line 23)
- transition in LocalImageModel.__init__ (line 23)
- self in LocalImageModel.__init__ (line 24)
- imageAbsolutePath in LocalImageModel.__init__ (line 24)
- string in LocalImageModel.__repr__ (line 28)
- self in LocalImageModel.__repr__ (line 28)
- self in LocalImageModel.__repr__ (line 28)
- self in LocalImageModel.__repr__ (line 28)
- bool in LocalImageModel.__repr__ (line 28)
- self in LocalImageModel.__repr__ (line 28)
- bool in LocalImageModel.__repr__ (line 28)
- self in LocalImageModel.__repr__ (line 28)
- self in LocalImageModel.__repr__ (line 28)
- self in LocalImageModel.__repr__ (line 28)
- super in LogoModel.__init__ (line 35)
- LogoModel in LogoModel.__init__ (line 35)
- self in LogoModel.__init__ (line 35)
- minShowTimeSec in LogoModel.__init__ (line 35)
- self in LogoModel.__init__ (line 36)
- logoType in LogoModel.__init__ (line 36)
- self in LogoModel.__init__ (line 37)
- showCopyright in LogoModel.__init__ (line 37)
- self in LogoModel.__init__ (line 38)
- showVersion in LogoModel.__init__ (line 38)
- self in LogoModel.__init__ (line 39)
- transition in LogoModel.__init__ (line 39)
- self in LogoModel.__init__ (line 40)
- info in LogoModel.__init__ (line 40)
- self in LogoModel.__init__ (line 41)
- infoStyle in LogoModel.__init__ (line 41)
- self in LogoModel.__repr__ (line 44)
- self in LogoModel.__repr__ (line 44)
- self in LogoModel.__repr__ (line 44)
- self in LogoModel.__repr__ (line 44)
- self in LogoModel.__repr__ (line 44)
- self in LogoModel.__repr__ (line 44)
- self in LogoModel.__repr__ (line 44)
- super in StatusTextModel.__init__ (line 51)
- StatusTextModel in StatusTextModel.__init__ (line 51)
- self in StatusTextModel.__init__ (line 51)
- minShowTimeSec in StatusTextModel.__init__ (line 51)
- self in StatusTextModel.__init__ (line 52)
- text in StatusTextModel.__init__ (line 52)
- self in StatusTextModel.__repr__ (line 55)
- self in StatusTextModel.__repr__ (line 55)
