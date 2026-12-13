# Static script analysis

- Source: scripts/common/Lib/Crypto/Cipher/XOR.py
- Source type: loose
- Package: 
- SHA-1: cb4f06a8b8b3883dec35fbda3cc97eb7a25ef76b
- Status: **SOURCE_PARSED**
- Module: XOR

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __revision__ — assignment (line 2)
- XORCipher — class (line 5)
- XORCipher.__init__ — method (line 7)
  - Arguments: self; key
- XORCipher.encrypt — method (line 12)
  - Arguments: self; plaintext
- XORCipher.decrypt — method (line 15)
  - Arguments: self; ciphertext
- new — function (line 19)
  - Arguments: key
- block_size — assignment (line 23)
- key_size — assignment (line 24)

## Imports and inheritance

- XOR -> _XOR (IMPORTS, line 3)

## Function and method calls

- XORCipher.__init__ -> _XOR.new (line 8)
- XORCipher.encrypt -> self._cipher.encrypt (line 13)
- XORCipher.decrypt -> self._cipher.decrypt (line 16)
- new -> XORCipher (line 20)
- XOR -> xrange (line 24)

## Attribute access

- self._cipher [STORE] (line 8)
- _XOR.new [LOAD] (line 8)
- self.block_size [STORE] (line 9)
- self._cipher.block_size [LOAD] (line 9)
- self._cipher [LOAD] (line 9)
- self.key_size [STORE] (line 10)
- self._cipher.key_size [LOAD] (line 10)
- self._cipher [LOAD] (line 10)
- self._cipher.encrypt [LOAD] (line 13)
- self._cipher [LOAD] (line 13)
- self._cipher.decrypt [LOAD] (line 16)
- self._cipher [LOAD] (line 16)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in XORCipher.__init__ (line 8)
- ATTRIBUTE_ASSIGNMENT in XORCipher.__init__ (line 9)
- ATTRIBUTE_ASSIGNMENT in XORCipher.__init__ (line 10)
- RETURN in XORCipher.encrypt (line 13)
- RETURN in XORCipher.decrypt (line 16)
- RETURN in new (line 20)

## Name references

- self in XORCipher.__init__ (line 8)
- _XOR in XORCipher.__init__ (line 8)
- key in XORCipher.__init__ (line 8)
- args in XORCipher.__init__ (line 8)
- kwargs in XORCipher.__init__ (line 8)
- self in XORCipher.__init__ (line 9)
- self in XORCipher.__init__ (line 9)
- self in XORCipher.__init__ (line 10)
- self in XORCipher.__init__ (line 10)
- self in XORCipher.encrypt (line 13)
- plaintext in XORCipher.encrypt (line 13)
- self in XORCipher.decrypt (line 16)
- ciphertext in XORCipher.decrypt (line 16)
- XORCipher in new (line 20)
- key in new (line 20)
- args in new (line 20)
- kwargs in new (line 20)
- xrange in XOR (line 24)
