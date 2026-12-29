import j$.util.Optional;
/** the controls over the viewfinder, as read in jrw and AmbientModeSupport$AmbientController.c */
public class jrw {
    public final oyd b; public final ryb d = new ryb(); public final oyn i = new oxv(Optional.empty()); public final jst n = new jst(); public boolean o; Optional j = Optional.empty(); boolean zoom = true;
    final oxv state = new oxv(new jry()); final jsl ev = new jsl(state); final jsi br = new jsi(state); final other focus = new other(), night = new other();
    jrw(oyd mode) { b = mode; add(focus, jsb.PRO, jsc.FOCUS); add(br, jsb.DUAL_EXPOSURE, jsc.BRIGHTNESS); add(ev, jsb.SINGLE_EXPOSURE, jsc.EXPOSURE); add(night, jsb.NIGHT, jsc.NIGHT_SIGHT); n.e.d.add(jsb.SINGLE_EXPOSURE); n.e.d.add(jsb.PRO); X96Ev504.ui(this); }
    private void add(jse e, jsb x, jsc c) { d.add(new jsd(e, x, c)); }
    public final boolean C() { return b.cM() != nne.IMAX; } public final boolean D() { return n.open; } public final void x(boolean z) { zoom = z; }
    public final void p() { for (Object o : d) ((jsd) o).e.e(); i.a(Optional.empty()); if (C()) x(true); }
    /** a control is chosen in the panel (again: off) */
    void c(jsc k, boolean keep) {
        Optional s = (Optional) i.cM();
        if (s.isPresent() && s.get() == k) { of(k).e(); i.a(Optional.empty()); if (keep) j = Optional.empty(); }
        else { if (s.isPresent()) of((jsc) s.get()).e(); of(k).g(); i.a(Optional.of(k)); if (keep) j = Optional.of(k); }
        if (((Optional) i.cM()).isPresent()) { o = false; x(false); } else if (C()) x(true);
    }
    jse of(jsc k) { for (Object o : d) if (((jsd) o).c() == k) return ((jsd) o).e; return null; }
    /** the button of the panel */
    void z() { X96Ev504.panel(this); n.open = true; if (j.isPresent()) c((jsc) j.get(), false); }
    void r() { n.open = false; p(); }
    int shown() { int k = 0; for (Object o : d) if (((jsg) ((jsd) o).e).seen) k++; return k; }
}
