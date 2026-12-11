SECTIONS { . = 0x25cf0; .text : { *(.text.entry) *(.text*) *(.rodata*) } /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }
old_z = 0x118f0;
