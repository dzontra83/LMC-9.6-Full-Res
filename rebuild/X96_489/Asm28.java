import java.io.*; import java.nio.file.*; import java.util.*;
import com.android.tools.smali.baksmali.*; import com.android.tools.smali.dexlib2.*;
import com.android.tools.smali.dexlib2.dexbacked.DexBackedDexFile; import com.android.tools.smali.dexlib2.iface.MultiDexContainer;
import com.android.tools.smali.dexlib2.writer.builder.DexBuilder; import com.android.tools.smali.dexlib2.writer.io.FileDataStore;
/** smali / baksmali inside apktool.jar 2.12.1:  Asm28 d in.dex dir | Asm28 a dir out.dex    (dex 039 = API 28, like GCam's classes.dex) */
public class Asm28 {
  public static void main(String[] a) throws Exception {
    Opcodes op = new Opcodes(28, -1);
    if (a[0].equals("d")) {
      BaksmaliOptions o = new BaksmaliOptions(); o.localsDirective = true; o.sequentialLabels = true; o.debugInfo = false;
      MultiDexContainer c = DexFileFactory.loadDexContainer(new File(a[1]), op);
      String n = (String) c.getDexEntryNames().get(0); new File(a[2]).mkdirs();
      Baksmali.disassembleDexFile((DexBackedDexFile) c.getEntry(n).getDexFile(), new File(a[2]), 1, o);
      return;
    }
    DexBuilder b = new DexBuilder(op); int bad = 0; List<Path> l;
    try (var s = Files.walk(Path.of(a[1]))) { l = new ArrayList<>(s.filter(p -> p.toString().endsWith(".smali")).sorted().toList()); }
    for (Path p : l) if (!brut.androlib.mod.SmaliMod.assembleSmaliFile(p.toFile(), b, 28)) { bad++; System.err.println("FAILED " + p); }
    if (bad > 0) System.exit(1);
    File o = new File(a[2]); o.delete(); b.writeTo(new FileDataStore(o));
  }
}
