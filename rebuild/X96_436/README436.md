# X96_436

435: failing stream was GCam ZSL RAW 4080x3072 (lens 9 size) on camera 3: "roundBufferDimensionNearest: No configurations
for format 32 width 4080 height 3072". Stream specs are built once in the activity Dagger graph. 436 keeps 433 (hco.g reset,
open hook id) and calls Activity.recreate(): new activity graph for the new lens, same process (processing keeps running).
