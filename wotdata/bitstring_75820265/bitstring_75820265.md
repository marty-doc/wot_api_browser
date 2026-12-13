# bitstring runtime API

- Module: bitstring
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:18Z
- Symbols: 424
- Resources: 0

## Runtime symbols

### bitstring

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "BIT_COUNT", 
    "BRACKET_RE", 
    "BYTE_REVERSAL_DICT", 
    "BitArray", 
    "BitStream", 
    "BitString", 
    "Bits", 
    "ByteAlignError", 
    "ByteStore", 
    "CACHE_SIZE", 
    "ConstBitArray", 
    "ConstBitStream", 
    "ConstByteStore", 
    "CreationError", 
    "DEFAULT_UINT", 
    "Error", 
    "INIT_NAMES", 
    "InterpretError", 
    "LEADING_OCT_CHARS", 
    "LITERAL_RE", 
    "MAX_CHARS", 
    "MULTIPLICATIVE_RE", 
    "MmapByteArray", 
    "OCT_TO_BITS", 
    "PACK_CODE_SIZE", 
    "REPLACEMENTS_BE", 
    "REPLACEMENTS_LE", 
    "ReadError", 
    "STRUCT_PACK_RE", 
    "STRUCT_SPLIT_RE", 
    "TOKEN_RE", 
    "_debug", 
    "_lsb0", 
    "_switch_lsb0_methods", 
    "_tokenname_to_initialiser", 
    "array", 
    "binascii", 
    "bytealigned", 
    "byteorder", 
    "collections", 
    "collectionsAbc", 
    "copy", 
    "equal", 
    "expand_brackets", 
    "i", 
    "init_with_length_and_offset", 
    "init_with_length_only", 
    "init_without_length_or_offset", 
    "io", 
    "main", 
    "mmap", 
    "name_to_read", 
    "numbers", 
    "offsetcopy", 
    "operator", 
    "os", 
    "pack", 
    "re", 
    "set_lsb0", 
    "set_msb0", 
    "struct", 
    "structparser", 
    "sys", 
    "tidy_input_string", 
    "tokenparser"
  ]
}

### bitstring.BitArray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "_append", 
    "_append_lsb0", 
    "_append_msb0", 
    "_delete", 
    "_insert", 
    "_overwrite", 
    "_prepend", 
    "_rol", 
    "_rol_msb0", 
    "_ror", 
    "_ror_msb0", 
    "append", 
    "bin", 
    "bool", 
    "bytes", 
    "byteswap", 
    "clear", 
    "copy", 
    "float", 
    "floatbe", 
    "floatle", 
    "floatne", 
    "hex", 
    "insert", 
    "int", 
    "intbe", 
    "intle", 
    "intne", 
    "invert", 
    "oct", 
    "overwrite", 
    "prepend", 
    "replace", 
    "reverse", 
    "rol", 
    "ror", 
    "se", 
    "set", 
    "sie", 
    "ue", 
    "uie", 
    "uint", 
    "uintbe", 
    "uintle", 
    "uintne"
  ], 
  "bases": [
    "bitstring.Bits"
  ]
}

### bitstring.BitArray._append

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._append_lsb0

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._append_msb0

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._delete

- Kind: method
- Signature: (self, bits, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._insert

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._overwrite

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._prepend

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._rol

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._rol_msb0

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._ror

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray._ror_msb0

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.append

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.bin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a binary string. Read and write.
                       

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.bool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a bool (True or False). Read and write.
                    

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.bytes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a ordinary string. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.byteswap

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.float

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a floating point number. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.floatbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a big-endian floating point number. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.floatle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a little-endian floating point number. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.floatne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a native-endian floating point number. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.hex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a hexadecimal string. Read and write.
                       

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.int

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement signed int. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.intbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement big-endian signed int. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.intle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement little-endian signed int. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.intne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement native-endian signed int. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.oct

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an octal string. Read and write.
                       

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.overwrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.prepend

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.replace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.reverse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.rol

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.ror

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.se

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a signed exponential-Golomb code. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.sie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a signed interleaved exponential-Golomb code. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.ue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an unsigned exponential-Golomb code. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an unsigned interleaved exponential-Golomb code. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement unsigned int. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uintbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement big-endian unsigned int. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uintle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement little-endian unsigned int. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitArray.uintne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement native-endian unsigned int. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.BitArray"
}

### bitstring.BitStream

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "prepend"
  ], 
  "bases": [
    "bitstring.ConstBitStream", 
    "bitstring.BitArray"
  ]
}

