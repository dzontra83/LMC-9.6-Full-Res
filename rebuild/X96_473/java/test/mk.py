"""LMC's decompiled patcher -> Java that compiles: its native methods work on the mapped library, everything else stays"""
import re, sys
t = open(sys.argv[1]).read()
t = t.replace('import defpackage.assist;', 'import defpackage.assist;\n').replace('import android.app.Application;\n', '').replace('import android.util.Log;\n', '')
i = t.index('    public static Application getApplicationUsingReflection'); j = t.index('    private native long getLibraryOffset'); t = t[:i] + t[j:]
for a, b in (('private native void PatchDone();', 'private void PatchDone() {}'), ('private native void ReadyToPatch(String str);', 'private void ReadyToPatch(String str) {}'),
             ('private native long getLibraryOffset(String str);', 'private long getLibraryOffset(String str) { return BASE + 0x244f650L; }'),
             ('private native void setBytes(long j, byte[] bArr);', 'private void setBytes(long j, byte[] b) { for (int i = 0; i < b.length; i++) U.putByte(j + i, b[i]); }'),
             ('System.loadLibrary("rampatcher");', ''), ('        int i;\n        xPatchSet', '        int i = 0;\n        xPatchSet'), ('|| iMenuValue - 1 < 0)', '|| (i = iMenuValue - 1) < 0)'),
             ('    public void Patch(int i, String str, String str2, String str3) {\n', '    public void Patch(int i, String str, String str2, String str3) {\n        if (names != null && str3.equals("#")) { names.add(str); return; }\n'),
             ('public class RamPatcher {\n', 'public class RamPatcher {\n    public static long BASE; public static sun.misc.Unsafe U; public static java.util.List<String> names;\n')):
    assert t.count(a) == 1, a; t = t.replace(a, b)
t = t.replace('throws IllegalAccessException, InstantiationException', 'throws ReflectiveOperationException')
t = re.sub(r'    private native [^\n]*;\n', '', t)
i = t.index('    public class AnonymousClass1 {'); j = t.index('\n    }\n', i) + 7; t = t[:i] + t[j:].replace('AnonymousClass1.', 'RamPatcher$1.') + '\n' + t[i:j].replace('public class AnonymousClass1', 'class RamPatcher$1').replace('public AnonymousClass1(int i)', 'RamPatcher$1(int i)')
print(t.replace('/* renamed from', '/* from'))
