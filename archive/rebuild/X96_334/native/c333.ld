SECTIONS { . = 0x277d0; .text : { *(.text.entry) *(.text*) *(.rodata*) } /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) } }
old_c = 0x100e4;