### bitstring.BitStream.prepend

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitStream"
}

### bitstring.BitString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "prepend"
  ], 
  "bases": [
    "bitstring.ConstBitStream", 
    "bitstring.BitArray"
  ]
}

### bitstring.BitString.prepend

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.BitString"
}

### bitstring.Bits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 188, 
  "attribute_names": [
    "_addleft", 
    "_addright", 
    "_assertsanity", 
    "_clear", 
    "_converttobitstring", 
    "_copy", 
    "_datastore", 
    "_delete_lsb0", 
    "_delete_msb0", 
    "_ensureinmemory", 
    "_find", 
    "_find_lsb0", 
    "_find_msb0", 
    "_findbytes", 
    "_findregex", 
    "_getbin", 
    "_getbool", 
    "_getbytes", 
    "_getfloat", 
    "_getfloatle", 
    "_getfloatne", 
    "_gethex", 
    "_getint", 
    "_getintbe", 
    "_getintle", 
    "_getintne", 
    "_getlength", 
    "_getoct", 
    "_getoffset", 
    "_getse", 
    "_getsie", 
    "_getue", 
    "_getuie", 
    "_getuint", 
    "_getuintbe", 
    "_getuintle", 
    "_getuintne", 
    "_iand", 
    "_ilshift", 
    "_imul", 
    "_init_with_token", 
    "_initialise", 
    "_initialise_from_auto", 
    "_inplace_logical_helper", 
    "_insert_lsb0", 
    "_insert_msb0", 
    "_invert", 
    "_invert_all", 
    "_ior", 
    "_irshift", 
    "_ixor", 
    "_offset", 
    "_overwrite_lsb0", 
    "_overwrite_msb0", 
    "_readbin", 
    "_readbits", 
    "_readbool", 
    "_readbytes", 
    "_readfloat", 
    "_readfloatle", 
    "_readfloatne", 
    "_readhex", 
    "_readint", 
    "_readintbe", 
    "_readintle", 
    "_readintne", 
    "_readlist", 
    "_readoct", 
    "_readse", 
    "_readsie", 
    "_readtoken", 
    "_readue", 
    "_readuie", 
    "_readuint", 
    "_readuint_lsb0", 
    "_readuint_msb0", 
    "_readuintbe", 
    "_readuintle", 
    "_readuintne", 
    "_reverse", 
    "_reversebytes", 
    "_set", 
    "_setauto", 
    "_setbin_safe", 
    "_setbin_unsafe", 
    "_setbool", 
    "_setbytes_safe", 
    "_setbytes_unsafe", 
    "_setfile", 
    "_setfloat", 
    "_setfloatle", 
    "_setfloatne", 
    "_sethex", 
    "_setint", 
    "_setintbe", 
    "_setintle", 
    "_setintne", 
    "_setoct", 
    "_setse", 
    "_setsie", 
    "_setue", 
    "_setuie", 
    "_setuint", 
    "_setuintbe", 
    "_setuintle", 
    "_setuintne", 
    "_slice", 
    "_slice_lsb0", 
    "_slice_msb0", 
    "_truncateend", 
    "_truncateleft", 
    "_truncateright", 
    "_truncatestart", 
    "_unset", 
    "_validate_slice", 
    "_validate_slice_lsb0", 
    "_validate_slice_msb0", 
    "all", 
    "any", 
    "bin", 
    "bool", 
    "bytes", 
    "count", 
    "cut", 
    "endswith", 
    "find", 
    "findall", 
    "float", 
    "floatbe", 
    "floatle", 
    "floatne", 
    "hex", 
    "int", 
    "intbe", 
    "intle", 
    "intne", 
    "join", 
    "len", 
    "length", 
    "oct", 
    "rfind", 
    "se", 
    "sie", 
    "split", 
    "startswith", 
    "tobytes", 
    "tofile", 
    "ue", 
    "uie", 
    "uint", 
    "uintbe", 
    "uintle", 
    "uintne", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bitstring.Bits._addleft

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._addright

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._assertsanity

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._converttobitstring

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._delete_lsb0

- Kind: method
- Signature: (self, bits, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._delete_msb0

- Kind: method
- Signature: (self, bits, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._ensureinmemory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._find_lsb0

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._find_msb0

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._findbytes

- Kind: method
- Signature: (self, bytes_, start, end, bytealigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._findregex

- Kind: method
- Signature: (self, reg_ex, start, end, bytealigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getbin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getbool

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getbytes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getfloat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getfloatle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getfloatne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._gethex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getintbe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getintle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getintne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getlength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getoct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getoffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getsie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuintbe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuintle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._getuintne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._iand

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._ilshift

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._imul

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._init_with_token

- Kind: method
- Signature: (cls, name, token_length, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._initialise

- Kind: method
- Signature: (self, auto, length, offset, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._initialise_from_auto

- Kind: method
- Signature: (self, auto, length, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._inplace_logical_helper

- Kind: method
- Signature: (self, bs, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._insert_lsb0

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._insert_msb0

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._invert

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._invert_all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._ior

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._irshift

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._ixor

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._offset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._overwrite_lsb0

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._overwrite_msb0

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readbin

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readbits

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readbool

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readbytes

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readfloat

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readfloatle

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readfloatne

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readhex

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readint

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readintbe

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readintle

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readintne

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readlist

- Kind: method
- Signature: (self, fmt, pos, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readoct

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readse

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readsie

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readtoken

- Kind: method
- Signature: (self, name, pos, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readue

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuie

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuint

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuint_lsb0

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuint_msb0

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuintbe

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuintle

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._readuintne

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._reversebytes

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._set

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setauto

- Kind: method
- Signature: (self, s, length, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbin_safe

- Kind: method
- Signature: (self, binstring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbin_unsafe

- Kind: method
- Signature: (self, binstring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbytes_safe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setbytes_unsafe

- Kind: method
- Signature: (self, data, length, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setfile

- Kind: method
- Signature: (self, filename, length, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setfloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setfloatle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setfloatne

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._sethex

- Kind: method
- Signature: (self, hexstring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setintbe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setintle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setintne

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setoct

- Kind: method
- Signature: (self, octstring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setse

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setsie

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setue

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuie

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuintbe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuintle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._setuintne

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._slice

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._slice_lsb0

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._slice_msb0

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._truncateend

- Kind: method
- Signature: (self, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._truncateleft

- Kind: method
- Signature: (self, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._truncateright

- Kind: method
- Signature: (self, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._truncatestart

- Kind: method
- Signature: (self, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._unset

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._validate_slice

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._validate_slice_lsb0

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits._validate_slice_msb0

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.all

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.any

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.bin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a binary string. Read only.
                   

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.bool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a bool (True or False). Read only.
                    

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.bytes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a bytes object. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.cut

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.endswith

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.findall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.float

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a floating point number. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.floatbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a big-endian floating point number. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.floatle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a little-endian floating point number. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.floatne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a native-endian floating point number. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.hex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a hexadecimal string. Read only.
                   

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.int

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement signed int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.intbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement big-endian signed int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.intle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement little-endian signed int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.intne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement native-endian signed int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.join

- Kind: method
- Signature: (self, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.len

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The length of the bitstring in bits. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The length of the bitstring in bits. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.oct

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an octal string. Read only.
                   

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.rfind

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.se

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a signed exponential-Golomb code. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.sie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a signed interleaved exponential-Golomb code. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.split

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.startswith

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.tobytes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.tofile

- Kind: method
- Signature: (self, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.ue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an unsigned exponential-Golomb code. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an unsigned interleaved exponential-Golomb code. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement unsigned int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uintbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement big-endian unsigned int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uintle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement little-endian unsigned int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.uintne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement native-endian unsigned int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.Bits"
}

### bitstring.Bits.unpack

- Kind: method
- Signature: (self, fmt, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.Bits"
}

### bitstring.ByteAlignError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "bitstring.Error"
  ]
}

### bitstring.ByteStore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_invertbit_lsb0", 
    "_invertbit_msb0", 
    "_setbit_lsb0", 
    "_setbit_msb0", 
    "_unsetbit_lsb0", 
    "_unsetbit_msb0", 
    "invertbit", 
    "setbit", 
    "setbyte", 
    "setbyteslice", 
    "unsetbit"
  ], 
  "bases": [
    "bitstring.ConstByteStore"
  ]
}

### bitstring.ByteStore._invertbit_lsb0

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore._invertbit_msb0

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore._setbit_lsb0

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore._setbit_msb0

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore._unsetbit_lsb0

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore._unsetbit_msb0

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore.invertbit

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore.setbit

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore.setbyte

- Kind: method
- Signature: (self, pos, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore.setbyteslice

- Kind: method
- Signature: (self, start, end, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.ByteStore.unsetbit

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ByteStore"
}

### bitstring.CACHE_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### bitstring.ConstBitArray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 188, 
  "attribute_names": [
    "_addleft", 
    "_addright", 
    "_assertsanity", 
    "_clear", 
    "_converttobitstring", 
    "_copy", 
    "_datastore", 
    "_delete_lsb0", 
    "_delete_msb0", 
    "_ensureinmemory", 
    "_find", 
    "_find_lsb0", 
    "_find_msb0", 
    "_findbytes", 
    "_findregex", 
    "_getbin", 
    "_getbool", 
    "_getbytes", 
    "_getfloat", 
    "_getfloatle", 
    "_getfloatne", 
    "_gethex", 
    "_getint", 
    "_getintbe", 
    "_getintle", 
    "_getintne", 
    "_getlength", 
    "_getoct", 
    "_getoffset", 
    "_getse", 
    "_getsie", 
    "_getue", 
    "_getuie", 
    "_getuint", 
    "_getuintbe", 
    "_getuintle", 
    "_getuintne", 
    "_iand", 
    "_ilshift", 
    "_imul", 
    "_init_with_token", 
    "_initialise", 
    "_initialise_from_auto", 
    "_inplace_logical_helper", 
    "_insert_lsb0", 
    "_insert_msb0", 
    "_invert", 
    "_invert_all", 
    "_ior", 
    "_irshift", 
    "_ixor", 
    "_offset", 
    "_overwrite_lsb0", 
    "_overwrite_msb0", 
    "_readbin", 
    "_readbits", 
    "_readbool", 
    "_readbytes", 
    "_readfloat", 
    "_readfloatle", 
    "_readfloatne", 
    "_readhex", 
    "_readint", 
    "_readintbe", 
    "_readintle", 
    "_readintne", 
    "_readlist", 
    "_readoct", 
    "_readse", 
    "_readsie", 
    "_readtoken", 
    "_readue", 
    "_readuie", 
    "_readuint", 
    "_readuint_lsb0", 
    "_readuint_msb0", 
    "_readuintbe", 
    "_readuintle", 
    "_readuintne", 
    "_reverse", 
    "_reversebytes", 
    "_set", 
    "_setauto", 
    "_setbin_safe", 
    "_setbin_unsafe", 
    "_setbool", 
    "_setbytes_safe", 
    "_setbytes_unsafe", 
    "_setfile", 
    "_setfloat", 
    "_setfloatle", 
    "_setfloatne", 
    "_sethex", 
    "_setint", 
    "_setintbe", 
    "_setintle", 
    "_setintne", 
    "_setoct", 
    "_setse", 
    "_setsie", 
    "_setue", 
    "_setuie", 
    "_setuint", 
    "_setuintbe", 
    "_setuintle", 
    "_setuintne", 
    "_slice", 
    "_slice_lsb0", 
    "_slice_msb0", 
    "_truncateend", 
    "_truncateleft", 
    "_truncateright", 
    "_truncatestart", 
    "_unset", 
    "_validate_slice", 
    "_validate_slice_lsb0", 
    "_validate_slice_msb0", 
    "all", 
    "any", 
    "bin", 
    "bool", 
    "bytes", 
    "count", 
    "cut", 
    "endswith", 
    "find", 
    "findall", 
    "float", 
    "floatbe", 
    "floatle", 
    "floatne", 
    "hex", 
    "int", 
    "intbe", 
    "intle", 
    "intne", 
    "join", 
    "len", 
    "length", 
    "oct", 
    "rfind", 
    "se", 
    "sie", 
    "split", 
    "startswith", 
    "tobytes", 
    "tofile", 
    "ue", 
    "uie", 
    "uint", 
    "uintbe", 
    "uintle", 
    "uintne", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bitstring.ConstBitArray._addleft

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._addright

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._assertsanity

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._converttobitstring

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._delete_lsb0

- Kind: method
- Signature: (self, bits, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._delete_msb0

- Kind: method
- Signature: (self, bits, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._ensureinmemory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._find_lsb0

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._find_msb0

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._findbytes

- Kind: method
- Signature: (self, bytes_, start, end, bytealigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._findregex

- Kind: method
- Signature: (self, reg_ex, start, end, bytealigned)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getbin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getbool

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getbytes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getfloat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getfloatle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getfloatne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._gethex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getintbe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getintle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getintne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getlength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getoct

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getoffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getsie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuintbe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuintle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._getuintne

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._iand

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._ilshift

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._imul

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._init_with_token

- Kind: method
- Signature: (cls, name, token_length, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._initialise

- Kind: method
- Signature: (self, auto, length, offset, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._initialise_from_auto

- Kind: method
- Signature: (self, auto, length, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._inplace_logical_helper

- Kind: method
- Signature: (self, bs, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._insert_lsb0

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._insert_msb0

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._invert

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._invert_all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._ior

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._irshift

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._ixor

- Kind: method
- Signature: (self, bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._offset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._overwrite_lsb0

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._overwrite_msb0

- Kind: method
- Signature: (self, bs, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readbin

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readbits

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readbool

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readbytes

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readfloat

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readfloatle

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readfloatne

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readhex

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readint

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readintbe

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readintle

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readintne

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readlist

- Kind: method
- Signature: (self, fmt, pos, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readoct

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readse

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readsie

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readtoken

- Kind: method
- Signature: (self, name, pos, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readue

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuie

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuint

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuint_lsb0

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuint_msb0

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuintbe

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuintle

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._readuintne

- Kind: method
- Signature: (self, length, start)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._reverse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._reversebytes

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._set

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setauto

- Kind: method
- Signature: (self, s, length, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbin_safe

- Kind: method
- Signature: (self, binstring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbin_unsafe

- Kind: method
- Signature: (self, binstring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbytes_safe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setbytes_unsafe

- Kind: method
- Signature: (self, data, length, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setfile

- Kind: method
- Signature: (self, filename, length, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setfloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setfloatle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setfloatne

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._sethex

- Kind: method
- Signature: (self, hexstring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setintbe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setintle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setintne

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setoct

- Kind: method
- Signature: (self, octstring)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setse

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setsie

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setue

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuie

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuintbe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuintle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._setuintne

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._slice

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._slice_lsb0

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._slice_msb0

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._truncateend

- Kind: method
- Signature: (self, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._truncateleft

- Kind: method
- Signature: (self, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._truncateright

- Kind: method
- Signature: (self, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._truncatestart

- Kind: method
- Signature: (self, bits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._unset

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._validate_slice

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._validate_slice_lsb0

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray._validate_slice_msb0

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.all

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.any

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.bin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a binary string. Read only.
                   

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.bool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a bool (True or False). Read only.
                    

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.bytes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a bytes object. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.cut

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.endswith

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.findall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.float

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a floating point number. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.floatbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a big-endian floating point number. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.floatle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a little-endian floating point number. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.floatne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a native-endian floating point number. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.hex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a hexadecimal string. Read only.
                   

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.int

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement signed int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.intbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement big-endian signed int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.intle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement little-endian signed int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.intne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement native-endian signed int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.join

- Kind: method
- Signature: (self, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.len

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The length of the bitstring in bits. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The length of the bitstring in bits. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.oct

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an octal string. Read only.
                   

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.rfind

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.se

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a signed exponential-Golomb code. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.sie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a signed interleaved exponential-Golomb code. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.split

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.startswith

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.tobytes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.tofile

- Kind: method
- Signature: (self, f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.ue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an unsigned exponential-Golomb code. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.uie

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as an unsigned interleaved exponential-Golomb code. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.uint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement unsigned int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.uintbe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement big-endian unsigned int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.uintle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement little-endian unsigned int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.uintne

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The bitstring as a two's complement native-endian unsigned int. Read only.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitArray.unpack

- Kind: method
- Signature: (self, fmt, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitArray"
}

### bitstring.ConstBitStream

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_clear", 
    "_getbitpos", 
    "_getbytepos", 
    "_pos", 
    "_setbitpos", 
    "_setbytepos", 
    "bitpos", 
    "bytealign", 
    "bytepos", 
    "peek", 
    "peeklist", 
    "pos", 
    "read", 
    "readlist", 
    "readto"
  ], 
  "bases": [
    "bitstring.Bits"
  ]
}

### bitstring.ConstBitStream._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream._getbitpos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream._getbytepos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream._setbitpos

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream._setbytepos

- Kind: method
- Signature: (self, bytepos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.bitpos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The position in the bitstring in bits. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.bytealign

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.bytepos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The position in the bitstring in bytes. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.peek

- Kind: method
- Signature: (self, fmt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.peeklist

- Kind: method
- Signature: (self, fmt, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.pos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

The position in the bitstring in bits. Read and write.
                      

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.read

- Kind: method
- Signature: (self, fmt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.readlist

- Kind: method
- Signature: (self, fmt, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstBitStream.readto

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstBitStream"
}

### bitstring.ConstByteStore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_appendstore", 
    "_getbit_lsb0", 
    "_getbit_msb0", 
    "_prependstore", 
    "_rawarray", 
    "bitlength", 
    "bytelength", 
    "byteoffset", 
    "getbit", 
    "getbyte", 
    "getbyteslice", 
    "offset", 
    "rawbytes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bitstring.ConstByteStore._appendstore

- Kind: method
- Signature: (self, store)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore._getbit_lsb0

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore._getbit_msb0

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore._prependstore

- Kind: method
- Signature: (self, store)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore.bytelength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore.byteoffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore.getbit

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore.getbyte

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore.getbyteslice

- Kind: method
- Signature: (self, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.ConstByteStore.rawbytes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "bitstring.ConstByteStore"
}

### bitstring.CreationError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "bitstring.Error", 
    "exceptions.ValueError"
  ]
}

### bitstring.Error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### bitstring.InterpretError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "bitstring.Error", 
    "exceptions.ValueError"
  ]
}

### bitstring.LEADING_OCT_CHARS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### bitstring.MAX_CHARS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### bitstring.MmapByteArray

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "bytelength", 
    "byteoffset", 
    "filelength", 
    "filemap", 
    "source"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bitstring.ReadError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "bitstring.Error", 
    "exceptions.IndexError"
  ]
}

### bitstring.TOKEN_RE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "_sre.SRE_Pattern"
}

### bitstring._debug

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### bitstring._lsb0

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### bitstring._switch_lsb0_methods

- Kind: function
- Signature: (lsb0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring._tokenname_to_initialiser

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### bitstring.bytealigned

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### bitstring.byteorder

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### bitstring.equal

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.expand_brackets

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.i

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### bitstring.main

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.offsetcopy

- Kind: function
- Signature: (s, newoffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.pack

- Kind: function
- Signature: (fmt, *values, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.set_lsb0

- Kind: function
- Signature: (v=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.set_msb0

- Kind: function
- Signature: (v=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.structparser

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.tidy_input_string

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bitstring.tokenparser

- Kind: function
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

- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._append (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._append_lsb0 (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._append_msb0 (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._delete (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._insert (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._overwrite (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._prepend (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._rol (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._rol_msb0 (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._ror (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray._ror_msb0 (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.append (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.byteswap (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.clear (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.copy (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.insert (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.invert (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.overwrite (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.prepend (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.replace (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.reverse (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.rol (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.ror (Runtime class dictionary)
- bitstring.BitArray — DECLARES_METHOD → bitstring.BitArray.set (Runtime class dictionary)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.bin (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.bool (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.bytes (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.float (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.floatbe (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.floatle (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.floatne (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.hex (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.int (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.intbe (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.intle (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.intne (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.oct (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.se (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.sie (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.ue (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.uie (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.uint (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.uintbe (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.uintle (Runtime property descriptor)
- bitstring.BitArray — DECLARES_PROPERTY → bitstring.BitArray.uintne (Runtime property descriptor)
- bitstring.BitArray — INHERITS → bitstring.Bits (Runtime class __bases__)
- bitstring.BitStream — DECLARES_METHOD → bitstring.BitStream.prepend (Runtime class dictionary)
- bitstring.BitStream — INHERITS → bitstring.BitArray (Runtime class __bases__)
- bitstring.BitStream — INHERITS → bitstring.ConstBitStream (Runtime class __bases__)
- bitstring.BitString — DECLARES_METHOD → bitstring.BitString.prepend (Runtime class dictionary)
- bitstring.BitString — INHERITS → bitstring.BitArray (Runtime class __bases__)
- bitstring.BitString — INHERITS → bitstring.ConstBitStream (Runtime class __bases__)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._addleft (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._addright (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._assertsanity (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._clear (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._converttobitstring (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._copy (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._delete_lsb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._delete_msb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._ensureinmemory (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._find (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._find_lsb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._find_msb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._findbytes (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._findregex (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getbin (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getbool (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getbytes (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getfloat (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getfloatle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getfloatne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._gethex (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getint (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getintbe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getintle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getintne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getlength (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getoct (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getoffset (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getse (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getsie (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getue (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getuie (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getuint (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getuintbe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getuintle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._getuintne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._iand (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._ilshift (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._imul (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._init_with_token (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._initialise (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._initialise_from_auto (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._inplace_logical_helper (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._insert_lsb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._insert_msb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._invert (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._invert_all (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._ior (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._irshift (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._ixor (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._overwrite_lsb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._overwrite_msb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readbin (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readbits (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readbool (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readbytes (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readfloat (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readfloatle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readfloatne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readhex (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readint (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readintbe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readintle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readintne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readlist (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readoct (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readse (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readsie (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readtoken (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readue (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readuie (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readuint (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readuint_lsb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readuint_msb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readuintbe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readuintle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._readuintne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._reverse (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._reversebytes (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._set (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setauto (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setbin_safe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setbin_unsafe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setbool (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setbytes_safe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setbytes_unsafe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setfile (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setfloat (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setfloatle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setfloatne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._sethex (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setint (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setintbe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setintle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setintne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setoct (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setse (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setsie (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setue (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setuie (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setuint (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setuintbe (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setuintle (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._setuintne (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._slice (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._slice_lsb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._slice_msb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._truncateend (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._truncateleft (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._truncateright (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._truncatestart (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._unset (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._validate_slice (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._validate_slice_lsb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits._validate_slice_msb0 (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.all (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.any (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.count (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.cut (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.endswith (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.find (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.findall (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.join (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.rfind (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.split (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.startswith (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.tobytes (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.tofile (Runtime class dictionary)
- bitstring.Bits — DECLARES_METHOD → bitstring.Bits.unpack (Runtime class dictionary)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits._offset (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.bin (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.bool (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.bytes (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.float (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.floatbe (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.floatle (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.floatne (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.hex (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.int (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.intbe (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.intle (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.intne (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.len (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.length (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.oct (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.se (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.sie (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.ue (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.uie (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.uint (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.uintbe (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.uintle (Runtime property descriptor)
- bitstring.Bits — DECLARES_PROPERTY → bitstring.Bits.uintne (Runtime property descriptor)
- bitstring.Bits — INHERITS → __builtin__.object (Runtime class __bases__)
- bitstring.ByteAlignError — INHERITS → bitstring.Error (Runtime class __bases__)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore._invertbit_lsb0 (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore._invertbit_msb0 (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore._setbit_lsb0 (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore._setbit_msb0 (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore._unsetbit_lsb0 (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore._unsetbit_msb0 (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore.invertbit (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore.setbit (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore.setbyte (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore.setbyteslice (Runtime class dictionary)
- bitstring.ByteStore — DECLARES_METHOD → bitstring.ByteStore.unsetbit (Runtime class dictionary)
- bitstring.ByteStore — INHERITS → bitstring.ConstByteStore (Runtime class __bases__)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._addleft (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._addright (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._assertsanity (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._clear (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._converttobitstring (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._copy (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._delete_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._delete_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._ensureinmemory (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._find (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._find_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._find_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._findbytes (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._findregex (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getbin (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getbool (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getbytes (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getfloat (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getfloatle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getfloatne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._gethex (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getint (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getintbe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getintle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getintne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getlength (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getoct (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getoffset (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getse (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getsie (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getue (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getuie (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getuint (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getuintbe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getuintle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._getuintne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._iand (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._ilshift (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._imul (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._init_with_token (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._initialise (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._initialise_from_auto (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._inplace_logical_helper (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._insert_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._insert_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._invert (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._invert_all (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._ior (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._irshift (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._ixor (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._overwrite_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._overwrite_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readbin (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readbits (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readbool (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readbytes (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readfloat (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readfloatle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readfloatne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readhex (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readint (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readintbe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readintle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readintne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readlist (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readoct (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readse (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readsie (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readtoken (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readue (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readuie (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readuint (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readuint_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readuint_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readuintbe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readuintle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._readuintne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._reverse (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._reversebytes (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._set (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setauto (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setbin_safe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setbin_unsafe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setbool (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setbytes_safe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setbytes_unsafe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setfile (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setfloat (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setfloatle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setfloatne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._sethex (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setint (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setintbe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setintle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setintne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setoct (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setse (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setsie (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setue (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setuie (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setuint (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setuintbe (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setuintle (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._setuintne (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._slice (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._slice_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._slice_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._truncateend (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._truncateleft (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._truncateright (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._truncatestart (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._unset (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._validate_slice (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._validate_slice_lsb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray._validate_slice_msb0 (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.all (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.any (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.count (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.cut (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.endswith (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.find (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.findall (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.join (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.rfind (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.split (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.startswith (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.tobytes (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.tofile (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_METHOD → bitstring.ConstBitArray.unpack (Runtime class dictionary)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray._offset (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.bin (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.bool (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.bytes (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.float (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.floatbe (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.floatle (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.floatne (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.hex (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.int (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.intbe (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.intle (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.intne (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.len (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.length (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.oct (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.se (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.sie (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.ue (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.uie (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.uint (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.uintbe (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.uintle (Runtime property descriptor)
- bitstring.ConstBitArray — DECLARES_PROPERTY → bitstring.ConstBitArray.uintne (Runtime property descriptor)
- bitstring.ConstBitArray — INHERITS → __builtin__.object (Runtime class __bases__)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream._clear (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream._getbitpos (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream._getbytepos (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream._setbitpos (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream._setbytepos (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream.bytealign (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream.peek (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream.peeklist (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream.read (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream.readlist (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_METHOD → bitstring.ConstBitStream.readto (Runtime class dictionary)
- bitstring.ConstBitStream — DECLARES_PROPERTY → bitstring.ConstBitStream.bitpos (Runtime property descriptor)
- bitstring.ConstBitStream — DECLARES_PROPERTY → bitstring.ConstBitStream.bytepos (Runtime property descriptor)
- bitstring.ConstBitStream — DECLARES_PROPERTY → bitstring.ConstBitStream.pos (Runtime property descriptor)
- bitstring.ConstBitStream — INHERITS → bitstring.Bits (Runtime class __bases__)
- bitstring.ConstByteStore — DECLARES_METHOD → bitstring.ConstByteStore._appendstore (Runtime class dictionary)
- bitstring.ConstByteStore — DECLARES_METHOD → bitstring.ConstByteStore._getbit_lsb0 (Runtime class dictionary)
- bitstring.ConstByteStore — DECLARES_METHOD → bitstring.ConstByteStore._getbit_msb0 (Runtime class dictionary)
- bitstring.ConstByteStore — DECLARES_METHOD → bitstring.ConstByteStore._prependstore (Runtime class dictionary)
- bitstring.ConstByteStore — DECLARES_METHOD → bitstring.ConstByteStore.getbit (Runtime class dictionary)
- bitstring.ConstByteStore — DECLARES_METHOD → bitstring.ConstByteStore.getbyte (Runtime class dictionary)
- bitstring.ConstByteStore — DECLARES_METHOD → bitstring.ConstByteStore.getbyteslice (Runtime class dictionary)
- bitstring.ConstByteStore — DECLARES_PROPERTY → bitstring.ConstByteStore.bytelength (Runtime property descriptor)
- bitstring.ConstByteStore — DECLARES_PROPERTY → bitstring.ConstByteStore.byteoffset (Runtime property descriptor)
- bitstring.ConstByteStore — DECLARES_PROPERTY → bitstring.ConstByteStore.rawbytes (Runtime property descriptor)
- bitstring.ConstByteStore — INHERITS → __builtin__.object (Runtime class __bases__)
- bitstring.CreationError — INHERITS → bitstring.Error (Runtime class __bases__)
- bitstring.CreationError — INHERITS → exceptions.ValueError (Runtime class __bases__)
- bitstring.Error — INHERITS → exceptions.Exception (Runtime class __bases__)
- bitstring.InterpretError — INHERITS → bitstring.Error (Runtime class __bases__)
- bitstring.InterpretError — INHERITS → exceptions.ValueError (Runtime class __bases__)
- bitstring.MmapByteArray — INHERITS → __builtin__.object (Runtime class __bases__)
- bitstring.ReadError — INHERITS → bitstring.Error (Runtime class __bases__)
- bitstring.ReadError — INHERITS → exceptions.IndexError (Runtime class __bases__)
- bitstring — IMPORTS → array (Runtime module namespace reference)
- bitstring — IMPORTS → binascii (Runtime module namespace reference)
- bitstring — IMPORTS → collections (Runtime module namespace reference)
- bitstring — IMPORTS → copy (Runtime module namespace reference)
- bitstring — IMPORTS → io (Runtime module namespace reference)
- bitstring — IMPORTS → mmap (Runtime module namespace reference)
- bitstring — IMPORTS → numbers (Runtime module namespace reference)
- bitstring — IMPORTS → operator (Runtime module namespace reference)
- bitstring — IMPORTS → os (Runtime module namespace reference)
- bitstring — IMPORTS → re (Runtime module namespace reference)
- bitstring — IMPORTS → struct (Runtime module namespace reference)
- bitstring — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:18Z | runtime_introspection | Read-only REPL inventory: 424 symbols and 420 relationships.
